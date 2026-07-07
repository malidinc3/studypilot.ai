import pytest

from services.chunk_service import TextChunker


def test_split_text_without_overlap():
    chunker = TextChunker(chunk_size=5, chunk_overlap=0)

    chunks = chunker.split_text("ABCDEFGHIJKL")

    assert chunks == [
        {
            "start_char": 0,
            "end_char": 5,
            "text": "ABCDE"
        },
        {
            "start_char": 5,
            "end_char": 10,
            "text": "FGHIJ"
        },
        {
            "start_char": 10,
            "end_char": 12,
            "text": "KL"
        }
    ]


def test_split_text_with_overlap():
    chunker = TextChunker(chunk_size=5, chunk_overlap=2)

    chunks = chunker.split_text("ABCDEFGHIJKL")

    assert chunks[0]["start_char"] == 0
    assert chunks[0]["end_char"] == 5
    assert chunks[0]["text"] == "ABCDE"

    assert chunks[1]["start_char"] == 3
    assert chunks[1]["end_char"] == 8
    assert chunks[1]["text"] == "DEFGH"


def test_create_chunks_from_pages_keeps_page_number_and_chunk_id():
    pages = [
        {
            "page_number": 1,
            "text": "ABCDEFGHIJ"
        },
        {
            "page_number": 2,
            "text": "KLMNOPQRST"
        }
    ]

    chunker = TextChunker(chunk_size=5, chunk_overlap=0)
    chunks = chunker.create_chunks_from_pages(pages)

    assert chunks[0]["chunk_id"] == 1
    assert chunks[0]["page_number"] == 1
    assert chunks[0]["text"] == "ABCDE"

    assert chunks[1]["chunk_id"] == 2
    assert chunks[1]["page_number"] == 1
    assert chunks[1]["text"] == "FGHIJ"

    assert chunks[2]["chunk_id"] == 3
    assert chunks[2]["page_number"] == 2
    assert chunks[2]["text"] == "KLMNO"


def test_chunk_overlap_cannot_be_equal_or_bigger_than_chunk_size():
    with pytest.raises(ValueError):
        TextChunker(chunk_size=5, chunk_overlap=5)

    with pytest.raises(ValueError):
        TextChunker(chunk_size=5, chunk_overlap=6)