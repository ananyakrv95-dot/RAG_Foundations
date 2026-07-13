from llama_index.core import VectorStoreIndex

def build_index(chunks, embed_model):
    return VectorStoreIndex.from_documents(
        chunks,
        embed_model=embed_model,
    )

def retrieve(index, question, top)