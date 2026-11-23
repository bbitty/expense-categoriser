# Imports
from pathlib import Path


# Variables
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_FILE = BASE_DIR / "models" / "categoriser_model.pkl"
TRAINING_FILE = BASE_DIR / "data" / "transactions.xlsx"

CONFIDENCE_THRESHOLD = 0.6