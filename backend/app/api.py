from fastapi import FastAPI
from fastapi import UploadFile, File

from backend.app.services.database_service import get_documents
from backend.app.services.database_service import get_pages_by_document_id
from backend.app.services.database_service import get_chunks_by_document_id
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
    return {
        "filename": file.filename
    }