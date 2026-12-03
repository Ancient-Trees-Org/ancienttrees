"""The best photograph of a tree is its lead (Hidde, 2026-12-03, the Mainau
sequoia: a bark close-up with the garden's label led the page while the same
reader's whole tree sat second in the gallery: "can we make a rule that the
best pictures of trees are chosen as main?").

The rule: among a tree's photographs, the lead is the one that best meets the
Cadiz standard (the whole tree, or most of it, fills the frame; daylight and
colour; survives the centre card crop). A bark, plaque, label or leaf close-up
is never the lead while a photograph of the tree itself is on file; it goes in
the gallery, where it still counts.

One guard: a photograph unique to us (a reader's, our own, one given with
permission) stays ahead of a stock (Commons) one, because only a unique lead
keeps a page in Google (`unique_photo()` in thin_pages.py reads the lead).
So the choice is made among the unique photographs; a stock photograph leads
only when none of them shows the tree to recognise.

    python3 scripts/lead_photo.py --list               trees whose lead reads as a close-up while the gallery holds more
    python3 scripts/lead_photo.py --swap <city> <tree id> <n> "why"
                                                       makes gallery photo n (1 = first) the lead; the old lead goes first in the gallery

--list reads the lead's own note, so it only names trees to LOOK at; the
pixels decide (CLAUDE.md "Look at the pixels before approving").
"""
import json
import os
import re
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(ROOT, "data", "cities")

CLOSE_UP = re.compile(r"(close-?up|detail of|the (furrowed |deep |red |purple-red )?bark of|"
                      r"bark texture|a (sign|plaque|label)\b|the (sign|plaque|label)\b(?! at)|"
                      r"straight up the trunk|looking up (a|the) )", re.I)
WHOLE = re.compile(r"\b(whole|full crown|entire|crown and trunk|from a distance)\b", re.I)
UNIQUE = ("contributor", "ours", "given")


def load(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    m = re.match(r"\{\n( +)\"", text)
    return json.loads(text), (len(m.group(1)) if m else 2)


def save(path, doc, indent):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=indent)
        fh.write("\n")


def is_unique(p):
    lic = (p.get("license") or "").lower()
    return (p.get("source") in UNIQUE or "provided by" in lic
            or "used with permission" in lic)


def swap(city, tree_id, n, why):
    path = os.path.join(CITIES, f"{city}.json")
    doc, indent = load(path)
    tree = next((t for t in doc.get("trees", []) if t.get("id") == tree_id), None)
    if tree is None:
        sys.exit(f"lead_photo: no tree {tree_id} in {city}")
    gallery = list(tree.get("photos") or [])
    if not 1 <= n <= len(gallery):
        sys.exit(f"lead_photo: {tree_id} has {len(gallery)} gallery photograph(s), no number {n}")
    old, new = tree.get("photo") or {}, gallery.pop(n - 1)
    if new.get("status") not in (None, "approved"):
        sys.exit(f"lead_photo: gallery photograph {n} is {new.get('status')}, not approved")
    if is_unique(old) and not is_unique(new):
        sys.exit("lead_photo: the lead is unique to us and this one is stock; "
                 "only a unique lead keeps the page in Google (see the docstring)")
    new = dict(new, status="approved")
    new["lead_since"] = {"date": date.today().isoformat(), "why": why}
    tree["photo"] = new
    if old.get("url"):
        tree["photos"] = [old] + gallery
    else:
        tree["photos"] = gallery
    if not tree["photos"]:
        tree.pop("photos")
    save(path, doc, indent)
    print(f"lead_photo: {city}/{tree_id} now leads with {new.get('url')}")
    print(f"  old lead moved to the gallery: {old.get('url')}")
    return 0


def listing():
    hits = 0
    for name in sorted(os.listdir(CITIES)):
        if not name.endswith(".json"):
            continue
        doc, _ = load(os.path.join(CITIES, name))
        for t in doc.get("trees", []):
            lead, gallery = t.get("photo") or {}, t.get("photos") or []
            if not lead.get("url") or not gallery:
                continue
            note = lead.get("note") or ""
            # What the viewing pass wrote the lead shows: after its colon.
            shows = note.split(": ", 1)[-1][:220]
            if not CLOSE_UP.search(shows) or WHOLE.search(shows):
                continue
            hits += 1
            print(f"{name[:-5]}/{t['id']}  {t.get('name', '')[:40]}  gallery {len(gallery)}")
            print(f"    lead: {note[:160]}")
    print(f"{hits} tree(s) to look at")
    return 0


def main(argv):
    if argv[:1] == ["--list"]:
        return listing()
    if argv[:1] == ["--swap"] and len(argv) == 5:
        return swap(argv[1], argv[2], int(argv[3]), argv[4])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
