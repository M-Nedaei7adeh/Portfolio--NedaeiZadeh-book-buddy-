#MOHAMMAD-NEDAEIZADEH
#STUDY SESSION REGISTRATION MODEL

from dataclasses import dataclass, field, asdict
from datetime import datetime
import uuid
from typing import Dict, Any

@dataclass
class ReadingLog:
    id: str
    book_id: str
    date: str
    pages: int
    note: str = ""

    @classmethod
    def create(cls, book_id: str, pages: int, note: str = ""):
        return cls(id=str(uuid.uuid4()),
                   book_id=book_id,
                   date=datetime.utcnow().isoformat(),
                   pages=int(pages),
                   note=note)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)