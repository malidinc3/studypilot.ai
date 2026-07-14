from services.json_service import load_json, save_json
from services.pdf_service import PDFTextExtractor
from services.chunk_service import TextChunker
from services.database_service import ( 
    create_tables,
    insert_document,
    insert_pages,
    insert_chunks,
    clear_database,
     get_documents, get_pages_by_document_id, get_chunks_by_document_id )


def main():
    create_tables()
    clear_database()
    print("Database tables created successfully.")

    document_id = insert_document("sample.pdf")
    print(f"Document inserted with ID: {document_id}")

    extractor = PDFTextExtractor()
    pages = extractor.extract_text_by_page("data/samples/sample.pdf")
    insert_pages(document_id, pages)
    print(f"Inserted {len(pages)} pages into database.")

    chunker = TextChunker(chunk_size=500, chunk_overlap=100)
    chunks = chunker.create_chunks_from_pages(pages)

    insert_chunks(document_id, chunks)
    print(f"Inserted {len(chunks)} chunks into database.")
    documents = get_documents()

    print("\n===== Documents =====")
    for document in documents:
        print(document)


    pages = get_pages_by_document_id(document_id)

    print("\n===== Pages =====")
    for page in pages:
        print(page)


    db_chunks = get_chunks_by_document_id(document_id)

    print("\n===== First 3 Chunks =====")
    for chunk in db_chunks[:3]:
        print(chunk)
        
        save_json(chunks, "data/processed/sample_chunks.json")

        print(f"Loaded {len(pages)} pages.")
        print(f"Created {len(chunks)} chunks.")
        print("Saved chunks to data/processed/sample_chunks.json")

        if chunks:
            print("\nChunk previews:")

            for chunk in chunks[:3]:
                print("--------------------")
                print(f"Chunk ID: {chunk['chunk_id']}")
                print(f"Page Number: {chunk['page_number']}")
                print(f"Start Char: {chunk['start_char']}")
                print(f"End Char: {chunk['end_char']}")
                print(f"Text Preview: {chunk['text'][:150]}")




if __name__ == "__main__":
    main()