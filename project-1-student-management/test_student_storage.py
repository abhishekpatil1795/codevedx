import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from main import Student, StudentManager


class StorageTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "students.json"
        self.manager = StudentManager(self.path)

    def test_reload_after_each_change(self):
        self.manager.add(Student("007", "Zoë", "Math", 88))
        reopened = StudentManager(self.path)
        self.assertEqual(reopened.find("007").name, "Zoë")
        reopened.update("007", "Ana", "Art", 99.5)
        self.assertEqual(StudentManager(self.path).find("007"), Student("007", "Ana", "Art", 99.5))
        reopened.delete("007")
        self.assertEqual(StudentManager(self.path).students, [])
