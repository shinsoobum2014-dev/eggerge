"""Persistent UAI memory facade."""
from .database import UDatabase

class UMemory:
    def __init__(self, database: UDatabase | None = None):
        self.database = database or UDatabase()

    def remember(self, key: str, value):
        self.database.remember(key, value)

    def recall(self, key: str):
        return self.database.recall(key)

    def search(self, query: str):
        return self.database.search_memories(query)
