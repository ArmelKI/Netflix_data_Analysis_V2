import unittest
from fractions import Fraction

from catalogue import country_rankings, report


class CatalogueTest(unittest.TestCase):
    def test_fractional_credits_split_between_distinct_non_empty_labels(self):
        rows = [{"country": "France, Belgium, France, "}, {"country": "France"}, {"country": ""}]
        full, shared, unknown, multi_country = country_rankings(rows)
        self.assertEqual(full, {"France": 2, "Belgium": 1})
        self.assertEqual(shared, {"France": Fraction(3, 2), "Belgium": Fraction(1, 2)})
        self.assertEqual((unknown, multi_country), (1, 1))

    def test_snapshot_matches_the_documented_cutoff_and_preserves_known_title_totals(self):
        snapshot = report()
        self.assertEqual(snapshot["through"], "2021-09-25")
        self.assertEqual(snapshot["all"]["titles"], 8807)
        self.assertEqual(snapshot["all"]["unknown"], 831)
        self.assertEqual(snapshot["movies"]["titles"] + snapshot["shows"]["titles"], snapshot["all"]["titles"])
        for key in ("all", "movies", "shows"):
            table = snapshot[key]
            self.assertEqual(table["titles"] - table["unknown"], table["creditedTitles"])
            self.assertGreater(table["mentions"], table["creditedTitles"])


if __name__ == "__main__":
    unittest.main()
