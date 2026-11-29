#!/usr/bin/env python3
"""The black poplar a reader sent from a raised path outside Lancaster, put live
on 2026-11-29 on Hidde's word ("de zwarte poppulier ziet er wel bijzonder uit
kunnen we daar niet een nieuwe boom van maken"), overruling our doubt_location
hold. The hold rested on its name, "Black Poplar near Ulverston", which an
older app build wrote itself from the nearest place we map; the reader's
hand-placed pin is the evidence, so the tree stands in Lancaster. The
photograph was viewed in the session that ran this. Run once; it refuses an id
that already exists.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
os.chdir(ROOT)
sys.path.insert(0, HERE)
from sightings_publish import write_image, slugify  # noqa: E402

TODAY = "2026-11-29"
SID = "36e8a880-dc48-4f47-8fdf-e60c4bbe6a1a"
USER = "p_050be16cf5546124be58a745"
CITY = "lancaster"
SEEN = ("a big black poplar on a raised bank beside a dirt path through bare winter woodland, its trunk "
        "leaning and deeply furrowed with a round hollow some way up, a person in a cycling helmet and a "
        "bicycle at its foot for scale, overcast daylight, colour.")
WHY = ("Hidde, 2026-11-29: \"de zwarte poppulier ziet er wel bijzonder uit kunnen we daar niet een nieuwe "
       "boom van maken\"")

STORY = (
    "A reader on a path along a raised bank outside Lancaster stopped at this black poplar and sent it to us, "
    "with a companion and a bicycle at its foot for scale. The trunk dwarfs them both. It rises thick and "
    "leaning from the bank, its bark cut into deep dark furrows, and some way up a round hollow opens in it "
    "where an old limb once came away. Higher still, the crown breaks into long, bare, crooked branches that "
    "arch over the path.\n\n"
    "Whether this is the native black poplar or one of the hybrid poplars planted widely across England, its "
    "leaves and buds in spring could tell. Either way, a trunk this size beside a footpath is a tree people "
    "notice, and the reader did.\n\n"
    "We know neither its age nor its girth. The reader placed the pin by hand near New Quay Road by the Lune, "
    "so it marks the area rather than the trunk. If you walk or ride that way and find it, tell us where it "
    "stands, and how many arms it takes to reach round."
)

TREE = {
    "id": "lan_001",
    "name": "The Hollow Black Poplar by the Lune",
    "species": "Black Poplar (Populus nigra)",
    "location": {
        "address": "Near New Quay Road, by the River Lune, Lancaster (the pin marks the area; the exact spot is not known yet)",
        "latitude": 54.0464150418745, "longitude": -2.83510310289216,
        "neighbourhood": "Aldcliffe",
    },
    "story": STORY,
    "how_to_recognise": ("A big leaning black poplar right beside a dirt path on a raised bank, its dark bark "
                         "deeply furrowed and a round hollow in the trunk a few metres up."),
    "verified_sources": [],
    "access": ("Beside a public path on a raised bank near New Quay Road. Our pin is where the reader placed "
               "it by hand and marks the area, not the tree itself."),
    "curation_status": "flagged",
    "location_precision": "approximate",
}

PLACE = {
    "city": "Lancaster",
    "country": "United Kingdom",
    "status": "needs_curation",
    "intro": ("Lancaster is the county town of Lancashire, on the River Lune where it widens towards Morecambe "
              "Bay. A reader sent us a big black poplar from a path on a raised bank on the edge of town, near "
              "New Quay Road by the river: a thick leaning trunk of deeply furrowed bark with a round hollow a "
              "few metres up, and a crown of long crooked branches arching over the path. Nobody has measured "
              "it yet."),
    "meta_description": ("A big hollow black poplar beside a path by the River Lune in Lancaster, sent by a "
                         "reader: what it looks like and how to find it."),
    "hero_tree_id": "lan_001",
    "oldest_tree_id": "lan_001",
    "question_meta": ("A big hollow black poplar beside a path by the River Lune in Lancaster, sent by a "
                      "reader: what it looks like and how to find it."),
    "question_answer": ("The Hollow Black Poplar by the Lune stands beside a path on a raised bank near New "
                        "Quay Road, on the edge of Lancaster. Nobody has measured or dated it yet."),
    "question_context": ("A reader photographed this black poplar in November 2026 from a dirt path on a raised "
                         "bank near New Quay Road, where Lancaster meets the River Lune. The photograph shows a "
                         "thick leaning trunk with deeply furrowed bark and a round hollow a few metres up, where "
                         "an old limb once came away, with a person and a bicycle at its foot for scale; the trunk "
                         "is far wider than either. The crown above breaks into long, bare, crooked branches that "
                         "arch over the path, and younger trees line the bank on both sides. The path itself is "
                         "narrow and earthen, the kind walkers and cyclists share. Whether the tree is the native "
                         "black poplar or one of the hybrid poplars planted widely across England is not settled "
                         "yet: its leaves and buds in spring could tell. Nobody has measured its girth or dated "
                         "it. The reader placed the pin on the map by hand, so it marks the area rather than the "
                         "trunk itself. Anyone who walks or rides that way and finds it can tell us where it "
                         "stands and how big it is round, and the page will say so."),
    "faq": [
        {"q": "Can I visit The Hollow Black Poplar by the Lune?",
         "a": "Yes. It stands beside a public path on a raised bank near New Quay Road in Lancaster."},
        {"q": "How old is the black poplar by the Lune?",
         "a": "Nobody has measured or dated it yet. If you find it, tell us how big it is round."},
    ],
}


def photo_block(fname, w, h):
    return {
        "url": "https://ancienttrees.app/photos/" + fname,
        "license": "Provided by a reader through the Ancient Trees app, all rights reserved",
        "attribution": None,
        "status": "approved",
        "width": w,
        "height": h,
        "source": "contributor",
        "contributor_user_id": USER,
        "sighting_id": SID,
        "taken_month": 11,
        "taken_month_basis": "the photograph's own date",
        "note": ("Photographed by a reader and sent through the app (2026-11-27); viewed and approved on %s: %s "
                 "Not an open licence: ask before reuse elsewhere. No name is printed beside it (2026-09-04)."
                 % (TODAY, SEEN)),
    }


def main():
    path = os.path.join("data", "cities", CITY + ".json")
    if os.path.exists(path):
        print("already there:", path)
        return 1
    tree = dict(TREE)
    fname = "%s-%s.jpg" % (tree["id"], slugify(tree["name"].replace("The ", "", 1)))
    w, h = write_image(os.path.join("out", "photos", SID + ".jpg"), os.path.join("site", "public", "photos", fname))
    tree.update({
        "pin_source": {"kind": "reader's hand-placed pin", "sighting_id": SID, "date": TODAY,
                       "note": "Placed on the map by hand by the reader; it marks the area, not the trunk (%s)." % WHY},
        "found_by_reader": {"sighting_id": SID, "date": TODAY},
        "photo": photo_block(fname, w, h),
        "verify_notes": ("%s session, Hidde's word on the inspect page: %s, overruling our doubt_location hold, "
                         "which rested on the name 'Black Poplar near Ulverston' that an older app build wrote "
                         "itself from the nearest place we map (20 km off); the reader's hand-placed pin is the "
                         "evidence. Sent by a reader through the app (sighting %s). Photograph viewed: %s Pin "
                         "approximate, the area only; species as the reader gave it. Nothing else invented."
                         % (TODAY, WHY, SID, SEEN)),
    })
    doc = dict(PLACE)
    doc["trees"] = [tree]
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    leads_path = os.path.join("data", "leads", "_sightings.json")
    leads = json.load(open(leads_path, encoding="utf-8"))
    for l in leads["leads"]:
        if str(l.get("sighting_id", "")).lower() == SID:
            l["status"] = "published"
            l["published_as"] = "%s/%s" % (CITY, tree["id"])
            l["judged"] = TODAY
            l.pop("hold", None)
    with open(leads_path, "w", encoding="utf-8") as fh:
        json.dump(leads, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("live:", CITY, tree["id"], tree["name"], len(STORY.split()), "words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
