"""An obvious hold never reaches Hidde's inspect page (Hidde, 2026-12-07:
"you didnt need my opinion for these right? please learn from this")."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inspect_readers as ir  # noqa: E402


def row(reason, verdict="hold"):
    return {"verdict": verdict, "reason": reason}


class ObviousHold(unittest.TestCase):
    def test_closed_facts_stay_off_his_page(self):
        for reason in (
            "the woodland is behind university guards: not_public, standard mail asks",
            "inside a military zone: not_public",
            "a phone shot of a printed picture: not_theirs",
            "hold: dead, the crown is bare and split",
            "wrong_subject: a stump by the carousel",
        ):
            self.assertTrue(ir.obvious_hold(row(reason)), reason)

    def test_a_judgement_call_still_reaches_him(self):
        for reason in (
            "two yews: not_special",
            "not_public? doubt_location, the pin is in a field",
            "bad_frame: only leaves",
            "no code at all",
        ):
            self.assertFalse(ir.obvious_hold(row(reason)), reason)

    def test_only_holds(self):
        self.assertFalse(ir.obvious_hold(row("not_public", verdict="publish")))

    def test_a_code_inside_another_word_does_not_count(self):
        self.assertFalse(ir.obvious_hold(row("undead_thing")))


if __name__ == "__main__":
    unittest.main()
