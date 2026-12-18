import unittest

from main import check_strength


class FeedbackTests(unittest.TestCase):
    def test_common_password_case_variants(self):
        for sample in ("PASSWORD123", "PaSsWoRd123"):
            result = check_strength(sample)
            self.assertEqual((result.rating, result.score), ("Weak", 0))
            self.assertIn("Avoid common passwords.", result.suggestions)

    def test_repeated_character_penalty(self):
        varied = check_strength("Abc!2345xyzQ")
        repeated = check_strength("Abc!2345xxxQ")
        self.assertEqual(repeated.score, varied.score - 1)
        self.assertIn("Avoid repeating the same character many times.", repeated.suggestions)
