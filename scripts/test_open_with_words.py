#!/usr/bin/env python3
"""The digest page's "Open for you" shows what the person wrote.

Hidde, 2026-12-22: "i dont understand this please give actual feedback", on a
row with only our summary of it."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import show_digest  # noqa: E402

SECTION = ("**Open for you** (2; everything else handled and recorded, 9 feedback in all)\n\n"
           "| What | Why it waits | Summary |\n|---|---|---|\n"
           "| feedback 12 | your call | Asks for a credit line. |\n"
           "| report 7 | left open | dead on xyz_001 |")


class OpenWithWords(unittest.TestCase):
    def test_words_stand_before_our_note(self):
        out = show_digest.open_with_words(SECTION, {"12": {
            "tree": "The Test Oak", "why": "Great,\nplease add 2008?\n\n[cid:abc]\n\n________________\nFrom: us\nold mail"}})
        self.assertIn("| The Test Oak | “Great, please add 2008?” | Asks for a credit line. |", out)
        self.assertIn("| About | What they wrote | Our note |", out)
        self.assertIn("| report 7 | dead on xyz_001 | left open |", out)
        self.assertNotIn("old mail", out)

    def test_missing_words_are_said(self):
        self.assertIn("words not found (feedback 12)", show_digest.open_with_words(SECTION, {}))


if __name__ == "__main__":
    unittest.main()
