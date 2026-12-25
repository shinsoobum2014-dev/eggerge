"""SQLite persistence layer for UAI."""
import json
import sqlite3
from pathlib import Path
from typing import Any

class UDatabase:
    def __init__(self, path: str = "data/uai.db"):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def connect(self):
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        return connection

    def _initialize(self):
        with self.connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL CHECK(role IN ('user','assistant','system')),
                content TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )""")
            db.execute("""CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key TEXT NOT NULL UNIQUE,
                value TEXT NOT NULL,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )""")
            db.execute("""CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY, value TEXT NOT NULL
            )""")

    def add_message(self, role: str, content: str):
        if role not in {"user", "assistant", "system"}:
            raise ValueError("Invalid conversation role.")
        with self.connect() as db:
            cursor = db.execute("INSERT INTO conversations(role,content) VALUES(?,?)", (role, content))
            return cursor.lastrowid

    def recent_messages(self, limit: int = 50):
        with self.connect() as db:
            rows = db.execute("SELECT role,content,created_at FROM conversations ORDER BY id DESC LIMIT ?", (max(1,min(limit,500)),)).fetchall()
        return [dict(row) for row in reversed(rows)]

    def clear_conversation(self):
        with self.connect() as db:
            db.execute("DELETE FROM conversations")

    def remember(self, key: str, value: Any):
        with self.connect() as db:
            db.execute("INSERT INTO memories(key,value,updated_at) VALUES(?,?,CURRENT_TIMESTAMP) ON CONFLICT(key) DO UPDATE SET value=excluded.value,updated_at=CURRENT_TIMESTAMP",
                       (key, json.dumps(value, ensure_ascii=False)))

    def recall(self, key: str):
        with self.connect() as db:
            row = db.execute("SELECT value FROM memories WHERE key=?", (key,)).fetchone()
        return json.loads(row["value"]) if row else None

    def search_memories(self, query: str, limit: int = 10):
        words = [w for w in query.lower().split() if len(w) > 1][:8]
        if not words:
            return []
        clauses = " OR ".join(["lower(key || ' ' || value) LIKE ?" for _ in words])
        params = [f"%{w}%" for w in words] + [max(1,min(limit,50))]
        with self.connect() as db:
            rows = db.execute(f"SELECT key,value,updated_at FROM memories WHERE {clauses} ORDER BY updated_at DESC LIMIT ?", params).fetchall()
        return [{"key":r["key"],"value":json.loads(r["value"]),"updated_at":r["updated_at"]} for r in rows]
