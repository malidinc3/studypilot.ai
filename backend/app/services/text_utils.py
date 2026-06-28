def clean_text(text: str) -> str:
    """
    Cleans extracted text by removing unnecessary spaces and line breaks.
    """
    text = text.replace("\n", " ")
    text = " ".join(text.split())
    return text


def create_page_data(page_number: int, text: str) -> dict:
    """
    Creates a structured dictionary for a PDF page.
    """
    return {
        "page_number": page_number,
        "text": clean_text(text)
    }