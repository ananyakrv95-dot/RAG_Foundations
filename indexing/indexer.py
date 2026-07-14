from llama_index.core import VectorStoreIndex, StorageContext, load_index_from_storage
from llama_index.core.vector_stores import SimplevectorStore
from pathlib import Path


def build_index(chunks, embed_model):
    return VectorStoreIndex(
        nodes=nodes,
        embed_model=embed_model,
    )

def retrieve(index, question, top_k=3):
    retriever = index.as_retriever(
        similarity_top_k=top_k
    )
    return rretriever.retrieve(question)


def build_or_load_index(nodes, embed_model, persist_dir):
    

    if os.path.exists(persist_dir):
        print("Loading existing index from disk...")
        storage_context = StorageContext.from_defaults(persist_dir=persist_dir)
        index = load_index_from_storage(storage_context, embed_model=embed_model)
    else:
         print("Creating new index and persisting it...")
        vector_store = SimpleVectorStore()

        storage_context = StrorageContext.from_defaults(vector_store=vector_store)

        index = VectorStoreIndex(
            nodes=nodes,
            embed_model=embed_model,
            storage_context=storage_context
        )

        index.storage_context.persist(persist_dir=persist_dir)

    return index 