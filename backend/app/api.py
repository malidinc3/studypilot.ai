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
)
 
app = FastAPI()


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

    insert_chunks(document_id, chunks)        
    end = time.perf_counter()

    print(f"Upload completed in {end - start:.2f} seconds")

    return {
    "message": "Upload successful",
    "document_id": document_id,
    "pages": len(pages),
    "chunks": len(chunks),
    "processing_time": round(end - start, 2)
    }