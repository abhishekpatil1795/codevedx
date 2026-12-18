import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from main import Student, StudentManager


class SearchTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "students.json"
        self.manager = StudentManager(self.path)

    def test_casefold_and_partial_id(self):
        student = Student("CS-014", "Straße", "Math", 90)
        self.manager.add(student)
        self.manager.add(Student("IT-015", "Sam", "Art", 70))
        self.assertEqual(self.manager.search("STRASSE"), [student])
        self.assertEqual(self.manager.search("cs-0"), [student])
        self.assertEqual(self.manager.search("missing"), [])
