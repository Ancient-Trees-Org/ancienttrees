#!/usr/bin/env python3
"""A reader's tree held not_public says what shows the ground is closed.

    python3 scripts/test_not_public_evidence.py

Hidde, 2026-12-07, on the Cahuzac-sur-Vère tree held because "we cannot tell
it is seen from public ground": unsure is no hold, it goes live and readers
tell us. preflight's check_not_public_names_what_shows_it() refuses a
not_public hold from that day without `not_public_evidence`.
"""
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import preflight  # noqa: E402


def run(leads):
    root = tempfile.mkdtemp()
    cwd = os.getcwd()
    try:
        os.makedirs(os.path.join(root, "data", "leads"))
        with open(os.path.join(root, "data", "leads", "_sightings.json"), "w") as fh:
            json.dump({"leads": leads}, fh)
        os.chdir(root)
        return preflight.check_not_public_names_what_shows_it()
    finally:
        os.chdir(cwd)
        shutil.rmtree(root)


def lead(**kw):
    d = {"sighting_id": "e59c1ae6-0000", "name": "A tree", "status": "held",
         "hold": "not_public", "judged": "2026-12-08"}
    d.update(kw)
    return d


class NotPublic(unittest.TestCase):
    def test_unsure_is_refused(self):
        self.assertEqual(len(run([lead()])), 1)

    def test_evidence_passes(self):
        self.assertEqual(run([lead(not_public_evidence="the reader says a guard stands at the gate")]), [])

    def test_older_holds_are_left_alone(self):
        self.assertEqual(run([lead(judged="2026-12-06")]), [])

    def test_other_holds_are_not_its_business(self):
        self.assertEqual(run([lead(hold="not_special")]), [])


if __name__ == "__main__":
    unittest.main()
