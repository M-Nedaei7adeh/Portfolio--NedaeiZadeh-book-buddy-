#mohammad nedaeizadeh
#Logic of calculating study progress

from typing import Dict, Any
from config.logger import get_logger

logger = get_logger(__name__)

def compute_progress(book: Dict[str, Any]) -> float:
    """CALCULATING THE PERCENTAGE OF PROGRESS FOR A BOOK"""
    total = int(book.get("TOTAL_PAGES", 0)) or 0
    read = int(book.get("PAGES_READ", 0)) or 0
    if total <= 0:
        return 0.0
    pct = (read / total) * 100
    return round(pct, 1)