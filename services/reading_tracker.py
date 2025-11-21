#mohammad nedaeizadeh
#Higher logic for adding books, recording sessions, and listing

from typing import Dict, Any, List, Optional
from models.book import Book
from models.ebook import EBook
from models.audiobook import AudioBook
from models.reading_log import ReadingLog
from storage.json_handler import load_data, save_data
from config.logger import get_logger
from utils.decorators import log_action

logger = get_logger(__name__)

@log_action("add_book")
def add_book(book_obj: Book):
    data = load_data()
    data["books"].append(book_obj.to_dict())
    save_data(data)
    logger.info(f"Book '{book_obj.title}' added.")

@log_action("list_books")
def list_books() -> List[Dict[str, Any]]:
    data = load_data()
    return data.get("books", [])

@log_action("find_book_by_title")
def find_book_by_title(title: str) -> Optional[Dict[str, Any]]:
    data = load_data()
    for b in data.get("books", []):
        if b.get("title", "").lower() == title.lower():
            return b
    return None

@log_action("log_reading")
def log_reading(title: str, pages: int, note: str = "") -> bool:
    """Record a reading session for a specific book (by title)"""
    data = load_data()
    for idx, b in enumerate(data.get("books", [])):
        if b.get("title", "").lower() == title.lower():
#UPDATE READ PAGES
            b["pages_read"] = int(b.get("pages_read", 0)) + int(pages)
            if b["pages_read"] >= int(b.get("total_pages", 0)):
                b["pages_read"] = int(b.get("total_pages", 0))
                b["status"] = "completed"
            else:
                b["status"] = "reading"
#SESSION LOG RECORDING
            log = ReadingLog.create(book_id=b["id"], pages=pages, note=note).to_dict()
            data.setdefault("logs", []).append(log)
            save_data(data)
            logger.info(f"Logged reading for '{title}': +{pages} pages")
            return True
    logger.warning(f"Book titled '{title}' not found")
    return False
@log_action("export_data")
def get_data_store() -> Dict[str, Any]:
    return load_data()