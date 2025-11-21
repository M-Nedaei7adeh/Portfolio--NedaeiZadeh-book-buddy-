#MOHAMMAD NEDAEIZADEH
#AudioBook class that inherits from Book and has audio-specific methods/properties

from models.book import Book
from typing import Dict, Any

class AudioBook(Book):
    def __init__(self, *args, duration_minutes: int = 0, narrator: str = "", **kwargs):
        super().__init__(*args, **kwargs)
        self.duration_minutes = int(duration_minutes)
        self.narrator = narrator
        self.type = "audiobook"

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        base = Book.from_dict(data)
        obj = cls(**base.to_dict(),
                  duration_minutes=int(data.get("duration_minutes", 0)),
                  narrator=data.get("narrator", ""))
        return obj

    def display_summary(self) -> str:
        base = super().display_summary()
        return f"{base} (AudioBook, narrator={self.narrator})"
