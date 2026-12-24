#!/usr/bin/env python3
"""A yes by mail counts as an ambassador ask on the digest page (2026-12-24).

    python3 scripts/test_ambassador_yes_by_mail.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daily_digest as d  # noqa: E402


def test_a_yes_by_mail_is_counted_once():
    doc = {"invited": [{"user_id": u, "place_slug": "x"} for u in ("p_a", "p_b", "p_d")],
           "ambassadors": [
               {"user_id": "p_a", "place_slug": "x", "since": "2026-12-24"},
               {"user_id": "p_b", "place_slug": "x", "since": "2026-12-24"},   # pressed the button too
               {"user_id": "p_c", "place_slug": "x", "since": "2026-12-24"},   # never invited
           ]}
    subs = [{"kind": "ambassador", "user_id": "p_b", "created_at": "2026-12-24T08:00:00"}]
    assert d.ambassador_yes_by_mail(subs, doc) == [("2026-12-24", 1)]


if __name__ == "__main__":
    test_a_yes_by_mail_is_counted_once()
    print("test_ambassador_yes_by_mail: ok")
