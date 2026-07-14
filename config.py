from pathlib import Path
import os

PATH_BASE_DIR = Path(__file__).resolve().parent

PATH_DATA_DIR = PATH_BASE_DIR / "data"
PATH_UPLOAD_DIR = PATH_DATA_DIR / "uploads"
PATH_STORAGE_DIR = PATH_BASE_DIR / "storage"

OS_BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

RETRIEVAL_TOP_K = 5
RERANK_TOP_N = 3