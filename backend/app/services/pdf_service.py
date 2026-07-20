from pypdf import PdfReader
from backend.app.services.text_utils import clean_text


class PDFTextExtractor:
    def extract_text_by_page(self, file_path: str) -> list[dict]:
        reader = PdfReader(file_path)
        pages = []

        for index, page in enumerate(reader.pages, start=1):
            raw_text = page.extract_text() or ""
            cleaned_text = clean_text(raw_text)

            pages.append({
                "page_number": index,
                "text": cleaned_text
            })

        return pages