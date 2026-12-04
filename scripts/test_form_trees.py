"""Tests for scripts/form_trees.py: no network.
python3 scripts/test_form_trees.py

Found through Bruce's report (2026-12-04): trees sent through the website
form never reached the sender's My trees, so the ⋯ to edit them never showed.
form_trees.py moves them onto the account; these pin the parts that decide
what moves."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import form_trees as ft

fails = []


def expect(name, got, want):
    ok = got == want
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f": got {got!r}, want {want!r}"))
    if not ok:
        fails.append(name)


CENTRES = {"melbourne": (-37.8136, 144.9631)}

# ids: one row per submission, and back again
sid = ft.form_sighting(2000)
expect("form id is a uuid shape", sid, "f0f0f0f0-0000-4000-8000-000000002000")
expect("form id reads back", ft.tip_of(sid), 2000)
expect("an app id is no form tip", ft.tip_of("6b1d2c3e-1111-4000-8000-000000002000"), None)

# what people type as a place
expect("a plain pair", ft.typed_pin("-37.830660, 144.980384"), (-37.830660, 144.980384))
expect("a Maps @ link", ft.typed_pin("https://www.google.com/maps/@-37.81,144.96,17z"), (-37.81, 144.96))
expect("a Maps place link", ft.typed_pin("https://maps.google.com/x/data=!3d-37.82!4d144.97"), (-37.82, 144.97))
expect("words are no pin", ft.typed_pin("near the gate of the gardens"), None)
expect("zero zero is no pin", ft.typed_pin("0, 0"), None)

# a dropped minus is mended near the named place, a far pin is refused
expect("Bruce's dropped minus", ft.sane_pin((37.830660, 144.980384), "Melbourne, Australia", CENTRES),
       (-37.830660, 144.980384))
expect("a right pin stays", ft.sane_pin((-37.83, 144.98), "Melbourne", CENTRES), (-37.83, 144.98))
expect("a pin in another country is refused", ft.sane_pin((52.1, 5.3), "Melbourne", CENTRES), None)
expect("a place we do not map is taken on their word", ft.sane_pin((52.1, 5.3), "Baarn", CENTRES), (52.1, 5.3))

# grouping: two trees of one name are two trees, a tree sent twice is one
a = {"id": 1, "user_id": "u", "tree": "Bunya Pine", "city": "Melbourne", "location_hint": "-37.8301,144.9802",
     "created_at": "2026-12-01T10:00:00Z", "photo": "u/a.jpg"}
b = dict(a, id=2, location_hint="-37.8012,144.9511", created_at="2026-12-01T11:00:00Z", photo="u/b.jpg")
c = dict(a, id=3, created_at="2026-12-02T10:00:00Z", photo="u/c.jpg")
rows = ft.plan([a, b, c], {}, CENTRES)
expect("two Bunya Pines apart, the same one sent twice once", sorted(s["id"] for s, _ in rows), [2, 3])
expect("not live is sent", {r["status"] for _, r in rows}, {"sent"})

# a live tip gets its own row with our tree, and its repeats get none
tree = {"id": "mel_027", "name": "The Cypress", "species": "Monterey Cypress (Cupressus macrocarpa)",
        "location": {"latitude": -37.83, "longitude": 144.98}}
rows = ft.plan([a, c], {3: ("melbourne", tree)}, CENTRES)
expect("only the live tip moves", [s["id"] for s, _ in rows], [3])
expect("live row is published on our tree", (rows[0][1]["status"], rows[0][1]["tree_id"]), ("published", "mel_027"))

# an answer that went elsewhere does not become a tree
expect("outcome changed without a tree moves nothing",
       ft.plan([dict(a, outcome="changed")], {}, CENTRES), [])
expect("no pin moves nothing", ft.plan([dict(a, location_hint="by the lake")], {}, CENTRES), [])

print("\n%d failed" % len(fails) if fails else "\nall passed")
sys.exit(1 if fails else 0)
