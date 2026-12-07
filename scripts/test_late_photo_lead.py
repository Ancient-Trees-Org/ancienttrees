#!/usr/bin/env python3
"""A lead whose photographs arrive after it was filed gets them, and is judged again.

    python3 scripts/test_late_photo_lead.py

The bug (2026-12-07, Hidde on the Bentley Priory yews: "there is a photo ??
wtf"): the app sent the row on 12-04 without its photograph, a judge held the
lead not_special "sent without a photograph", the four photographs reached the
row on 12-05, and sightings_inbox.py skipped the row because the lead already
existed. Red before fill_late_photo(): the lead kept photo None and its hold.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("SUPABASE_SERVICE_KEY", "test-service-key")
import sightings_inbox as si  # noqa: E402

SID = "fdf8fb9e-0000-4000-8000-000000000000"
UID = "4f3bb64c-0000-4000-8000-000000000000"


def row(photo=True):
    return {"id": SID, "user_id": UID,
            "photo": ("%s/%s.jpg" % (UID, SID.upper())) if photo else None,
            "extra_photos": ["%s/%s-extra-1.jpg" % (UID, SID.upper())] if photo else None,
            "taken_at": "2026-12-03T12:40:49+00:00"}


def held_lead():
    return {"sighting_id": SID, "name": "Two yews", "photo": None, "status": "held",
            "hold": "not_special", "judged": "2026-12-04",
            "why": "No photograph. Held not_special."}


class LatePhoto(unittest.TestCase):
    def test_held_lead_gets_the_photo_and_reopens(self):
        lead = held_lead()
        changed = si.fill_late_photo(lead, row(), "2026-12-05",
                                     extra_files=lambda r: ["out/sightings/x-extra-1.jpg"])
        self.assertTrue(changed)
        self.assertTrue(lead["photo"])
        self.assertNotIn(UID, lead["photo"])  # coded, never the account id
        self.assertEqual(lead["extra_files"], ["out/sightings/x-extra-1.jpg"])
        self.assertEqual(lead["status"], "lead")
        self.assertNotIn("hold", lead)
        self.assertEqual(lead["reopened"]["was"], "held")
        self.assertEqual(lead["reopened"]["hold"], "not_special")
        self.assertEqual(lead["seen"], "2026-12-05")  # the judge's grace starts again
        self.assertNotIn("judged", lead)

    def test_row_still_without_photo_changes_nothing(self):
        lead = held_lead()
        self.assertFalse(si.fill_late_photo(lead, row(photo=False), "2026-12-05"))
        self.assertEqual(lead["status"], "held")

    def test_lead_that_had_a_photo_is_left_alone(self):
        lead = held_lead()
        lead["photo"] = "p_x/already.jpg"
        self.assertFalse(si.fill_late_photo(lead, row(), "2026-12-05"))
        self.assertEqual(lead["hold"], "not_special")

    def test_published_lead_is_left_alone(self):
        lead = held_lead()
        lead["published_as"] = "london/lon_099"
        self.assertFalse(si.fill_late_photo(lead, row(), "2026-12-05"))


class PollWakes(unittest.TestCase):
    def test_a_late_photograph_wakes_the_judge(self):
        import json
        import shutil
        import tempfile
        import reader_poll
        root = tempfile.mkdtemp()
        try:
            os.makedirs(os.path.join(root, "data", "leads"))
            with open(os.path.join(root, "data", "leads", "_sightings.json"), "w") as fh:
                json.dump({"leads": [held_lead(), {"sighting_id": "other", "photo": "p_x/y.jpg"}]}, fh)
            self.assertEqual(reader_poll.late_photos([{"id": SID}, {"id": "other"}], root), 1)
            self.assertEqual(reader_poll.late_photos([{"id": "other"}], root), 0)
        finally:
            shutil.rmtree(root)


if __name__ == "__main__":
    unittest.main()
