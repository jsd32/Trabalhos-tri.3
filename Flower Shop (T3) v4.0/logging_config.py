import logging
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent / "error.log"

logger = logging.getLogger("flower_shop")
logger.setLevel(logging.INFO)

if not logger.handlers:
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    ))
    logger.addHandler(file_handler)

logger.propagate = False
