from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
VECTORDB_DIR = PROJECT_ROOT / "data" / "vectordb"
DEFAULT_PDF_NAME = "genetic_report.pdf"

DASA_BLUE = "#003DA5"
DASA_BLUE_DARK = "#002855"
DASA_BLUE_LIGHT = "#E8F0FA"
DASA_ACCENT = "#0066CC"
