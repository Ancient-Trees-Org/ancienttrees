#!/usr/bin/env python3
"""A photograph nobody can settle reaches Hidde with its pictures, and leaves
the digest when he answered (Hidde, 2026-12-18: "put them in the dd")."""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image  # noqa: E402

import ask_hidde as ah  # noqa: E402
import photo_checks as pc  # noqa: E402

tmp = tempfile.mkdtemp()
ah.ROOT, ah.LEDGER = tmp, os.path.join(tmp, "q.json")
os.makedirs(os.path.join(tmp, "data", "cities"))
json.dump({"trees": [{"id": "twn_001", "name": "The <Old> Oak"}]},
          open(os.path.join(tmp, "data", "cities", "town.json"), "w"))
files = []
for i, c in enumerate(("red", "green")):
    files.append(os.path.join(tmp, f"{i}.jpg"))
    Image.new("RGB", (50, 50), c).save(files[-1])
pc.live = lambda *a: [{"city": "town", "id": "twn_001", "n": i, "file": f, "url": f"u/{i}.jpg", "sid": f"s-{i}"}
                      for i, f in enumerate(files)]
assert ah.digest_html() == (0, None)
ah.main(["--add", "town/twn_001", "s-1", "Is this the same oak as the first photograph?"])
ah.main(["--add", "town/twn_001", "s-1", "Is this the same oak as the first photograph?"])
n, page = ah.digest_html()
assert n == 1 and page.count("<img") == 2 and "&lt;Old&gt;" in page
assert ah.pictures(ah.open_questions()[0], pc.live()) == (files[1], [files[0]])
ah.main(["--answer", "town/twn_001", "s-1", "yes, same"])
assert ah.digest_html() == (0, None)
show = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "show_digest.py"), encoding="utf-8").read()
assert "ask_hidde.digest_html()" in show, "the digest page no longer shows the photographs that wait for him"

# What we know beside the picture (Hidde, 2026-12-20): an echoed pin is "no GPS",
# never "0 m away"; a real fix says its distance.
_t = {"species": "Oak", "girth_cm": 500, "location": {"latitude": 10.0, "longitude": 10.0},
      "photo": {"sighting_id": "lead"}, "pin_source": {}}
_row = {"user_id": "a", "taken_at": "2026-12-19T10:00:00", "taken_basis": "photo", "lat": 10.0, "lng": 10.0}
_lead = dict(_row, id="lead", taken_at="2026-12-19T10:00:30", lat=10.0002)
_says = lambda me, t=_t: " ".join(ah.facts({"photo": "me"}, t, [dict(_row, id="me", **me), _lead]))
assert "none of its own" in _says({}) and "30 seconds apart" in _says({})
assert "taken 22 m from our pin" in _says({"lat": 10.0002}) and "Same GPS point" in _says({"lat": 10.0002})
assert "somebody else" in _says({"user_id": "b"})
_set = dict(_t, pin_source={"kind": "reader GPS fix", "sighting_id": "lead"})
assert "pin was set from this person" in _says({}, _set)
assert "none of its own" in _says({"taken_at": "2026-11-19T10:00:00"}, _set)
assert "could not be looked up" in " ".join(ah.facts({"photo": "me"}, _t, []))
print("test_ask_hidde: ok")
