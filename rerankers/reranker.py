from llama_index.core.postprocessor import SentenceTransformerRerank
from llama_index.core import QueryBundle


def create_reranker(top_n=3):
    return SentenceTransformerRerank(
        model="cross-encoder/ms-marco-MiniLM-L-2-v2",
        top_n=top_n,
    )

def rerank_nodes(reranker, question, retrieved_nodes):
    query_bundle = QueryBundle(query_str=question)

    return reranker.postprocess_nodes(
        retrieved_nodes,
        query_bundle=query_bundle,
    )