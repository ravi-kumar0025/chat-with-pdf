from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PDF_FILE_PATH = BASE_DIR / "test.pdf"
PAGES_DELIMITER = "\n\n----Next page here chalo----\n"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
EMBEDDING_MODEL = "qwen3-embedding:latest"
EMBEDDING_DIMENSIONS = 4096
QDRANT_URL = "http://localhost:6333"
COLLECTION_NAME = "DAV_MID_SEM"
CHAT_MODEL = "qwen2.5:3b"
RETRIEVAL_COUNT = 5

