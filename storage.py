import json
import sqlite3
from abc import ABC, abstractmethod


class NoteStorage(ABC):
    @abstractmethod
    def save(self, notes):
        pass

    @abstractmethod
    def load(self):
        pass


class JsonStorage(NoteStorage):
    def __init__(self, filename):
        self.filename = filename

    def save(self, notes):
        with open(self.filename, "w") as f:
            json.dump(notes, f)

    def load(self):
        try:
            with open(self.filename, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []


class SqliteStorage(NoteStorage):
    def __init__(self, db_path="notes.db"):
        self.db_path = db_path
        self._create_table()

    def _create_table(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    title TEXT PRIMARY KEY COLLATE NOCASE,
                    content TEXT,
                    studied INTEGER DEFAULT 0
                )
            """)

    def save(self, notes):
        rows = [
            (n["title"], n.get("content", ""), int(bool(n.get("studied", False))))
            for n in notes
        ]
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("DELETE FROM notes")
            conn.executemany(
                "INSERT INTO notes (title, content, studied) VALUES (?, ?, ?)", rows
            )

    def load(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute("SELECT title, content, studied FROM notes").fetchall()
        return [
            {"title": r["title"], "content": r["content"], "studied": bool(r["studied"])}
            for r in rows
        ]