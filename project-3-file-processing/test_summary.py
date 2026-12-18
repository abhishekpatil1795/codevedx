import unittest

from main import summarize


class SummaryTests(unittest.TestCase):
    def test_no_matching_students(self):
        self.assertEqual(summarize([]), {
            "count": 0, "average": None, "highest": None, "lowest": None,
        })

    def test_round_average_after_aggregation(self):
        rows = ({"marks": score} for score in (0, 100, 100))
        self.assertEqual(summarize(rows), {
            "count": 3, "average": 66.67, "highest": 100, "lowest": 0,
        })
