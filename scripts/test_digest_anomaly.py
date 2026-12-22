#!/usr/bin/env python3
"""Google and Bing rows: flagged only against a normal day, and with the reason."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import show_digest  # noqa: E402

NAMES = ("clicks", "impressions")


def table(rows):
    return "| Day | Clicks | Impressions |\n|---|---:|---:|\n" + "\n".join("| %s | %d | %d |" % r for r in rows)


class Anomaly(unittest.TestCase):
    def test_a_normal_day_after_a_peak_is_normal(self):
        odd, _ = show_digest.anomaly(table([("12-12", 4, 39), ("12-13", 6, 32), ("12-14", 7, 644), ("12-15", 33, 700),
                                            ("12-16", 6, 189), ("12-17", 1, 29), ("12-18", 5, 41), ("12-19", 2, 52),
                                            ("12-20", 1, 39)]), (1, 2), NAMES)
        self.assertFalse(odd)

    def test_a_real_fall_says_why(self):
        odd, why = show_digest.anomaly(table([("12-%02d" % d, 3, 200) for d in range(12, 20)] + [("12-20", 1, 40)]),
                                       (1, 2), NAMES)
        self.assertTrue(odd)
        self.assertEqual(why, "impressions down: 40 on 20 Dec, normally about 200")


if __name__ == "__main__":
    unittest.main()
