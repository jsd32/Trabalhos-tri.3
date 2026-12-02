import sqlite3
from datetime import datetime
from pathlib import Path

from backend.logging_config import logger

DB_FILE = Path(__file__).resolve().parent / "scores.db"


def initialise_database():
    """Create the score table if it does not already exist."""
    try:
        with sqlite3.connect(DB_FILE) as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS scores (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    player_name TEXT NOT NULL,
                    score INTEGER NOT NULL,
                    difficulty TEXT NOT NULL,
                    achieved_at TEXT NOT NULL
                )
                """
            )
        logger.info("Score database initialised.")
    except sqlite3.Error:
        logger.exception("Could not initialise the score database.")
        raise


def save_score(player_name, score, difficulty="Not selected"):
    """Save one completed run. Returns True on success, False on failure."""
    player_name = str(player_name).strip()[:30]
    if not player_name:
        player_name = "Anonymous"

    try:
        with sqlite3.connect(DB_FILE) as connection:
            connection.execute(
                "INSERT INTO scores (player_name, score, difficulty, achieved_at) VALUES (?, ?, ?, ?)",
                (player_name, int(score), str(difficulty), datetime.now().astimezone().isoformat(timespec="seconds"))
            )
        logger.info("Saved score for %s: %s (%s).", player_name, score, difficulty)
        return True
    except (sqlite3.Error, TypeError, ValueError):
        logger.exception("Could not save score for player %r.", player_name)
        return False


def get_top_scores(limit=10):
    """Return the highest scores as (name, score, difficulty, date) tuples."""
    try:
        with sqlite3.connect(DB_FILE) as connection:
            cursor = connection.execute(
                "SELECT player_name, score, difficulty, achieved_at FROM scores ORDER BY score DESC, achieved_at ASC LIMIT ?",
                (max(1, int(limit)),)
            )
            return cursor.fetchall()
    except (sqlite3.Error, TypeError, ValueError):
        logger.exception("Could not retrieve ranking records.")
        return []
