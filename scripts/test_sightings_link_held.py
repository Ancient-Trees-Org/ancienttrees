#!/usr/bin/env python3
"""A held lead leaves the Feed: its sighting row goes from mine/sent to
checking (Hidde, 2026-12-11, the Valencia palm held as not_special that the
app's Feed kept showing as just shared). python3 scripts/test_sightings_link_held.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sightings_link as sl  # noqa: E402

leads = [{"sighting_id": "a", "status": "held"},
         {"sighting_id": "b", "status": "held"},
         {"sighting_id": "c", "status": "lead"},
         {"sighting_id": "d", "status": "published"},
         {"sighting_id": "e", "status": "held"},
         # Turned down: its owner's page stops saying "Pending" (2026-12-17).
         {"sighting_id": "f", "status": "rejected"},
         # A duplicate's tree is on the map, so "Only in your trees" would be untrue.
         {"sighting_id": "g", "status": "duplicate"}]
rows = [{"id": "a", "status": "mine"}, {"id": "b", "status": "checking"},
        {"id": "c", "status": "sent"}, {"id": "d", "status": "sent"},
        {"id": "e", "status": "sent"}, {"id": "f", "status": "sent"},
        {"id": "g", "status": "sent"}]
got = sl.held_to_mark(leads, rows)
assert got == ["a", "e", "f"], got
print("ok: a held lead's share leaves the feed; waiting, live and already-checking rows are left alone")
