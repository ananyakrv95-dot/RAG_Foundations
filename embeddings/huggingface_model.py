from llama_index.embeddings.huggingface import HuggingFaceEmbedding

def create_embedding_model():
    model = HuggingFaceEmbedding(
        model_name="BAAI/bge-small-en-v1.5"
    )
    return model