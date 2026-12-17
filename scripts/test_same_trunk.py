#!/usr/bin/env python3
"""A reader's photograph goes on a tree's page only as the same trunk, named by
the tree itself and seen so by a blind second look (2026-12-17, nyc_146).

A stand of park-edge trees seen from the meadow and a lone crooked trunk below
the wall went up as one Osage orange on "the same low stone wall with the brick
towers behind": the setting, judged by the agent that knew which tree it was
meant to be.

    python3 scripts/test_same_trunk.py
"""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sightings_publish as sp  # noqa: E402

SID = "b974d77a-0000"
OTHERS = [("lead.jpg", None, "https://ancienttrees.app/photos/lead.jpg")]
WALL = {"feature": "the low stone wall with brick towers behind", "in_new": "behind", "in_old": "behind"}
FORK = {"feature": "the trunk forks at head height, left stem leaning", "in_new": "centre", "in_old": "middle tree"}


def verdict(**kw):
    r = {"sighting_id": SID, "verdict": "add", "compared_with": ["lead.jpg"],
         "same_tree_seen": "trunk and setting", "same_tree": "yes"}
    r.update(kw)
    return r


def blind(**kw):
    os.makedirs(sp.blind_dir(), exist_ok=True)
    doc = {"code": sp.blind_code(SID), "same_tree": "yes", "b_shows_one_tree": "yes",
           "anchor": {"feature": "the fork in the trunk", "in_a": "centre", "in_b": "B1 middle"}}
    doc.update(kw)
    with open(os.path.join(sp.blind_dir(), sp.blind_code(SID) + ".json"), "w") as fh:
        json.dump(doc, fh)


def test_the_setting_is_not_the_tree():
    p = sp.same_tree_problem(verdict(), OTHERS)
    assert p and "anchor" in p, p
    p = sp.same_tree_problem(verdict(anchor=WALL), OTHERS)
    assert p and "setting" in p, "a wall is shared by every tree along it: " + str(p)


def test_a_yes_waits_for_the_blind_look():
    p = sp.same_tree_problem(verdict(anchor=FORK), OTHERS)
    assert p and "blind" in p and sp.blind_code(SID) in p, p
    assert SID not in sp.blind_code(SID) and len(sp.blind_code(SID)) == 10


def test_the_blind_look_decides_too():
    for kw, word in (({"same_tree": "no"}, "two different"),
                     ({"same_tree": "cannot_tell"}, "photo_elsewhere"),
                     ({"b_shows_one_tree": "no"}, "no one tree"),
                     ({"anchor": {"feature": "same buildings behind", "in_a": "x", "in_b": "y"}}, "setting")):
        blind(**kw)
        p = sp.same_tree_problem(verdict(anchor=FORK), OTHERS)
        assert p and word in p, (kw, p)
    blind()
    assert sp.same_tree_problem(verdict(anchor=FORK), OTHERS) is None


def test_a_lead_that_shows_no_one_tree_compares_nothing():
    blind()
    p = sp.same_tree_problem(verdict(anchor=FORK, old_shows_one_tree="no"), OTHERS)
    assert p and "lead_photo" in p, p


def test_cannot_tell_is_only_for_a_hidden_trunk():
    p = sp.same_tree_problem(verdict(same_tree="cannot_tell"), OTHERS)
    assert p and "hold" in p, "another view you cannot match is a hold: " + str(p)
    for why in sp.CANNOT_TELL_WHY:
        assert sp.same_tree_problem(verdict(same_tree="cannot_tell", cannot_tell_why=why), OTHERS) is None
    p = sp.same_tree_problem(verdict(same_tree="cannot_tell", cannot_tell_why="night", verdict="approve"), OTHERS)
    assert p and "strip" in p, p


def test_no_photo_on_the_page_needs_no_comparison():
    assert sp.same_tree_problem({"verdict": "approve"}, []) is None


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as root:
        sp.ROOT = root
        test_the_setting_is_not_the_tree()
        test_a_yes_waits_for_the_blind_look()
        test_the_blind_look_decides_too()
        test_a_lead_that_shows_no_one_tree_compares_nothing()
        test_cannot_tell_is_only_for_a_hidden_trunk()
        test_no_photo_on_the_page_needs_no_comparison()
    print("test_same_trunk: ok")
