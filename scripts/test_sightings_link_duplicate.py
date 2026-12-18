#!/usr/bin/env python3
"""A duplicate belongs to the tree on the map and stops saying Pending, and its
photograph is never published by it (Hidde, 2026-12-17, 25 trees of his own on
Pending). python3 scripts/test_sightings_link_duplicate.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sightings_link as sl  # noqa: E402

live = {"tokyo/tok_009"}
leads = [{"sighting_id": "a", "status": "duplicate", "duplicate_of": "tokyo/tok_009"},
         {"sighting_id": "b", "status": "duplicate", "duplicate_of": "tokyo/tok_999"},
         {"sighting_id": "c", "status": "duplicate"},
         {"sighting_id": "d", "status": "duplicate", "duplicate_of": "tokyo/tok_009"},
         {"sighting_id": "e", "status": "lead", "duplicate_of": "tokyo/tok_009"}]
rows = [{"id": i, "tree_id": None, "status": "sent"} for i in "abce"]
rows.append({"id": "d", "tree_id": "tok_009", "status": "published"})
got = sl.duplicates_to_link(leads, rows, live)
assert got == {"a": "tok_009"}, got
print("ok: only a duplicate that names a live tree is linked, and a linked row is left alone")
