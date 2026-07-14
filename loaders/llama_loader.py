from pathlib import Path
from llama_index.core import Document, SimpleDirectoryReader


def load_documents(folder_path: Path) -> list[Document]:
    doc = SimpleDirectoryReader(
        input_dir=str(folder_path),
        required_exts=[".pdf", ".txt"],
        recursive=True,
    )
    return doc.load_data()


