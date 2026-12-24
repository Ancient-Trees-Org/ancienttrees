#!/usr/bin/env python3
"""People posing in front of a tree never lead over a photograph of the tree
(Hidde, 2026-12-10). Tests preflight's check, sightings_publish's photo block
and feed_publish's skip.

    python3 scripts/test_posed_lead.py
"""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import preflight  # noqa: E402
import feed_publish  # noqa: E402

READER = {"source": "contributor", "license": "Provided by a reader through the Ancient Trees app",
          "status": "approved", "contributor_user_id": "p_x"}


def city(lead, gallery):
    return {"city": "Testville", "trees": [{"id": "tst_001", "name": "Test Oak",
                                            "location": {"latitude": 1, "longitude": 2},
                                            "photo": lead, "photos": gallery}]}


def run(doc):
    d = tempfile.mkdtemp()
    with open(os.path.join(d, "testville.json"), "w") as fh:
        json.dump(doc, fh)
    return preflight.check_posed_people_never_lead_over_the_tree(d)


def main():
    posed = dict(READER, url="u/a.jpg", sighting_id="a", people_subject=True)
    tree = dict(READER, url="u/b.jpg", sighting_id="b")
    stock = {"url": "u/c.jpg", "license": "CC BY-SA 4.0", "status": "approved"}

    assert run(city(posed, [])) == [], "a posed lead alone is a stand-in, fine"
    assert len(run(city(posed, [tree]))) == 1, "a tree photo in the gallery must take the lead"
    assert run(city(tree, [posed])) == [], "posed in the gallery is fine"
    assert run(city(posed, [stock])) == [], "a reader lead is never swapped for stock"
    assert run(city(posed, [dict(tree, status="held")])) == [], "a held photo does not count"

    sign = dict(READER, url="u/d.jpg", sighting_id="d", sign_subject=True)
    assert len(run(city(sign, [tree]))) == 1, "a sign never leads over a tree photo (2026-12-18)"
    assert run(city(sign, [posed])) == [], "nothing on file shows the tree itself"

    # The lead shows the tree without people (Hidde, 2026-12-24).
    shown = dict(READER, url="u/e.jpg", sighting_id="e", people_shown=True)
    assert run(city(posed, [shown])) == [], "a photo with somebody in it is no better lead"
    assert feed_publish.shows_the_tree(shown), "somebody for scale stays in the Feed"
    import sightings_publish as sp
    assert sp.without_people(tree) and not sp.without_people(shown) and not sp.without_people({})
    assert sp.PEOPLE_WORD.search("a visitor at its foot for scale")
    assert not sp.PEOPLE_WORD.search("the whole tree, trunk and crown, in daylight")

    rows = feed_publish.collect(places=[("testville", city(tree, [posed]))], mine=set(), ok={})
    assert "a" not in rows and "b" in rows, rows.keys()
    rows = feed_publish.collect(places=[("testville", dict(city(posed, []), trees=[dict(
        city(posed, [])["trees"][0], found_by_reader={"sighting_id": "a"})]))], mine=set(), ok={})
    assert "a" not in rows, "a posed lead of a reader's tree is no feed post either"
    print("test_posed_lead: ok")


if __name__ == "__main__":
    main()
