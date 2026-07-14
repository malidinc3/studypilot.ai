# StudyPilot AI Devlog

## Day 1

### What I learned
- How to create and activate a virtual environment
- How to install Python packages
- What requirements.txt does
- How to structure a Python project
- How to use functions and classes
- What self and __init__ mean at a basic level
- How to extract text from a PDF using pypdf
- How to save extracted data as JSON

### What I built
- Project folder structure
- PDFTextExtractor class
- Text cleaning utility
- JSON saving utility
- PDF to JSON pipeline

### Problems I faced
- PowerShell execution policy blocked venv activation
- pypdf was not found because venv was not active
- Some files were not saved before running the code
- main.py was still running old code until I saved it

### Next steps
- Read JSON output back into Python
- Learn simple chunking
- Split extracted PDF text into smaller text chunks
- Prepare the data for future RAG retriaval

## Day 3

### What I learned
- What chunk overlap means
- Why overlapping chunks are useful for RAG
- How chunk_size and chunk_overlap work together
- How start_char and end_char metadata help track chunk positions
- How to preview multiple chunks in the terminal

### What I built
- Added chunk_overlap support to TextChunker
- Added validation to prevent chunk_overlap from being equal to or bigger than chunk_size
- Updated chunk metadata with start_char and end_char
- Updated main.py to preview multiple chunks

### Current workflow
PDF text pages are loaded from sample_pages.json.
Then TextChunker splits page text into overlapping chunks.
Finally, the chunks are saved into sample_chunks.json.

### Example chunk flow
- Chunk 1: 0-500
- Chunk 2: 400-900
- Chunk 3: 800-1300

### Next steps
- Write simple tests for TextChunker
- Test chunking with fake sample text
- Prepare for saving documents, pages, and chunks into a database

### Tests Added
- Added pytest to the project
- Created test_chunk_service.py
- Tested split_text without overlap
- Tested split_text with overlap
- Tested chunk_id and page_number generation
- Tested invalid chunk_overlap validation

### Test Result
- 4 tests passed successfully