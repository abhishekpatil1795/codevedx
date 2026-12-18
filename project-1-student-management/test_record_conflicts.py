import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from main import Student, StudentManager


class ConflictTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "students.json"
        self.manager = StudentManager(self.path)

    def test_failed_changes_preserve_original(self):
        original = Student("A", "Mia", "Art", 70)
        self.manager.add(original)
        with self.assertRaises(ValueError):
            self.manager.add(Student("A", "Ben", "Math", 90))
        with self.assertRaises(ValueError):
            self.manager.update("B", "Ben", "Math", 90)
        with self.assertRaises(ValueError):
            self.manager.delete("B")
        self.assertEqual(StudentManager(self.path).students, [original])
