#mohammad nedaeizadeh
#Save and load as pickle (for educational purposes)

import pickle
from pathlib import Path
from typing import Any
from config.logger import get_logger

logger = get_logger(__name__)
PICKLE_FILE = Path("data.pkl")

def save_pickle(obj: Any, filename: str = None):
    path = Path(filename) if filename else PICKLE_FILE
    with path.open("wb") as f:
        pickle.dump(obj, f)
    logger.info(f"Data pickled to {path}")

def load_pickle(filename: str = None):
    path = Path(filename) if filename else PICKLE_FILE
    if not path.exists():
        logger.info("Pickle file not found.")
        return None
    with path.open("rb") as f:
        return pickle.load(f)