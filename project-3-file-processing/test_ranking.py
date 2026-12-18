import unittest

from main import filter_above, sort_by_marks


class RankingTests(unittest.TestCase):
    def test_equal_scores_keep_input_order(self):
        rows = [{"name": name, "marks": mark}
                for name, mark in [("A", 80), ("B", 79.9), ("C", 80), ("D", 90)]]
        passing = filter_above(iter(rows), 80)
        self.assertEqual([r["name"] for r in sort_by_marks(passing)], ["D", "A", "C"])
        self.assertEqual(sort_by_marks(passing, descending=False), [rows[0], rows[2], rows[3]])
        self.assertEqual([r["name"] for r in rows], list("ABCD"))
