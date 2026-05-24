import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
VECTORDB_DIR = PROJECT_ROOT / "data" / "vectordb"
DEFAULT_PDF_NAME = "genetic_report.pdf"

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral")
EMBED_MODEL = os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
RETRIEVAL_K = 2
MAX_CONTEXT_CHARS = 3500
LLM_NUM_PREDICT = 400

DASA_BLUE = "#003DA5"
DASA_BLUE_DARK = "#002855"
DASA_BLUE_LIGHT = "#E8F0FA"
DASA_ACCENT = "#0066CC"
