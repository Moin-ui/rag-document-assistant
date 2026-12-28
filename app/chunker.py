def chunk_text(text, chunk_size=800, overlap=150):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


if __name__ == "__main__":
    sample = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    print(chunk_text(sample, chunk_size=10, overlap=3))