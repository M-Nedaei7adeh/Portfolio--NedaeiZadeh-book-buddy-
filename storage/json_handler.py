#MOHAMMAD.NEDAEIZADEH
#READING AND WRITING DATA TO A JSON FILE

import json
from pathlib import Path
from typing import Dict, Any, List
from config.logger import get_logger

logger = get_logger(__name__)

DATA_FILE = Path("data.json")

def load_data() -> Dict[str, Any]:
    """LOAD DATA FROM JSON FILE; RETURNS THE ORIGINAL STRUCTURE IF FILE DOES NOT EXIST"""
    if not DATA_FILE.exists():
        logger.info("DATA FILE NOT FOUND, INITIALIZING NEW DATA STORE!!!")
        return {"books": [], "logs": []}
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)
def save_data(data: Dict[str, Any]):
    """SAVE DATA IN JSON FILE"""
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    logger.info(f"Data saved to {DATA_FILE}!!")
def import_data(import_file: str):
    """IMPORT BOOK DATA FROM ANOTHER JSON FILE"""
    from pathlib import Path
    path = Path(import_file)

    if not path.exists():
        print(f"File '{import_file}' not found!")
        return

    #Reading input file data
    with path.open("r", encoding="utf-8") as f:
        imported_data = json.load(f)

    # Upload the main program file
    data = load_data()

    # Merging new books with existing books
    imported_books = imported_data.get("books", [])
    imported_logs = imported_data.get("logs", [])

    data["books"].extend(imported_books)
    data["logs"].extend(imported_logs)

    save_data(data)
    print(f"Imported {len(imported_books)} books and {len(imported_logs)} logs successfully!")