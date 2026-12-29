from app.chunker import chunk_text
from app.pdf_loader import load_pdf

pages = load_pdf("data/sample_docs/sample_.pdf")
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

print(len(all_chunks))
print(all_chunks[0])
