import os


# character based chunking
def chunk_documents(documents, chunk_size, chunk_overlap):
    chunks = []
    start = 0
    while start < len(documents):
        end = start + chunk_size
        chunk = documents[start:end]
        chunks.append(chunk)
        start = end - chunk_overlap
    return chunks
