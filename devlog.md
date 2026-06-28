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
- Prepare the data for future RAG retrieval