#!/usr/bin/env python3
"""A photograph sent for one tree that went live as another gets the mail Hidde
approved on 2026-12-25, by itself, never "the tree you added".

    python3 scripts/test_own_page_mail.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tree_approved as t  # noqa: E402
from sightings_publish import mailcheck_ok  # noqa: E402

PAGE = "https://ancienttrees.app/adelaide/gum-of-henry-lane"
GUM = {"id": "ads_014", "name": "The Gum of Henry Lane", "species": "Eucalyptus (Eucalyptus sp.)",
       "location": {"latitude": -34.96428, "longitude": 138.58762}}
RED = {"id": "ads_003", "name": "The Red Gum of Overbury Drive", "species": "River Red Gum (Eucalyptus camaldulensis)",
       "location": {"latitude": -34.9638, "longitude": 138.5884}}
WANT = """Hi there,

Thanks a lot for your photo of the tree in Adelaide! You sent it with the Red Gum of Overbury Drive, but to us it looks like another tree, around the corner. So we gave it its own page:

https://ancienttrees.app/adelaide/gum-of-henry-lane

Is that right? And do you happen to know what kind of tree it is?

Ancient Trees
"""


def main():
    # the lead of that day is recognised, an ordinary added tree is not
    assert t.sent_as("9135a485-9170-4fef-9cae-c1e3a92eef6d", GUM)["id"] == "ads_003"
    assert t.sent_as("9135a485-9170-4fef-9cae-c1e3a92eef6d", RED) is None, "live on the tree it was sent for"
    assert t.sent_as("no-such-sighting", GUM) is None
    subject, body = t.own_page_mail(None, GUM, "Adelaide", PAGE, RED)
    assert body == WANT, body
    assert subject.startswith(t.CONGRATULATIONS), "counts for the one-a-day rule"
    ok, why = mailcheck_ok(body)
    assert ok, why
    # a species we know is not asked for; a tree across town is not round the corner
    far = dict(RED, location={"latitude": -34.90, "longitude": 138.60})
    _, body = t.own_page_mail("Kim", dict(GUM, species=RED["species"]), "Adelaide", PAGE, far)
    assert body.startswith("Hi Kim,") and "around the corner" not in body and not re.search("what kind", body)
    print("test_own_page_mail: ok")


if __name__ == "__main__":
    main()
