import unittest
from unittest.mock import patch

from main import read_marks, read_non_empty


@patch("builtins.print")
class PromptTests(unittest.TestCase):
    def test_invalid_marks_then_boundary(self, output):
        for limit in (0, 100):
            with patch("builtins.input", side_effect=["bad", "nan", "-1", "101", str(limit)]):
                self.assertEqual(read_marks(), limit)

    def test_blank_name_then_trimmed_value(self, output):
        with patch("builtins.input", side_effect=["  ", " Mia "]):
            self.assertEqual(read_non_empty("Name"), "Mia")
