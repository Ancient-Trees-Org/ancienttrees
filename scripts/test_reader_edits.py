#!/usr/bin/env python3
"""reader_edits.py: an edit to a reader's live tree is seen once, and only once."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reader_edits as re_  # noqa: E402


def row(**kw):
    base = {"id": "AAA", "name": "The oak", "species": "Oak", "age": "300", "girth_cm": 420,
            "lat": 52.1, "lng": 5.1, "note": "Big.", "taken_at": "2025-10-03T10:00:00+00:00"}
    base.update(kw)
    return base


TREES = {"aaa": "baarn/brn_099"}


class Edits(unittest.TestCase):
    def doc(self):
        return {"seen": {}}

    def test_first_sight_is_a_snapshot_not_an_edit(self):
        d = self.doc()
        self.assertEqual(re_.scan([row()], TREES, d, "T1"), [])
        self.assertEqual(d["seen"]["aaa"]["tree"], "baarn/brn_099")

    def test_a_changed_name_and_age_is_an_edit(self):
        d = self.doc()
        re_.scan([row()], TREES, d, "T1")
        edits = re_.scan([row(name="The Tortworth oak", age="1000")], TREES, d, "T2")
        self.assertEqual(edits[0][2], ["name", "age"])
        self.assertEqual(re_.waiting(d)[0][0], "aaa")

    def test_a_pin_moved_a_metre_is_not_an_edit(self):
        d = self.doc()
        re_.scan([row()], TREES, d, "T1")
        self.assertEqual(re_.scan([row(lat=52.100004)], TREES, d, "T2"), [])
        self.assertEqual(re_.scan([row(lat=52.1003)], TREES, d, "T3")[0][2], ["lat"])

    def test_a_new_month_on_the_photo_is_an_edit(self):
        d = self.doc()
        re_.scan([row()], TREES, d, "T1")
        self.assertEqual(re_.scan([row(taken_at="2025-04-03T10:00:00+00:00")], TREES, d, "T2")[0][2], ["months"])

    def test_done_takes_the_new_values_in(self):
        d = self.doc()
        re_.scan([row()], TREES, d, "T1")
        new = row(girth_cm=500)
        re_.scan([new], TREES, d, "T2")
        re_.done("AAA", [new], d, "T3")
        self.assertEqual(re_.waiting(d), [])
        self.assertEqual(re_.scan([new], TREES, d, "T4"), [])

    def test_the_note_is_never_kept_as_words(self):
        d = self.doc()
        re_.scan([row(note="My grandmother planted it")], TREES, d, "T1")
        self.assertNotIn("grandmother", str(d))

    def test_the_feed_gets_the_seen_values_by_tree_id(self):
        d = self.doc()
        re_.scan([row()], TREES, d, "T1")
        f = re_.feed_seen(d)["brn_099"]
        self.assertEqual(f["sid"], "aaa")
        self.assertEqual(f["seen"]["girth_cm"], 420)
        self.assertNotIn("note", f["seen"])


if __name__ == "__main__":
    unittest.main()
