#!/usr/bin/env python3
"""A sighting folded into a live tree is linked to it.

Hidde, 2026-12-07, the Queen White Oak in Glenmoore: a reader sent the same
tree twice, the judge published one row as glenmoore/gle_001 and folded the
other into it (`published_as` in data/leads/_sightings.json), but only rows
whose photograph is on a page were linked, so the second stayed "sent" and
its page told the reader it was still waiting.

    python3 scripts/test_sightings_link_folded.py
"""
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sightings_link as sl

A = "16e302dd-b61e-4baa-aee0-7eba6db1197d"
B = "98d3e6ae-ddd2-431f-85a2-a568a79e923c"
GONE = "00000000-0000-4000-8000-000000000000"


def main():
    with tempfile.TemporaryDirectory() as root:
        os.makedirs(os.path.join(root, "data", "cities"))
        os.makedirs(os.path.join(root, "data", "leads"))
        city = {"trees": [{"id": "gle_001", "found_by_reader": {"sighting_id": B},
                           "photo": {"source": "contributor", "sighting_id": B}}]}
        json.dump(city, open(os.path.join(root, "data", "cities", "glenmoore.json"), "w"))
        leads = [{"sighting_id": B, "status": "published", "published_as": "glenmoore/gle_001"},
                 {"sighting_id": A, "status": "published", "published_as": "glenmoore/gle_001"},
                 {"sighting_id": GONE, "status": "published", "published_as": "glenmoore/gle_099"}]
        json.dump(leads, open(os.path.join(root, "data", "leads", "_sightings.json"), "w"))
        sl.ROOT = root
        want = sl.wanted()
    assert want.get(B) == "gle_001", want
    assert want.get(A) == "gle_001", "the folded duplicate is not linked: %r" % want
    assert GONE not in want, "a lead pointing at a tree that is not live was linked"
    print("ok: a folded sighting is linked to the live tree it was folded into")
    return 0


if __name__ == "__main__":
    sys.exit(main())
