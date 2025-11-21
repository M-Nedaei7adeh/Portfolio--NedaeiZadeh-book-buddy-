#MOHAMMAD NEDAEIZADEH

from dataclasses import dataclass, field, asdict
from typing import Optional, Dict, Any
import uuid
from datetime import datetime

#UNIQUE IDENTIFIER FOR EACH BOOK

@dataclass
class Book:
    id: str
    title: str
    author: str
    genre: Optional[str]
    total_pages: int
    added_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    pages_read: int = 0
    rating: Optional[int] = None
    notes: Optional[str] = None
    status: str = field(default="not started")  # NOT STARTED / READING / COMPLETED
    type: str = field(default="book")  # BOOK / EBOOK / AUDIOBOOK

#PROGRESS UPDATE
    def update_progress(self, pages: int, note: Optional[str] = None):
        """INCREASE PAGES READ FOR THIS BOOK"""
        if pages < 0:
            raise ValueError("pages must be non-negative")
        self.pages_read += pages
        if self.pages_read >= self.total_pages:
            self.pages_read = self.total_pages
            self.status = "completed"
        else:
            self.status = "reading"
        if note:
            self.notes = (self.notes or "") + f"\n{note}"

#CREATING AN INSTANCE OF A DICTIONARY
    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        """CREATE AN INSTANCE OF THE DICTIONARY"""
        # COMPATIBILITY WITH DATA THAT MAY LACK AN ID
        _id = data.get("id") or str(uuid.uuid4())
        return cls(
            id=_id,
            title=data["title"],
            author=data.get("author", ""),
            genre=data.get("genre"),
            total_pages=int(data.get("total_pages", 0)),
            added_at=data.get("added_at", datetime.utcnow().isoformat()),
            pages_read=int(data.get("pages_read", 0)),
            rating=data.get("rating"),
            notes=data.get("notes"),
            status=data.get("status", "not started"),
            type=data.get("type", "book"),)
    
#PAGE VALIDATION
    @staticmethod
    def validate_pages(pages) -> bool:
        """VALIDATION OF PAGE VALUES​​(STATIC METHOD)"""
        try:
            p = int(pages)
            return p >= 0
        except Exception:
            return False

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    def display_summary(self) -> str:
        pct = (self.pages_read / self.total_pages * 100) if self.total_pages else 0
        return f"{self.title} by {self.author} [{self.genre}] - {self.pages_read}/{self.total_pages} pages read ({pct:.1f}%)"