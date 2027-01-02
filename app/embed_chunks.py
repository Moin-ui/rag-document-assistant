from app.chunk_pdf import chunk_pdf
from sentence_transformers import SentenceTransformer as sts
from sentence_transformers import util

chunks = chunk_pdf("data/sample_docs/sample_.pdf")
texts = [chunk["text"] for chunk in chunks]

model = sts("all-MiniLM-L6-v2")
embeddings = model.encode(texts)

print(embeddings.shape)