
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATABASE_PATH = BASE_DIR / "streamsphere.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    if not SCHEMA_PATH.exists():
        raise FileNotFoundError("schema.sql not found")

    schema = SCHEMA_PATH.read_text(encoding="utf-8")

    with get_connection() as connection:
        connection.executescript(schema)

    print("StreamSphere database initialized successfully!")


def check_database():
    with get_connection() as connection:
        result = connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()

    return [row["name"] for row in result]


if __name__ == "__main__":
    initialize_database()
    print("Database tables:", check_database())

