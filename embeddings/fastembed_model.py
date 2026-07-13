from llama_index.embeddings.fastembed import FastEmbedEmbedding

def create_embedding_model():
    model = FastEmbedEmbedding(
        model_name="BAAI/bge-small-en-v1.5"
    )
    return model