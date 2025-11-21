#MOHAMMAD NEDAEIZADEH

import logging
import logging.handlers
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "bookbuddy.log"

def get_logger(name: str = "bookbuddy") -> logging.Logger:
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger #RESETTING IS PREVENTED.

    logger.setLevel(logging.DEBUG)
    #FOR HANDLER FILE
    file_handler = logging.handlers.RotatingFileHandler(
        LOG_FILE, maxBytes=1_000_000, backupCount=3, encoding="utf-8"
    )
    file_fmt = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(file_fmt)
    file_handler.setLevel(logging.INFO)

    #  FOR CONSOLE HANDLER  
    console_handler = logging.StreamHandler()
    console_fmt = logging.Formatter("%(message)s")
    console_handler.setFormatter(console_fmt)
    console_handler.setLevel(logging.INFO)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger