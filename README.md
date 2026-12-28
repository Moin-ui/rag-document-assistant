# RAG Document Assistant with Citations

Upload PDFs and ask questions. Answers come only from your documents,
with source file and page number shown for every answer.

## Status
Build Day 1: PDF loading with page numbers.

## Run locally
1. Create a virtual environment: `python -m venv .venv`
2. Activate it, then install: `pip install -r requirements.txt`
3. Put a sample PDF in `data/sample_docs/`
4. Run: `python -m app.pdf_loader data/sample_docs/your-file.pdf`
