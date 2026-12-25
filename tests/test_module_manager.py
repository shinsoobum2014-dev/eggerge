import unittest

from core.module_manager import ModuleManager


class ModuleManagerTests(unittest.TestCase):
    def test_lists_all_planned_modules(self):
        modules = ModuleManager().list_modules()
        self.assertEqual(
            {item.name for item in modules},
            {"ULLM", "UTraining", "UAgent", "UMemory", "UDatabase", "UReasoning"},
        )

    def test_rejects_unknown_module(self):
        with self.assertRaises(ValueError):
            ModuleManager().load_module("not-a-module")


if __name__ == "__main__":
    unittest.main()
