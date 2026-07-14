from pathlib import Path

from chunkers.llama_chunker import chunk_documents
from config import (
    CHUNK_OVERLAP,
    CHUNK_SIZE,
    PATH_DATA_DIR,
    PATH_STORAGE_DIR,
    RERANK_TOP_N,
    RETRIEVAL_TOP_K,
)
from embeddings.ollama_model import create_embedding_model
from indexing.indexer import build_or_load_index, retrieve
from llm_generators.ollama_llm import (
    create_llm,
    generate_answer_from_context,
)
from loaders.llama_loader import load_documents
from rerankers.reranker import create_reranker, rerank_nodes

def create_rag_pipeline(
    data_dir: str | Path = PATH_DATA_DIR,
    persist_dir: str | Path = PATH_STORAGE_DIR, 
):
    data_dir = Path(data_dir)
    persist_dir = Path(persist_dir)

    documents = load_documents(data_dir)

    if not documents:
        raise ValueError(
            f"No PDF or TXT documents found in: {data_dir}"
        )
    
    nodes = chunk_documents(
        documents=documents,
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )

    embed_model = create_embedding_model()

    index = build_or_load_index(
        nodes=nodes,
        embed_model=embed_model,
        persist_dir=str(persist_dir),
    )

    reranker = create_reranker(
        top_n=RERANK_TOP_N,
    )

    llm = create_llm()

    return {
        "index": index,
        "reranker": reranker,
        "llm": llm,
    }


def answer_question(
    pipeline: dict,
    question: str,
):
    question = question.strip()

    if not question:
        raise ValueError("Question cannot be empty.")

    retrieved_nodes = retrieve(
        index=pipeline["index"],
        question=question,
        top_k=RETRIEVAL_TOP_K,
    )

    if not retrieved_nodes:
        return "I don't know.", []

    reranked_nodes = rerank_nodes(
        reranker=pipeline["reranker"],
        question=question,
        retrieved_nodes=retrieved_nodes,
    )

    context_chunks = [
        node.node.get_content()
        for node in reranked_nodes
    ]

    answer = generate_answer_from_context(
        question=question,
        context_chunks=context_chunks,
        llm=pipeline["llm"],
    )

    sources = sorted({
        node.node.metadata.get("file_name", "Unknown")
        for node in reranked_nodes
    })

    return answer, sources
