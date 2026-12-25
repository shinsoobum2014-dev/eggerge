import unittest

from core.toolbox import list_tools, run_tool, tool_count


class ToolboxTests(unittest.TestCase):
    def test_registry_has_over_one_hundred_tools(self):
        self.assertGreaterEqual(tool_count(), 100)
        self.assertEqual(tool_count(), len(list_tools()))

    def test_text_tool(self):
        self.assertEqual(run_tool("text.upper", {"text": "hello"}), "HELLO")

    def test_math_tool(self):
        self.assertEqual(run_tool("math.add", {"a": 12, "b": 30}), 42)

    def test_hash_tool(self):
        result = run_tool("hash.sha256", {"text": "UAI"})
        self.assertEqual(len(result), 64)

    def test_unknown_tool(self):
        with self.assertRaises(ValueError):
            run_tool("not.real", {})

    def test_reject_non_object_arguments(self):
        with self.assertRaises(ValueError):
            run_tool("text.upper", [])


if __name__ == "__main__":
    unittest.main()
