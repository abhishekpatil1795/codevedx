import string
import unittest

from main import check_strength, generate_password


class PasswordToolTests(unittest.TestCase):
    def test_generated_password_meets_length_and_groups(self):
        password = generate_password(16, ["uppercase", "lowercase", "numbers", "symbols"])
        self.assertEqual(len(password), 16)
        self.assertTrue(any(char in string.ascii_uppercase for char in password))
        self.assertTrue(any(char in string.ascii_lowercase for char in password))
        self.assertTrue(any(char in string.digits for char in password))
        self.assertTrue(any(char in "!@#$%^&*()-_=+[]{}:,.?" for char in password))

    def test_strength_rating_and_invalid_length(self):
        self.assertEqual(check_strength("password").rating, "Weak")
        self.assertEqual(check_strength("A_secure_password_2026!").rating, "Strong")
        with self.assertRaises(ValueError):
            generate_password(2, ["uppercase", "lowercase", "numbers"])


if __name__ == "__main__":
    unittest.main()

