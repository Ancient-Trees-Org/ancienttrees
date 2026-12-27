#!/usr/bin/env python3
"""The digest counts new ambassadors once, the same on top and in the table (2026-12-27).

    python3 scripts/test_new_ambassador_days.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daily_digest as d  # noqa: E402

DOC = {"ambassadors": [
    {"user_id": "p_a", "place_slug": "boston", "since": "2026-12-26"},
    # said yes in another mail: no button, no invitation (Chicago, 2026-12-26)
    {"user_id": "p_b", "place_slug": "chicago", "since": "2026-12-26"},
    # one person, two places, and a mail grant linked to the account
    {"user_id": "p_c", "place_slug": "newtown", "since": "2026-12-09"},
    {"user_id": "p_c", "place_slug": "ellesmere", "since": "2026-12-19"},
    {"address_hmac": ["h"], "linked_user_id": "p_c", "place_slug": "chirk", "since": "2026-12-09"},
]}


def test_every_new_person_counts_once_on_the_first_day():
    assert d.new_ambassador_days(DOC) == [("2026-12-09", "p_c"), ("2026-12-26", "p_a"), ("2026-12-26", "p_b")]


def test_the_tile_and_the_row_share_the_count():
    src = open(os.path.join(d.ROOT, "scripts", "show_digest.py"), encoding="utf-8").read()
    assert "daily_digest.new_ambassador_days(" in src
    assert "New ambassadors" in dict(d.DAY_GROUPS)["Giving"]


if __name__ == "__main__":
    test_every_new_person_counts_once_on_the_first_day()
    test_the_tile_and_the_row_share_the_count()
    print("test_new_ambassador_days: ok")
