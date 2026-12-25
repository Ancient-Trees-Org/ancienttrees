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


def test_an_unmatched_trunk_goes_up_unless_its_place_speaks_against_it():
    """Hidde, 2026-12-20: "if there is no real reason for doubt i would say put it up"."""
    near = {"city_slug": "x", "tree_id": "x_001", "latitude": 1.0, "longitude": 1.0, "distance_m": 38}
    far = dict(near, distance_m=400)
    nowhere = dict(near, latitude=None, distance_m=None)
    blind(same_tree="cannot_tell")
    for e in (near, nowhere):
        assert sp.same_tree_problem(verdict(anchor=FORK), OTHERS, (), e) is None
        assert sp.same_tree_problem(verdict(same_tree="cannot_tell", verdict="strip"), OTHERS, (), e) is None
    for kw in ({"anchor": FORK}, {"same_tree": "cannot_tell"}):
        assert sp.same_tree_problem(verdict(**kw), OTHERS, (), far), "400 m away speaks against it"
    assert "never leads" in sp.same_tree_problem(verdict(same_tree="cannot_tell", verdict="approve"), OTHERS, (), near)
    assert "setting" in sp.same_tree_problem(verdict(anchor=WALL), OTHERS, (), near), "a yes still names the tree"
    blind(same_tree="cannot_tell", b_shows_one_tree="no")
    assert sp.same_tree_problem(verdict(anchor=FORK), OTHERS, (), near) is None
    blind(same_tree="no")
    for kw in ({"anchor": FORK}, {"same_tree": "cannot_tell"}):
        assert "two different" in sp.same_tree_problem(verdict(**kw), OTHERS, (), near), "a no stays a hold"


def test_an_unmatched_trunk_at_its_own_spot_is_a_new_tree():
    """Hidde, 2026-12-24: "just put it as a new tree if youre doubting"; and
    2026-12-25: "just put it live and ask your question instead of the other way around"."""
    real = sp.load
    pin = {"precision": "confirmed"}
    sp.load = lambda p, d=None: ({"trees": [{"id": "t", "location_precision": pin["precision"]}]}
                                 if os.sep + "cities" + os.sep in str(p) else real(p, d))
    e = {"sighting_id": "a", "city_slug": "x", "tree_id": "t", "latitude": 1.0, "longitude": 1.0,
         "distance_m": 193, "location_kind": "device"}
    try:
        assert sp.another_tree(e, {})
        assert sp.another_tree(dict(e, location_kind="photo"), {})
        assert sp.another_tree(dict(e, location_kind=None), {}), "an older build that does not say is no reason to wait"
        assert sp.another_tree(dict(e, location_kind="placed"), {}) is None, "a finger on the map is no place"
        assert sp.another_tree(dict(e, latitude=None), {}) is None, "nowhere to put it"
        assert sp.another_tree(dict(e, distance_m=40), {}) is None, "near our pin is no other tree"
        same_visit = {"b": {"outcome": "added", "tree_id": "t", "lat": 1.0, "lon": 1.0}}
        assert sp.another_tree(e, same_visit) is None, "the same spot already showed our trunk"
        assert sp.seen_here(e, same_visit) and not sp.seen_here(e, {})
        elsewhere = {"b": dict(same_visit["b"], lat=1.01)}
        assert not sp.seen_here(e, elsewhere), "another spot proves nothing"
        blind(same_tree="cannot_tell")
        v = verdict(same_tree="cannot_tell", verdict="strip")
        assert sp.same_tree_problem(v, OTHERS, (), e, same_visit) is None, "it goes in the gallery"
        assert sp.same_tree_problem(v, OTHERS, (), e, {}), "without that proof its place speaks against it"
        pin["precision"] = "approximate"
        assert sp.another_tree(dict(e, distance_m=89, location_kind=None), {}), "the Henry Lane gum: our pin is not sure, theirs still goes live"
    finally:
        sp.load = real


def test_our_own_pin_echoed_back_is_no_evidence():
    base = {"city_slug": "x", "tree_id": "t", "latitude": 1.0, "longitude": 1.0, "distance_m": 2040}
    assert sp.against(dict(base, location_kind="device")), "a real fix 2 km off speaks against it"
    assert sp.against(dict(base, location_kind="placed")) is None


def test_a_photograph_on_its_side_is_turned_before_anybody_compares():
    """The Brockwell Oak, held as another tree while it lay down (2026-12-22)."""
    from PIL import Image
    import photo_checks
    im = Image.new("RGB", (120, 160), "blue")
    im.paste("green", (0, 0, 30, 160))  # the ground on the left edge
    real = photo_checks.ledger
    photo_checks.ledger = lambda: {"allowed": [{"rule": "turn", "photo": "abc", "clockwise": 270}]}
    try:
        up = photo_checks.upright(im, "out/sightings/ABC.jpg")
        same = photo_checks.upright(im, "out/sightings/other.jpg")
    finally:
        photo_checks.ledger = real
    assert up.size == (160, 120) and up.getpixel((80, 115)) == (0, 128, 0), "the ground is at the bottom"
    assert same.size == (120, 160)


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
        test_an_unmatched_trunk_goes_up_unless_its_place_speaks_against_it()
        test_an_unmatched_trunk_at_its_own_spot_is_a_new_tree()
        test_our_own_pin_echoed_back_is_no_evidence()
        test_a_photograph_on_its_side_is_turned_before_anybody_compares()
        test_no_photo_on_the_page_needs_no_comparison()
    print("test_same_trunk: ok")
