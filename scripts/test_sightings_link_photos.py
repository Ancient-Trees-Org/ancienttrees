#!/usr/bin/env python3
"""The photo count on a profile is what stands on the pages, never what was sent
(supabase/profile-stats.sql, 2026-12-22: 84 sent, 77 up for one person that day).

    python3 scripts/test_sightings_link_photos.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sightings_link as s

A, B, C, D = ("%s0000000-0000-0000-0000-000000000000" % c for c in "abcd")


def shot(sid, source="contributor"):
    return {"source": source, "sighting_id": sid}


city = {"trees": [
    # A sent three, two are up; the lead is ours.
    {"id": "x_001", "photo": {"url": "u"}, "photos": [shot(A), shot(A + "-extra-1"), None]},
    # B's tree went up without B's photograph.
    {"id": "x_002", "photo": {"url": "u"}, "found_by_reader": {"sighting_id": B}},
    # A form tip that became row C.
    {"id": "x_003", "photo": shot("tip-692"), "found_by_reader": {"account_row": C}},
    # A mailed tip without a row counts nowhere and breaks nothing.
    {"id": "x_004", "photo": shot("tip-7")},
]}
want = s.photos_live([city])
assert want == {A: 2, B: 0, C: 1}, want
rows = [{"id": A, "photos_live": None}, {"id": B, "photos_live": 0}, {"id": C, "photos_live": 4}, {"id": D, "photos_live": 1}]
assert s.photos_to_mark(want, rows) == {2: [A], 1: [C], 0: [D]}
print("ok: the profile counts the photographs on the pages")
