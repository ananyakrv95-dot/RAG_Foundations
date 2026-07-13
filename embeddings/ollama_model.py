from llama_index.embeddings.ollama import OllamaEmbedding

def create_embedding_model():
    model = OllamaEmbedding(
        model_name="nomic-embed-text",
        base_url="http://localhost:11434"
    )
    return model

    