import tempfile
import unittest
from pathlib import Path
from core.assistant import UAssistant
from core.database import UDatabase
class FakeModel:
    def generate(self,prompt,**options): return "테스트 답변"
    def status(self): return {"model_status":"test"}
    def download(self): return "test.gguf"
class AssistantTests(unittest.TestCase):
    def test_chat_is_persisted(self):
        with tempfile.TemporaryDirectory() as folder:
            assistant=UAssistant(UDatabase(str(Path(folder)/"test.db")),model=FakeModel())
            self.assertEqual(assistant.chat("질문"),"테스트 답변")
            self.assertEqual(len(assistant.db.recent_messages()),2)
    def test_remember_command(self):
        with tempfile.TemporaryDirectory() as folder:
            assistant=UAssistant(UDatabase(str(Path(folder)/"test.db")),model=FakeModel())
            assistant.chat("/remember color=blue")
            self.assertEqual(assistant.db.recall("color"),"blue")
    def test_model_status_command(self):
        with tempfile.TemporaryDirectory() as folder:
            assistant=UAssistant(UDatabase(str(Path(folder)/"test.db")),model=FakeModel())
            self.assertIn("test",assistant.chat("/model status"))
