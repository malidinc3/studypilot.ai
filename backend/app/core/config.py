from pathlib import Path

# Projenin kök klasörü
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# data klasörü
DATA_DIR = PROJECT_ROOT / "data"

# Alt klasörler
DATABASE_DIR = DATA_DIR / "database"
UPLOADS_DIR = DATA_DIR / "uploads"
PROCESSED_DIR = DATA_DIR / "processed"
SAMPLES_DIR = DATA_DIR / "samples"

# Dosyalar
DATABASE_PATH = DATABASE_DIR / "studypilot.db"

# Ollama yapılandırması
OLLAMA_HOST = "http://localhost:11434"
EMBEDDING_MODEL = "nomic-embed-text"

QDRANT_STORAGE_PATH = DATA_DIR / "qdrant"
QDRANT_COLLECTION_NAME = "study_chunks"

LLM_MODEL = "qwen2.5:3b"

RAG_TOP_K = 5
RAG_SCORE_THRESHOLD = 0.57