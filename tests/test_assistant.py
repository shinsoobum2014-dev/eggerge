import tempfile
import unittest
from pathlib import Path
from core.assistant import UAssistant
from core.database import UDatabase

class AssistantTests(unittest.TestCase):
    def test_chat_is_persisted(self):
        with tempfile.TemporaryDirectory() as folder:
            assistant=UAssistant(UDatabase(str(Path(folder)/"test.db")))
            reply=assistant.chat("안녕")
            self.assertIn("UAI",reply)
            self.assertEqual(len(assistant.db.recent_messages()),2)
    def test_remember_command(self):
        with tempfile.TemporaryDirectory() as folder:
            assistant=UAssistant(UDatabase(str(Path(folder)/"test.db")))
            assistant.chat("/remember color=blue")
            self.assertEqual(assistant.db.recall("color"),"blue")
