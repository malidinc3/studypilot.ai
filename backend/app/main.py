from services.json_service import load_json, save_json
from services.chunk_service import TextChunker


def main():
    pages = load_json("data/processed/sample_pages.json")

    chunker = TextChunker(chunk_size=500, chunk_overlap=100)
    chunks = chunker.create_chunks_from_pages(pages)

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