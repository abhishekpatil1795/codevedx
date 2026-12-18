import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from main import DataProcessingError, read_records


class ValidationTests(unittest.TestCase):
    def test_invalid_third_line(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "input.csv"
            for row in ("  ,Sam,90", "2,  ,90", "2", "2,Sam,nan", "2,Sam,inf", "2,Sam,101"):
                with self.subTest(row=row):
                    path.write_text("student_id,name,marks\n1,Ana,80\n" + row, encoding="utf-8")
                    with self.assertRaisesRegex(DataProcessingError, "Line 3"):
                        read_records(path)

    def test_missing_header(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "input.csv"
            path.write_text("student_id,name\n1,Ana\n", encoding="utf-8")
            with self.assertRaisesRegex(DataProcessingError, "marks"):
                read_records(path)
