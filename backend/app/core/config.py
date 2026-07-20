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