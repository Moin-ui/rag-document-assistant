from sentence_transformers import SentenceTransformer as sts
from sentence_transformers import util
model = sts("all-MiniLM-L6-v2")
sentences = [
    "The cat sits on the mat",
    "A dog is sitting on a rug",
    "The stock market went up today",
]

embeddings = model.encode(sentences)

print(embeddings.shape)
print(embeddings[0][:5])
print(util.cos_sim(embeddings[0], embeddings[1]))
print(util.cos_sim(embeddings[0], embeddings[2]))