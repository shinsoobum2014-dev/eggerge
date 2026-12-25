import json
import tempfile
import unittest
from pathlib import Path

from core.settings import load_settings


class SettingsTests(unittest.TestCase):
    def test_defaults(self):
        settings = load_settings("this-file-should-not-exist.json")
        self.assertEqual(settings.log_level, "INFO")
        self.assertEqual(settings.enabled_plugins, ())

    def test_custom_settings(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "uai.json"
            path.write_text(json.dumps({
                "debug": True,
                "log_level": "DEBUG",
                "enabled_plugins": ["sample"],
            }), encoding="utf-8")
            settings = load_settings(path)
            self.assertTrue(settings.debug)
            self.assertEqual(settings.enabled_plugins, ("sample",))

    def test_invalid_level(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "uai.json"
            path.write_text('{"log_level": "LOUD"}', encoding="utf-8")
            with self.assertRaises(ValueError):
                load_settings(path)


if __name__ == "__main__":
    unittest.main()
