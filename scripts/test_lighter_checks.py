#!/usr/bin/env python3
"""The three checks changed on 2026-12-28: weekly review, buttons on the Mac,
small photographs reported and not red. Run: python3 scripts/test_lighter_checks.py"""
import datetime as D
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ios_buttons as b  # noqa: E402
import photocheck as p  # noqa: E402
import review_due as r  # noqa: E402


class Lighter(unittest.TestCase):
    def test_review_is_due_after_a_week_and_other_reviews_do_not_count(self):
        text = "## 2026-12-30 code (full)\n\n## 2026-12-29 compliance\n\n## 2026-12-28\n"
        self.assertFalse(r.due(text, D.date(2027, 1, 3)))
        self.assertTrue(r.due(text, D.date(2027, 1, 4)))
        self.assertTrue(r.due("", D.date(2027, 1, 4)))

    def test_the_halves_take_turns_and_rest_when_nothing_changed(self):
        self.assertEqual(b.turn({}, "a"), "SignedOut")
        one = {"SignedOut": {"status": "pass", "code": "a", "when": "2026-12-29"}}
        self.assertEqual(b.turn(one, "a"), "SignedIn")
        both = dict(one, SignedIn={"status": "pass", "code": "a", "when": "2026-12-30"})
        self.assertIsNone(b.turn(both, "a"))
        self.assertEqual(b.turn(both, "b"), "SignedOut")
        both["SignedIn"]["status"] = "fail"
        self.assertEqual(b.turn(both, "a"), "SignedIn")

    def test_it_stops_before_the_morning(self):
        self.assertEqual(b.minutes_left(D.datetime(2026, 12, 29, 3, 0)), 120)
        self.assertEqual(b.minutes_left(D.datetime(2026, 12, 29, 6, 10)), 30)

    def test_only_a_photograph_that_does_not_load_is_red(self):
        soft = ("/x", "phone", "SOFT", "a.jpg", "stretched")
        gone = ("/x", "phone", "BROKEN", "b.jpg", "did not load")
        self.assertEqual(p.verdict([soft], report=True), 0)
        self.assertEqual(p.verdict([soft, gone], report=True), 1)
        self.assertEqual(p.verdict([soft], report=False), 1)
        self.assertEqual(p.verdict([], report=True), 0)


if __name__ == "__main__":
    unittest.main()
