#!/usr/bin/env python3
"""A reader's tree marked `lead` can never lose its lead unseen.

    python3 scripts/test_lost_lead.py

The bug (2026-12-14, copenhagen/cop_064): reader-judge.yml pushed
sightings-processed.json without data/leads/_sightings.json, the judge then
failed, and the tree stood as handled for a day with nothing to judge.
"""
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ.setdefault("SUPABASE_SERVICE_KEY", "test-service-key")
import reader_backlog  # noqa: E402
import sightings_inbox as si  # noqa: E402


class LostLead(unittest.TestCase):
    def test_the_intake_files_a_lost_lead_again(self):
        self.assertTrue(si.lost_lead("a", "lead", {"b"}))
        self.assertFalse(si.lost_lead("a", "lead", {"A"}))
        for verdict in ("published", "held", "rejected", "duplicate"):
            self.assertFalse(si.lost_lead("a", verdict, set()))

    def test_the_alarm_names_it_at_once(self):
        done = {"a": {"outcome": "lead"}, "b": {"outcome": "lead"}, "c": {"outcome": "published"}}
        self.assertEqual(reader_backlog.lost_leads(done, [{"sighting_id": "B"}]), ["a"])

    def test_every_workflow_saves_the_two_files_together(self):
        folder = os.path.join(os.path.dirname(HERE), ".github", "workflows")
        for name in os.listdir(folder):
            with open(os.path.join(folder, name), encoding="utf-8") as fh:
                for line in fh:
                    if re.search(r"git (add|diff)\b", line) and "data/sightings-processed.json" in line:
                        self.assertRegex(line, r"data/leads\b", name)


if __name__ == "__main__":
    unittest.main()
