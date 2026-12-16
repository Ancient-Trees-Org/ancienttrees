#!/usr/bin/env python3
"""A reader's photograph that replaces our lead: the same tree, under its own
file name, with the old copies gone (2026-12-16, the Ashcombe Sweet Chestnut).

Our lead, correct, was held on the reader's word. With no photograph "left" to
compare, a different tree went through; it took the old lead's file name, whose
copies still showed the old photograph, and every deploy stopped.

    python3 scripts/test_replaced_lead.py
"""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sightings_publish as sp  # noqa: E402
import vendor_photos as vp  # noqa: E402

OURS = "https://upload.wikimedia.org/wikipedia/commons/5/54/Ours_%283%29.jpg"
NAME = "Ours_%283%29.jpg"
BASE = "x_001-the-old-chestnut"
ENTRY = {"sighting_id": "ae2ea67f-0000", "tree_id": "x_001", "city_slug": "x"}


def city(root, tree):
    os.makedirs(os.path.join(root, "data", "cities"), exist_ok=True)
    with open(os.path.join(root, "data", "cities", "x.json"), "w") as fh:
        json.dump({"trees": [dict({"id": "x_001", "name": "The Old Chestnut"}, **tree)]}, fh)


def test_a_photo_we_took_off_is_still_compared(root):
    for tree in ({"photo": {"url": OURS, "status": "held"}}, {"photo_replaced": {"url": OURS}}):
        city(root, tree)
        others, off = sp.page_photos(ENTRY), sp.taken_off(ENTRY)
        assert [n for n, _p, _u in others] == [NAME] and off == {NAME}, (others, off)
        r = {"verdict": "approve"}
        assert "compare it" in sp.same_tree_problem(r, others, off)
        r.update(compared_with=[NAME], same_tree_seen="park lawn against road verge", same_tree="no")
        assert "reader's word" in sp.same_tree_problem(r, others, off)
        r["ours_was_wrong"] = {"why": "the reader says so", "sources": []}
        assert sp.same_tree_problem(r, others, off), "a reason without a source is not evidence"
        r["ours_was_wrong"] = {"why": "the council's page shows theirs", "sources": ["https://example.org/tree"]}
        assert sp.same_tree_problem(r, others, off) is None
    city(root, {"photo": {"url": OURS, "status": "approved"}})
    assert sp.taken_off(ENTRY) == set()
    assert "other_tree" in sp.same_tree_problem(r, sp.page_photos(ENTRY), set()), "a shown photograph: no stays no"


def test_a_replaced_photo_is_not_in_use(root):
    d = os.path.join(root, "data", "cities")
    city(root, {"photo": {"url": "https://ancienttrees.app/photos/new.jpg"}, "photo_replaced": {"url": OURS}})
    assert not sp.url_still_used(OURS, d)
    city(root, {"photos": [{"url": OURS}]})
    assert sp.url_still_used(OURS, d), "the strip shows it"


def test_another_trees_fix_never_moves_this_pin(root):
    sid = "ae2ea67f-411f-4c9e-8ec4-39e83b7587d6"
    for became, moves in (("x/x_002", False), (None, True)):
        city(root, {"location": {"latitude": 51.3601, "longitude": -0.162614}, "location_precision": "approximate"})
        rec = {"outcome": "published", "tree_id": "x_001", "lat": 51.360233, "lon": -0.161772}
        if became:
            rec["published_as"] = became
        lines = sp.catch_up_pins({sid: rec}, "2026-12-16")
        assert bool(lines) == moves, (became, lines)


def test_the_old_copies_go(root):
    vp.OUT = os.path.join(root, "photos")
    os.makedirs(vp.OUT)
    own = BASE + "-ae2ea67f"
    city(root, {"photo": {"url": "https://ancienttrees.app/photos/%s.jpg" % own}})
    for n in (own + ".jpg", own + "-500.jpg", BASE + "-500.jpg", BASE + "-1200.jpg"):
        open(os.path.join(vp.OUT, n), "w").close()
    vp.write_manifest()
    assert sorted(os.listdir(vp.OUT)) == [own + "-500.jpg", own + ".jpg"], os.listdir(vp.OUT)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as root:
        sp.ROOT = vp.ROOT = root
        sp.MANIFEST = os.path.join(root, "data", "photo-manifest.json")
        sp.PHOTOS = os.path.join(root, "photos")
        test_a_photo_we_took_off_is_still_compared(root)
        test_a_replaced_photo_is_not_in_use(root)
        test_another_trees_fix_never_moves_this_pin(root)
        test_the_old_copies_go(root)
    print("test_replaced_lead: ok")
