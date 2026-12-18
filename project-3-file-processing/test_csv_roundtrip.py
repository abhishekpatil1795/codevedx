import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from main import export_records, read_records


class ExportTests(unittest.TestCase):
    def test_nested_export_preserves_quoted_fields(self):
        rows = [{"student_id": "007", "name": 'Zoë, "Z"', "marks": 88.5}]
        with TemporaryDirectory() as folder:
            path = export_records(iter(rows), Path(folder) / "results" / "marks.csv")
            self.assertIn("88.50", path.read_text(encoding="utf-8"))
            self.assertEqual(read_records(path), rows)

    def test_empty_export_is_readable(self):
        with TemporaryDirectory() as folder:
            path = export_records([], Path(folder) / "empty.csv")
            self.assertEqual(read_records(path), [])
