from tracemalloc import start

from fastapi import FastAPI
from fastapi import UploadFile, File
import shutil
import os
import time

from backend.app.core.config import UPLOADS_DIR

from backend.app.services.database_service import get_documents
from backend.app.services.database_service import get_pages_by_document_id
from backend.app.services.database_service import get_chunks_by_document_id
from backend.app.services.pdf_service import PDFTextExtractor
from backend.app.services.chunk_service import TextChunker
from backend.app.services.database_service import (
    insert_document,
    insert_pages,
    insert_chunks,
    get_chunks_by_ids,
)
from backend.app.services.embedding_service import EmbeddingService
from backend.app.services.vector_service import VectorService

from pydantic import BaseModel, Field

from backend.app.core.config import RAG_TOP_K
from backend.app.services.rag_service import RAGService
 
app = FastAPI()

class AskRequest(BaseModel):
    question: str = Field(
        min_length=1,
    )
    limit: int = Field(
        default=RAG_TOP_K,
        ge=1,
        le=20,
    )


@app.get("/")
def root():
    return {
        "message": "StudyPilot API is running!"
    }


@app.get("/documents")
def get_all_documents():
    documents = get_documents()
    return documents

@app.get("/documents/{document_id}/pages")
def get_pages(document_id: int):
    pages = get_pages_by_document_id(document_id)
    return pages

@app.get("/documents/{document_id}/chunks")
def get_chunks(document_id: int):
    chunks = get_chunks_by_document_id(document_id)
    return chunks

@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):
    start = time.perf_counter()
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)

    file_path = UPLOADS_DIR / file.filename

    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extractor = PDFTextExtractor()
    pages = extractor.extract_text_by_page(file_path)

    document_id = insert_document(file.filename)

    insert_pages(document_id, pages)

    chunker = TextChunker()
    chunks = chunker.create_chunks_from_pages(pages)

    inserted_chunks=insert_chunks(document_id, chunks)
    embedding_service = EmbeddingService()
    vector_service = VectorService()  

    chunk_texts = []

    for chunk in inserted_chunks:
        chunk_text = chunk["text"]
        chunk_texts.append(chunk_text)

    embeddings = embedding_service.create_embeddings(
        chunk_texts
    )      

    for chunk, embedding in zip(inserted_chunks, embeddings):
        vector_service.store_embedding(
            point_id=chunk["id"],
            embedding=embedding,
            chunk_id=chunk["id"],
            document_id=chunk["document_id"],
            page_number=chunk["page_number"],
    )
    vector_service.client.close()

    end = time.perf_counter()

    print(f"Upload completed in {end - start:.2f} seconds")

    return {
    "message": "Upload successful",
    "document_id": document_id,
    "pages": len(pages),
    "chunks": len(chunks),
    "processing_time": round(end - start, 2)
    }

@app.get("/search")
def search(
    question: str,
    limit: int = 5,
):
    embedding_service = EmbeddingService()
    vector_service = VectorService()

    try:
        query_embedding = embedding_service.create_embedding(
            question
        )

        results = vector_service.search_similar(
            query_embedding=query_embedding,
            limit=limit,
        )

        chunk_ids = []

        for result in results:
            chunk_id = result.payload["chunk_id"]
            chunk_ids.append(chunk_id)

        retrieved_chunks = get_chunks_by_ids(
            chunk_ids
        )

        scores_by_chunk_id = {}

        for result in results:
            chunk_id = result.payload["chunk_id"]
            scores_by_chunk_id[chunk_id] = result.score

        search_results = []

        for chunk in retrieved_chunks:
            chunk_id = chunk["id"]

            search_result = {
                "id": chunk["id"],
                "document_id": chunk["document_id"],
                "page_number": chunk["page_number"],
                "score": scores_by_chunk_id.get(chunk_id),
                "text": chunk["text"],
            }

            search_results.append(search_result)

        return search_results

    finally:
        vector_service.client.close()



@app.post("/ask")
def ask_question(
    request: AskRequest,
):
    rag_service = RAGService()

    result = rag_service.ask(
        question=request.question,
        limit=request.limit,
    )

    return result