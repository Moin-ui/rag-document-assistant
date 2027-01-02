from app.chunker import chunk_text
from app.pdf_loader import load_pdf

def chunk_pdf(file_path):

    pages = load_pdf(file_path)
    all_chunks = []
    for page in pages:
        text = page["text"]
        pieces = chunk_text(text)
        for piece in pieces:
            all_chunks.append(
                {
                    "file_name": page["file_name"],
                    "page": page["page"],
                    "text": piece,
                }
            )
    return all_chunks

if __name__ == "__main__":
    chunks = chunk_pdf("data/sample_docs/sample_.pdf")
    print(len(chunks))
    print(chunks[0])