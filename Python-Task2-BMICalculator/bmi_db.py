"""SQLite storage for BMI records."""

import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).with_name("bmi_records.db")


def init_db():
    """Create the records table if it does not exist."""
    with closing(sqlite3.connect(DB_PATH)) as conn, conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL COLLATE NOCASE,
                weight REAL NOT NULL,
                height REAL NOT NULL,
                bmi REAL NOT NULL,
                category TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )


def save_record(name, weight, height, bmi, category):
    """Save one BMI result for a user."""
    created_at = datetime.now().isoformat(sep=" ", timespec="seconds")
    with closing(sqlite3.connect(DB_PATH)) as conn, conn:
        conn.execute(
            "INSERT INTO records (name, weight, height, bmi, category, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (name, weight, height, bmi, category, created_at),
        )


def get_records(name):
    """Return a user's records, oldest first."""
    with closing(sqlite3.connect(DB_PATH)) as conn:
        return conn.execute(
            "SELECT created_at, weight, height, bmi, category "
            "FROM records WHERE name = ? ORDER BY id",
            (name,),
        ).fetchall()