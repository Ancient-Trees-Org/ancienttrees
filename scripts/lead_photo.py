"""The best photograph of a tree is its lead (Hidde, 2026-12-03, the Mainau
sequoia: a bark close-up with the garden's label led the page while the same
reader's whole tree sat second in the gallery: "can we make a rule that the
best pictures of trees are chosen as main?").

The rule: among a tree's photographs, the lead is the one that best meets the
Cadiz standard (the whole tree, or most of it, fills the frame; daylight and
colour; survives the centre card crop). A bark, plaque, label or leaf close-up
is never the lead while a photograph of the tree itself is on file; it goes in
the gallery, where it still counts.

A photograph without people leads over one with somebody in it (Hidde,
2026-12-24, a woman in front of the yang na of Chiang Mai: "ik vind dat het
platform om bomen moet gaan"), as long as it shows the tree and not a sign or
a bit of bark. A photograph with somebody you notice carries `people_shown`;
a speck far off does not count. --list names those leads too.

One guard: a photograph unique to us (a reader's, our own, one given with
permission) stays ahead of a stock (Commons) one, because only a unique lead
keeps a page in Google (`unique_photo()` in thin_pages.py reads the lead).
So the choice is made among the unique photographs; a stock photograph leads
only when none of them shows the tree to recognise.

    python3 scripts/lead_photo.py --list               trees whose lead reads as a close-up while the gallery holds more
    python3 scripts/lead_photo.py --compare <city> <tree id> <n>
                                                       the sheet for the trunk-blind agent, gallery photo n against the rest
    python3 scripts/lead_photo.py --swap <city> <tree id> <n> "why" "<part of the tree>" "<where in n>" "<where in the old lead>"
                                                       makes gallery photo n (1 = first) the lead; the old lead goes first in the gallery

THE SAME TREE FIRST (2026-12-18, the Elephant-Trunk Fig of Tilaran): a lead
with plain bands was swapped for "the fig roots filling the frame", which were
the fig next door. The whole page was then about another tree. So a swap names
a part of the tree seen in both photographs, and the trunk-blind agent, who
sees only the --compare sheet, must agree. A lead that shows no trunk (a sign,
a bark close-up: "sign", "close_up" or "night" in place of the part) has
nothing to compare; then the blind look goes against the other photographs, or
is not asked when there are none. Photographs of the same send are never
compared with each other: a reader's view of the whole tree or group leads over
their own close-up, without a question to Hidde (2026-12-27, the elms of
Kungstradgarden: "Ja, zet vooraan", "en onthou dat"). Bands and a picture another tree
shows are refused (photo_checks.py).

--list reads the lead's own note, so it only names trees to LOOK at; the
pixels decide (CLAUDE.md "Look at the pixels before approving").
"""
import json
import os
import re
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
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


NO_TRUNK = ("close_up", "sign", "night")


def send(p):
    """The send a photograph came in: a further one carries its first one's id."""
    return re.sub(r"-extra-\d+$", "", p.get("sighting_id") or "")


def _files(city, tree_id, cities=None):
    import photo_checks
    return {r["n"]: r for r in photo_checks.live(cities or CITIES) if (r["city"], r["id"]) == (city, tree_id)}


def blind_key(url):
    return "lead:" + (url or "").rsplit("/", 1)[-1]


def compare(city, tree_id, n):
    """Gallery photograph n as A and the rest of the page as B, for the blind look."""
    import sightings_publish as sp
    rows = _files(city, tree_id)
    if n not in rows:
        sys.exit(f"lead_photo: {tree_id} shows no gallery photograph {n} that we hold a copy of")
    rest = [r for k, r in sorted(rows.items()) if k != n][:5]
    if not rest:
        sys.exit(f"lead_photo: {tree_id} has nothing to compare it with")
    out = sp._sheet([("A", rows[n]["file"])] + [(f"B{i}", r["file"]) for i, r in enumerate(rest, 1)],
                    os.path.join(sp.blind_dir(), sp.blind_code(blind_key(rows[n]["url"])) + ".jpg"))
    print(f"lead_photo: give the trunk-blind agent only {os.path.relpath(out, ROOT)}")
    return 0


def swap_problem(city, tree_id, new, others, anchor):
    """Why this photograph may not lead the page, or None."""
    import photo_checks
    import sightings_publish as sp
    url = new.get("url") or ""
    f = next((r["file"] for r in _files(city, tree_id).values() if r["url"] == url), None)
    if f:
        wait = photo_checks.problem(f, city, tree_id, new.get("sighting_id") or "", names=(url,))
        if wait:
            return wait
    if not anchor:
        return ("name a part of the tree seen in both photographs: --swap ... \"why\" \"<part>\" "
                "\"<where in the new>\" \"<where in the old>\", or close_up, sign or night when the old "
                "lead shows no trunk")
    if anchor[0] not in NO_TRUNK:
        said = dict(zip(("feature", "in_new", "in_old"), anchor))
        problem = sp._anchor_problem(said, "in_new", "in_old", "a swap")
        if problem:
            return problem
    else:
        # One reader, one send: their wide view and their close-up are one
        # visit to one tree, and a blind look can never match bark to a crown.
        others = [x for x in others if not (send(new) and send(x) == send(new))]
        if not others:
            return None
    blind = sp.blind_answer(blind_key(url))
    if not blind:
        return "no blind look yet: lead_photo.py --compare, then the trunk-blind agent on that sheet only"
    if (blind.get("same_tree") or "").lower() != "yes":
        return (f"the blind look says {blind.get('same_tree') or 'nothing'}: the lead stays, and a plain "
                "'no' means one of the two photographs is on the wrong page")
    return sp._anchor_problem(blind.get("anchor"), "in_a", "in_b", "the blind look")


def swap(city, tree_id, n, why, anchor=()):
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
    problem = swap_problem(city, tree_id, new, [x for x in gallery if x.get("status") in (None, "approved")], anchor)
    if problem:
        sys.exit(f"lead_photo: {problem}")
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
            close = CLOSE_UP.search(shows) and not WHOLE.search(shows)
            people = lead.get("people_shown") and any(
                x.get("url") and x.get("status") in (None, "approved") and is_unique(x) >= is_unique(lead)
                and not any(x.get(k) for k in ("people_shown", "people_subject", "sign_subject"))
                for x in gallery)
            if not close and not people:
                continue
            hits += 1
            print(f"{name[:-5]}/{t['id']}  {t.get('name', '')[:40]}  gallery {len(gallery)}")
            print(f"    lead: {note[:160]}")
    print(f"{hits} tree(s) to look at")
    return 0


def main(argv):
    if argv[:1] == ["--list"]:
        return listing()
    if argv[:1] == ["--compare"] and len(argv) == 4:
        return compare(argv[1], argv[2], int(argv[3]))
    if argv[:1] == ["--swap"] and len(argv) >= 5:
        return swap(argv[1], argv[2], int(argv[3]), argv[4], argv[5:8])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
