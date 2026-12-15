#!/usr/bin/env python3
"""A reader's tree marked `lead` can never lose its lead unseen.

    python3 scripts/test_lost_lead.py

The bug (2026-12-14, copenhagen/cop_064): reader-judge.yml pushed
sightings-processed.json without data/leads/_sightings.json, the judge then
failed, and the tree stood as handled for a day with nothing to judge.
"""
import datetime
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

    def test_the_database_is_counted_against_the_verdicts(self):
        """cop_064 as it stood on 12-14: sent, marked `lead`, no lead, no verdict."""
        import inbox
        import ours
        now = datetime.datetime(2026, 12, 14, 17, 50, tzinfo=datetime.timezone.utc)
        sent = "2026-12-14T14:02:00+00:00"
        row = {"id": 999999901, "created_at": sent, "kind": "tree",
               "tree": "00000000-0000-4000-8000-00000000dead", "city": "Copenhagen", "user_id": None}
        asked = []
        old = inbox.get, ours.is_ours
        inbox.get = lambda path, key: asked.append(path) or [row]
        ours.is_ours = lambda uid: False
        try:
            rows = reader_backlog.unjudged(now, "key")
        finally:
            inbox.get, ours.is_ours = old
        self.assertEqual([r[0] for r in rows], ["999999901"])
        self.assertIn("created_at=lt.2026-12-14T17:05:00", asked[0])

    def test_the_judge_is_woken_about_once_an_hour_for_a_day(self):
        sent = datetime.datetime(2026, 12, 14, 14, 0, tzinfo=datetime.timezone.utc)
        rows = [("1", sent.isoformat(), "x")]
        woken = [m for m in range(50, 3 * 24 * 60, 10)
                 if reader_backlog.wake(rows, sent + datetime.timedelta(minutes=m))]
        self.assertEqual(woken[0], 50)
        self.assertTrue(24 <= len(woken) <= 30, len(woken))
        self.assertLess(woken[-1], 26 * 60)
        self.assertFalse(reader_backlog.wake([], sent))

    def test_the_reader_judge_asks_it(self):
        with open(os.path.join(os.path.dirname(HERE), ".github", "workflows", "reader-judge.yml"),
                  encoding="utf-8") as fh:
            src = fh.read()
        for needle in ("reader_backlog.py --wake", "reader_backlog.py --count", "reader_backlog.py --unjudged"):
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
