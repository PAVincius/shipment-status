"""Shipment storage in SQLite."""

import sqlite3
import os
from pathlib import Path
from typing import Optional

MIGRATIONS = Path(__file__).resolve().parent.parent / "migrations"


def connect(path: str = ":memory:") -> sqlite3.Connection:
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    return db


def migrate(db: sqlite3.Connection) -> list[str]:
    """Apply new migrations in name order, and return the names applied."""
    db.execute("CREATE TABLE IF NOT EXISTS schema_migrations (name TEXT PRIMARY KEY)")
    done = {row["name"] for row in db.execute("SELECT name FROM schema_migrations")}
    applied = []
    for file in sorted(MIGRATIONS.glob("*.sql")):
        if file.name not in done:
            db.executescript(file.read_text(encoding="utf-8"))
            db.execute("INSERT INTO schema_migrations (name) VALUES (?)", (file.name,))
            applied.append(file.name)
    db.commit()
    return applied


def add_shipment(db: sqlite3.Connection, **columns: str | None) -> None:
    """Insert one shipment. Column names come from code, never from a request."""
    names = ", ".join(columns)
    marks = ", ".join("?" for _ in columns)
    db.execute(f"INSERT INTO shipments ({names}) VALUES ({marks})", tuple(columns.values()))
    db.commit()


def find_shipment(db: sqlite3.Connection, tracking_number: str) -> Optional[sqlite3.Row]:
    query = "SELECT * FROM shipments WHERE tracking_number = ?"
    return db.execute(query, (tracking_number,)).fetchone()
