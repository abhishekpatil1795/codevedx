import unittest

from main import generate_password


class LengthTests(unittest.TestCase):
    def test_minimum_size_for_two_groups(self):
        groups = ["numbers", "uppercase"]
        with self.assertRaises(ValueError):
            generate_password(1, groups)
        self.assertRegex(generate_password(2, groups), r"^(?:[A-Z][0-9]|[0-9][A-Z])$")

    def test_digits_only(self):
        for length in (1, 12, 40):
            value = generate_password(length, ["numbers"])
            self.assertEqual(len(value), length)
            self.assertTrue(value.isdigit())
