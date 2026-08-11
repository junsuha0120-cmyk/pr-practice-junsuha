import unittest

from greet import greet


class GreetTests(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(greet("Junsu"), "Hello, Junsu!")

    def test_strips_whitespace(self):
        self.assertEqual(greet("  Junsu  "), "Hello, Junsu!")

    def test_empty_name_falls_back(self):
        self.assertEqual(greet(""), "Hello, there!")


if __name__ == "__main__":
    unittest.main()
