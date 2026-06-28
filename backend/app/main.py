from services.pdf_service import PDFTextExtractor
from services.json_service import save_json

def main():
    extractor = PDFTextExtractor()

    pages = extractor.extract_text_by_page("data/samples/sample.pdf")

    save_json(pages, "data/processed/sample_pages.json")

    print(f"Extracted {len(pages)} pages and saved to JSON.")


if __name__ == "__main__":
    main()