#!/usr/bin/env python3
"""Three readers' trees Hidde put live on 2026-11-28 while reading the inspect
page, overruling our doubt_location holds: the Ciutadella black locust ("i
would say worth putting live looks old no?"), the Toronto pine ("this one can
go live too") and the City Park live oak ("find out what you need to put it
live"; nothing was missing, a name is never a reason). Every photograph was
viewed in the session that ran this. Pins are approximate and every page says
the pin marks the area. Run once; it refuses an id that already exists.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
os.chdir(ROOT)
sys.path.insert(0, HERE)
from sightings_publish import write_image, slugify  # noqa: E402

TODAY = "2026-11-28"
BASE = "https://ancienttrees.app/photos/"
NOTE_TAIL = " Not an open licence: ask before reuse elsewhere. No name is printed beside it (2026-09-04)."

TREES = [
 dict(city="barcelona", sid="6b0ae614-aef6-44d1-a741-12f606bd8a68", user="p_2b760ccfef19d83856c999e0",
  month=11, sent="2026-11-28",
  seen="a black locust in Parc de la Ciutadella, its trunk a bundle of deep rope-like ridges under a tall open crown of yellowing pinnate leaves, two shrubs at its foot, palms and a gravel path behind, daylight, colour.",
  why="Hidde, 2026-11-28: \"i would say worth putting live looks old no?\"",
  tree=dict(id="bcn_063", name="The Roped Black Locust of the Ciutadella", species="Black Locust (Robinia pseudoacacia)",
   location={"address": "Parc de la Ciutadella, Barcelona (the pin marks the area; the exact spot in the park is not known yet)",
             "latitude": 41.3891416, "longitude": 2.184482, "neighbourhood": "Ciutat Vella"},
   how_to_recognise="A black locust whose whole trunk looks plaited from thick grey ropes, standing on bare earth between two round dark-leaved shrubs, a broad old trunk on the left and palms on the right.",
   access="Free, in Parc de la Ciutadella, open daily. Our pin marks the area of the park the reader sent it from, not the tree itself.",
   story=("A reader walking through Parc de la Ciutadella stopped at this black locust and sent it to us, and the trunk is why. Black locust bark furrows with age, but on this one the ridges have grown so deep and so long that the trunk looks plaited from thick grey ropes, twisting up from the ground to where it opens into a high, thin crown.\n\n"
          "Black locusts come from the eastern United States and were planted across Europe's parks in the nineteenth century, when the Ciutadella itself was laid out on the ground of the old fortress. This one shares its patch with palms and other old trees, and two round shrubs stand at its foot like a pair of guards.\n\n"
          "It is not the park's famous black locust, the register's giant near the Cascada fountain. We do not know its age or girth, and our pin marks the part of the park it was sent from rather than the tree. If you find it, tell us where it stands."),
  )),
 dict(city="toronto", sid="5198b700-e6b6-4308-b222-68570b95c2ca", user="p_a30725b92f30d3f70303155e",
  month=11, sent="2026-11-28",
  seen="a lone pine on a lawn, a short thick trunk of plated grey bark from which long limbs sweep out low and level, orange bark on the upper branches, spruces and a gravel path behind, a blue bin at the right, overcast daylight, colour.",
  why="Hidde, 2026-11-28: \"this one can go live too\"",
  tree=dict(id="tro_009", name="The Low-Armed Pine near Ashbridges Bay", species="Scots Pine (Pinus sylvestris)",
   location={"address": "Near Ashbridges Bay Park, Toronto (the pin marks the area; the exact spot is not known yet)",
             "latitude": 43.6589558453554, "longitude": -79.3061309283337, "neighbourhood": "The Beaches"},
   how_to_recognise="A lone pine on a lawn whose lowest limbs run out almost flat from a short plated trunk, one on each side like outstretched arms, with dark spruces and a gravel path behind it.",
   access="On a public lawn near Ashbridges Bay. Our pin marks the area the reader sent it from, not the tree itself.",
   story=("A reader sent us this pine from near Ashbridges Bay in Toronto, on the same walk as the bay's lakeshore pine, and it could hardly look more different. Where most pines climb straight up, this one has spread out. From a short, thick trunk of grey plated bark, two of its lowest limbs run out almost flat across the lawn, one to each side, like arms held wide, and the rest of the crown fans out above them in crooked branches that turn orange towards the tips.\n\n"
          "That orange upper bark is the mark of a Scots pine, the reader's own name for it, a European tree planted widely in Ontario's parks. Left alone on open grass, a Scots pine grows wide and irregular like this rather than tall and narrow.\n\n"
          "We know neither its age nor its girth, and our pin marks the area it was sent from rather than the tree. If you know where it stands, tell us."),
  )),
 dict(city="new-orleans", sid="91f2f869-b590-4465-8512-c49c7ca04a54", user="p_802261c7cf0cd9b255100c55",
  month=11, sent="2026-11-15",
  seen="looking up a massive live oak trunk covered in burls and knots, resurrection fern along the limbs and Spanish moss hanging from them, palmettos behind, overcast daylight, colour.",
  why="Hidde, 2026-11-28: \"find out what you need to put it live\"",
  tree=dict(id="nol_009", name="The Burled Live Oak of the City Park Grove", species="Southern Live Oak (Quercus virginiana)",
   location={"address": "Old live oak grove, City Park, New Orleans (the pin marks where the reader stood)",
             "latitude": 29.983274, "longitude": -90.098953, "neighbourhood": "City Park"},
   how_to_recognise="A colossal live oak trunk swollen with rounded burls the size of boulders at its foot and halfway up, its great limbs furred with resurrection fern and hung with Spanish moss, palmettos behind it.",
   access="Free, in New Orleans City Park, open daily.",
   story=("City Park holds one of the largest stands of old live oaks anywhere, dozens of them with names of their own, and a reader sent us this one from the heart of the grove. We do not yet know which of the named oaks it is, so for now it goes by what everyone notices first: the burls.\n\n"
          "The trunk is enormous, and it is lumpy all the way up. Great rounded swellings the size of boulders crowd its foot, another bulges out at head height, and the bark between them is cut into small dark blocks. Above, the limbs leave the trunk almost level, each one furred with resurrection fern, a fern that curls up brown in dry weather and turns green again after rain, and hung with Spanish moss.\n\n"
          "If you know this oak's name, or have measured it, tell us here and we will add it. Walk all the way round, the burls look different from every side."),
  )),
]


def photo_block(t, fname, w, h):
    return {
        "url": BASE + fname,
        "license": "Provided by a reader through the Ancient Trees app, all rights reserved",
        "attribution": None,
        "status": "approved",
        "width": w,
        "height": h,
        "source": "contributor",
        "contributor_user_id": t["user"],
        "sighting_id": t["sid"],
        "taken_month": t["month"],
        "taken_month_basis": "the photograph's own date",
        "note": ("Photographed by a reader and sent through the app (%s); viewed and approved on %s: %s%s"
                 % (t["sent"], TODAY, t["seen"], NOTE_TAIL)),
    }


def main():
    leads_path = os.path.join("data", "leads", "_sightings.json")
    leads = json.load(open(leads_path, encoding="utf-8"))
    for t in TREES:
        path = os.path.join("data", "cities", t["city"] + ".json")
        doc = json.load(open(path, encoding="utf-8"))
        tree = dict(t["tree"])
        if any(x["id"] == tree["id"] for x in doc["trees"]):
            print("already there:", tree["id"])
            continue
        src = os.path.join("out", "sightings", t["sid"] + ".jpg")
        fname = "%s-%s.jpg" % (tree["id"], slugify(tree["name"].replace("The ", "", 1)))
        w, h = write_image(src, os.path.join("site", "public", "photos", fname))
        tree.update({
            "age_estimate": None, "age_min": None, "age_max": None,
            "verified_sources": [],
            "curation_status": "flagged",
            "location_precision": "approximate",
            "pin_source": {"kind": "reader's pin", "sighting_id": t["sid"], "date": TODAY,
                           "note": "The coordinate the app sent with the photograph, without camera data; "
                                   "it marks the area, not the trunk (%s)." % t["why"]},
            "found_by_reader": {"sighting_id": t["sid"], "date": TODAY},
            "photo": photo_block(t, fname, w, h),
            "verify_notes": ("%s session, Hidde's word on the inspect page: %s, overruling our "
                             "doubt_location hold. Sent by a reader through the app (sighting %s). Photograph "
                             "viewed: %s Pin approximate, the area only; species from the photograph. Nothing "
                             "else invented." % (TODAY, t["why"], t["sid"], t["seen"])),
        })
        order = ["id", "name", "species", "age_estimate", "age_min", "age_max", "location", "story",
                 "how_to_recognise", "verified_sources", "access", "curation_status",
                 "location_precision", "pin_source", "found_by_reader", "photo", "verify_notes"]
        doc["trees"].append({k: tree[k] for k in order})
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        for l in leads["leads"]:
            if str(l.get("sighting_id", "")).lower() == t["sid"]:
                l["status"] = "published"
                l["published_as"] = "%s/%s" % (t["city"], tree["id"])
                l["judged"] = TODAY
        print("live:", t["city"], tree["id"], tree["name"], len(tree["story"].split()), "words")
    with open(leads_path, "w", encoding="utf-8") as fh:
        json.dump(leads, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


if __name__ == "__main__":
    main()
