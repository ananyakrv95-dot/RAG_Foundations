from llama_index.core import VectorStoreIndex, StorageContext, load_index_from_storage
from llama_index.core.vector_stores import SimplevectorStore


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


def build_indexing(nodes, embed_model):
    PERSIST_DIR="./storage"

    if os.path.exists(PERSIST_DIR):
        print("Loading existing index from disk...")
        storage_context = StorageContext.from_defaults(persist_dir=PERSIST_DIR)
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

        index.storage_context.persist(persist_dir=PERSIST_DIR)

    return index