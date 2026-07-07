from email.mime import text


class TextChunker:
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 100):
        if chunk_overlap >= chunk_size:
            raise ValueError("chunk_overlap must be smaller than chunk_size")

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def split_text(self, text: str) -> list[dict]:
        chunks = []

        step_size = self.chunk_size - self.chunk_overlap

        for start_index in range(0, len(text), step_size):
            end_index = start_index + self.chunk_size
            chunk_text = text[start_index:end_index].strip()

            if chunk_text:
                chunks.append({
                    "start_char": start_index,
                    "end_char": min(end_index, len(text)),
                    "text": chunk_text
                })

        return chunks

    def create_chunks_from_pages(self, pages: list[dict]) -> list[dict]:
        all_chunks = []
        chunk_id = 1

        for page in pages:
            page_number = page["page_number"]
            page_text = page["text"]

            text_chunks = self.split_text(page_text)

            for chunk in text_chunks:
                chunk_data = {
                    "chunk_id": chunk_id,
                    "page_number": page_number,
                    "start_char": chunk["start_char"],
                    "end_char": chunk["end_char"],
                    "text": chunk["text"]
                }

                all_chunks.append(chunk_data)
                chunk_id += 1

        return all_chunks