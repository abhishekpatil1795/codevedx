import unittest

from main import CHARACTER_GROUPS, generate_password


class SelectionTests(unittest.TestCase):
    def test_defaults_include_all_groups(self):
        password = generate_password(len(CHARACTER_GROUPS))
        for alphabet in CHARACTER_GROUPS.values():
            self.assertTrue(set(password).intersection(alphabet))

    def test_invalid_selections(self):
        for groups in ([], ["missing"], ["numbers", "missing"]):
            with self.subTest(groups=groups), self.assertRaises(ValueError):
                generate_password(12, groups)
