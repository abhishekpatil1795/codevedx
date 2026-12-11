import csv
import tempfile
import unittest
from pathlib import Path

from main import DataProcessingError, export_records, filter_above, read_records, sort_by_marks, summarize


class FileProcessingTests(unittest.TestCase):
    def test_read_filter_sort_summarize_and_export(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "students.csv"
            source.write_text("student_id,name,marks\n1,Asha,80\n2,Ravi,60\n", encoding="utf-8")
            records = read_records(source)
            self.assertEqual(len(filter_above(records, 70)), 1)
            self.assertEqual(sort_by_marks(records)[0]["student_id"], "1")
            self.assertEqual(summarize(records)["average"], 70.0)
            output = export_records(records, root / "out.csv")
            with output.open(newline="", encoding="utf-8") as stream:
                self.assertEqual(len(list(csv.DictReader(stream))), 2)

    def test_invalid_marks_raise_clear_error(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "bad.csv"
            source.write_text("student_id,name,marks\n1,Asha,not-a-number\n", encoding="utf-8")
            with self.assertRaises(DataProcessingError):
                read_records(source)


if __name__ == "__main__":
    unittest.main()

