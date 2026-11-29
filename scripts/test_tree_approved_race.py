#!/usr/bin/env python3
"""A congratulation another run already sent is never sent again.

2026-11-28: the Bentivoglio reader got "Your tree is on Ancient Trees" twice,
nine minutes apart, from two workflows that each ran tree_approved.py from a
checkout older than the other's commit. congratulated_elsewhere() reads the
fresh send log just before sending.

    python3 scripts/test_tree_approved_race.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tree_approved import congratulated_elsewhere  # noqa: E402

TODAY = "2026-11-28"
LOG = [
    {"date": TODAY, "to": "reader@example.org", "subject": "Your tree is on Ancient Trees",
     "batch": "sighting-published", "sighting_id": "B19C636E-aaaa"},
    {"date": TODAY, "to": "other@example.org", "subject": "Your photo is on the page of X",
     "batch": "sighting-published", "sighting_id": "photo-1"},
    {"date": "2026-11-20", "to": "old@example.org", "subject": "Your trees are on Ancient Trees",
     "batch": "sighting-published", "sighting_id": "old-1"},
]


def main():
    # the case of 2026-11-28: same tree, already mailed by the other run
    assert congratulated_elsewhere(LOG, "reader@example.org", ["b19c636e-aaaa"], TODAY) == "sid"
    # same person, another tree, same day: waits for tomorrow, not done
    assert congratulated_elsewhere(LOG, "Reader@example.org", ["new-tree"], TODAY) == "today"
    # a photo mail is not a congratulation
    assert congratulated_elsewhere(LOG, "other@example.org", ["photo-2"], TODAY) is None
    # congratulated on another day for another tree: send
    assert congratulated_elsewhere(LOG, "old@example.org", ["new-2"], TODAY) is None
    # the bundle subject counts too, by sighting id
    assert congratulated_elsewhere(LOG, "x@example.org", ["old-1"], TODAY) == "sid"
    print("test_tree_approved_race: ok")


if __name__ == "__main__":
    main()
