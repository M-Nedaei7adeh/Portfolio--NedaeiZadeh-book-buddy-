#MOHAMMAD NEDAEIZADEH
#EBook class that inherits from Book and has its own method/property

from models.book import Book
from dataclasses import replace
from typing import Dict, Any

class EBook(Book):
    def __init__(self, *args, file_format: str = "epub", **kwargs):
        super().__init__(*args, **kwargs)
        self.file_format = file_format
        self.type = "ebook"

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        base = Book.from_dict(data)
        obj = cls(**base.to_dict(), file_format=data.get("file_format", "epub"))
        return obj

    def display_summary(self) -> str:
        base = super().display_summary()
        return f"{base} (EBook, format={self.file_format})"