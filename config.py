import sys
from pathlib import Path

# Project Base Directories
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESOURCE_DIR = BASE_DIR / "resource"
RESOURCE_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR = RESOURCE_DIR  # Alias for compatibility
DB_DIR = BASE_DIR / "chroma_langchain_db"

# Model Configurations (Local PyTorch + Hugging Face)
EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
LLM_MODEL = "Qwen/Qwen2.5-1.5B-Instruct"
MAX_NEW_TOKENS = 512
TEMPERATURE = 0.2
COLLECTION_NAME = "knowledge_base"

# Text Chunking Settings
CHUNK_SIZE = 800
CHUNK_OVERLAP = 150
CHUNK_SEPARATORS = ["\n# ", "\n## ", "\n### ", "\n\n", "\n", " ", ""]

# Retrieval Settings
DEFAULT_TOP_K = 5
SUPPORTED_EXTENSIONS = {".txt", ".md"}

# Ensure UTF-8 stdout encoding on Windows
def configure_windows_encoding():
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

