"""Load a PDF and return text page by page.

Keeping the page number with every piece of text is the foundation of
citations later: when the LLM answers, we can prove which page it came from.
"""

import sys
from pathlib import Path

import pymupdf as fitz


def load_pdf(file_path: str) -> list[dict]:
    """Return a list of {'file_name', 'page', 'text'} for each non-empty page."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")

    pages = []
    with fitz.open(path) as document:
        for page_index, page in enumerate(document, start=1):
            text = page.get_text().strip()
            if text:
                pages.append(
                    {
                        "file_name": path.name,
                        "page": page_index,
                        "text": text,
                    }
                )
    return pages


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python -m app.pdf_loader <path-to-pdf>")
        raise SystemExit(1)

    result = load_pdf(sys.argv[1])
    print(f"Loaded {len(result)} pages with text\n")
    for item in result[:3]:
        preview = item["text"][:300].replace("\n", " ")
        print(f"--- {item['file_name']} | page {item['page']} ---")
        print(preview)
        print()
