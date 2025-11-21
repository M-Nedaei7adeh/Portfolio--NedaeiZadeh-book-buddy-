#mohammad nedaeizadeh
#EXPORT DATA TO JSON OR PICKLE FORMATS

import json
import pickle
from pathlib import Path
from typing import Dict, Any
from config.logger import get_logger

logger = get_logger(__name__)

def export_json(data: Dict[str, Any], filename: str):
    path = Path(filename)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    logger.info(f"Data exported to JSON: {path}")

def export_pickle(data: Dict[str, Any], filename: str):
    path = Path(filename)
    with path.open("wb") as f:
        pickle.dump(data, f)
    logger.info(f"Data exported to Pickle: {path}")