from llama_index.core.node_parser import SentenceSplitter

def chunk_documents(documents, chunk_size, chunk_overlap):
    splitter = SentenceSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.get_nodes_from_documents(documents)