import tempfile
import unittest
from pathlib import Path
from core.database import UDatabase

class DatabaseTests(unittest.TestCase):
    def test_message_and_memory_roundtrip(self):
        with tempfile.TemporaryDirectory() as folder:
            db=UDatabase(str(Path(folder)/"test.db"))
            db.add_message("user","hello")
            self.assertEqual(db.recent_messages()[0]["content"],"hello")
            db.remember("favorite","blue")
            self.assertEqual(db.recall("favorite"),"blue")
