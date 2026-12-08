#!/usr/bin/env python3
"""Tests for scripts/season_seen.py: what a photograph shows (Hidde, 2026-12-08)."""
import json
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import season_seen as ss  # noqa: E402


def tree(tid, lat, species, photos):
    return {"id": tid, "species": species, "location": {"latitude": lat},
            "photo": photos[0], "photos": photos[1:]}


class SeasonSeenTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.old = ss.CITIES
        ss.CITIES = self.dir
        doc = {"trees": [
            tree("cmd_001", 45.8, "Black Poplar (Populus nigra)", [
                {"url": "https://x/photos/cmd_001-poplar.jpg", "taken_month": 11, "status": "approved",
                 "source": "contributor", "sighting_id": "42bf3f13-eeda"},
                {"url": "https://x/photos/cmd_001-poplar-18d7c2a5.jpg", "taken_month": 4, "status": "approved",
                 "source": "contributor", "sighting_id": "18d7c2a5-5cca"},
            ]),
            tree("syd_001", -33.9, "London Plane (Platanus x acerifolia)", [
                {"url": "https://x/photos/syd.jpg", "taken_month": 4, "status": "approved", "source": "contributor"},
            ]),
            tree("lis_001", 38.7, "Cork Oak (Quercus suber)", [
                {"url": "https://x/photos/cork.jpg", "taken_month": 4, "status": "approved", "source": "contributor"},
            ]),
        ]}
        with open(os.path.join(self.dir, "town.json"), "w") as fh:
            json.dump(doc, fh)

    def tearDown(self):
        ss.CITIES = self.old
        shutil.rmtree(self.dir)

    def read(self):
        with open(os.path.join(self.dir, "town.json")) as fh:
            return json.load(fh)["trees"]

    def test_set_by_sighting_id_and_file_name(self):
        self.assertTrue(ss.set_seen("town", "cmd_001", "18d7c2a5", "fresh_leaf").startswith("SET"))
        self.assertTrue(ss.set_seen("town", "cmd_001", "cmd_001-poplar.jpg", "turning").startswith("SET"))
        t = self.read()[0]
        self.assertEqual(t["photo"]["season_seen"], "turning")
        self.assertEqual(t["photos"][0]["season_seen"], "fresh_leaf")

    def test_unknown_state_is_refused(self):
        self.assertTrue(ss.set_seen("town", "cmd_001", "18d7c2a5", "autumnal").startswith("REFUSED"))
        self.assertNotIn("season_seen", self.read()[0]["photos"][0])

    def test_neighbouring_seasons_agree(self):
        # Bare in early April is spring before the leaves: no disagreement.
        ss.set_seen("town", "cmd_001", "18d7c2a5", "bare")
        self.assertEqual(ss.disagreements(), [])

    def test_opposite_seasons_are_flagged(self):
        # Autumn colour under an April date: a wrong date or another tree.
        ss.set_seen("town", "cmd_001", "18d7c2a5", "turning")
        rows = ss.disagreements()
        self.assertEqual(len(rows), 1)
        self.assertIn("turning photo dated in spring", rows[0][5])

    def test_a_late_autumn_is_not_a_wrong_date(self):
        # Gold leaves on 3 December: a neighbouring month allows it.
        path = os.path.join(self.dir, "town.json")
        with open(path) as fh:
            doc = json.load(fh)
        doc["trees"][0]["photo"]["taken_month"] = 12
        with open(path, "w") as fh:
            json.dump(doc, fh)
        ss.set_seen("town", "cmd_001", "cmd_001-poplar.jpg", "turning")
        self.assertEqual(ss.disagreements(), [])

    def test_south_of_the_equator_flips(self):
        # April is autumn in Sydney, so turning there is fine.
        ss.set_seen("town", "syd_001", "syd.jpg", "turning")
        self.assertEqual(ss.disagreements(), [])

    def test_todo_skips_evergreens(self):
        trees = [t["id"] for t in self.read()]
        self.assertEqual(len(trees), 3)
        todo = {r[1] for r in ss.todo()}
        self.assertIn("cmd_001", todo)
        self.assertNotIn("lis_001", todo)

    def test_every_state_names_known_seasons(self):
        for state, fits in ss.states().items():
            self.assertTrue(fits, state)
            self.assertTrue(set(fits) <= set(ss.SEASONS), state)


if __name__ == "__main__":
    unittest.main()
