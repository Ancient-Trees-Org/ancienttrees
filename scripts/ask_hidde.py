#!/usr/bin/env python3
"""Photographs neither judge can settle, for Hidde to look at in the digest.

Hidde, 2026-12-18, after the Elephant-Trunk Fig of Tilaran left four gallery
photographs nobody could match with certainty: "use me if you cant figure it
out - put them in the dd and i will help". So a photograph that both the judge
and the blind look leave at "cannot tell" is a row here; the digest page shows
it beside the page's own photographs until he answered. Never a question the
pixels, a source or the reader can answer, and never a wait for his answer:
what is live stays live and what is held stays held meanwhile.

    python3 scripts/ask_hidde.py --add <city>/<tree id> <sighting id or file name> "<the question, in plain words>" [--kind same_tree|who_took_it]
    python3 scripts/ask_hidde.py --list
    python3 scripts/ask_hidde.py --answer <city>/<tree id> <sighting id or file name> "<his words>" [--yes]

--yes is "it is our tree": a held photograph goes back in the queue at the next
sightings_inbox.py. Since 2026-12-20 an unmatched trunk alone is no question
for him either (sightings_publish.py against()): ask only on a real doubt.
The session that hears his answer does what it says, then files it. The ledger
(data/photo-questions.json) is public: no name, no words of a reader in it.
"""
import base64
import datetime
import html
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
LEDGER = os.path.join(ROOT, "data", "photo-questions.json")


def load():
    try:
        with open(LEDGER, encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        return {"_note": "Photographs neither judge can settle, for Hidde (scripts/ask_hidde.py).", "questions": []}


def save(doc):
    with open(LEDGER, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    import digest_state  # the digest page hides and rebuilds itself (2026-12-22)
    digest_state.changed("a photo question answered", LEDGER)


def open_questions():
    return [q for q in load()["questions"] if not q.get("answer")]


def _tree(where):
    city, _, tid = where.partition("/")
    path = os.path.join(ROOT, "data", "cities", f"{city}.json")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        return next((t for t in json.load(fh).get("trees", []) if t.get("id") == tid), None)


def add(where, photo, question, kind="same_tree"):
    if not _tree(where):
        sys.exit(f"ask_hidde: no tree {where}")
    if kind not in ("same_tree", "who_took_it") or len(question.strip()) < 15:
        sys.exit("ask_hidde: ask a whole question; kind is same_tree or who_took_it")
    doc = load()
    if any(q["tree"] == where and q["photo"] == photo and not q.get("answer") for q in doc["questions"]):
        print("ask_hidde: already asked")
        return 0
    doc["questions"].append({"tree": where, "photo": photo, "kind": kind, "question": question.strip(),
                             "asked": datetime.date.today().isoformat(), "answer": None})
    save(doc)
    print(f"ask_hidde: {where} goes in the digest")
    return 0


def said_yes():
    """The sighting ids he said are our tree: held ones go back in the queue."""
    return {q["photo"].split("-extra-")[0] for q in load()["questions"] if q.get("yes")}


def answer(where, photo, words, yes=False):
    doc = load()
    q = next((q for q in doc["questions"] if q["tree"] == where and q["photo"] == photo and not q.get("answer")), None)
    if not q or not words.strip():
        sys.exit("ask_hidde: no such open question, or no answer given")
    q["answer"], q["answered"] = words.strip(), datetime.date.today().isoformat()
    if yes:
        q["yes"] = True
    save(doc)
    print(f"ask_hidde: {where} answered; {len(open_questions())} open")
    return 0


def pictures(q, rows):
    """(the photograph asked about, the page's other photographs) as files.
    One that is held is on no page: the copy the inbox or photos page fetched."""
    here = [r for r in rows if f"{r['city']}/{r['id']}" == q["tree"]]
    key = q["photo"]
    mine = next((r for r in here if r["sid"] == key or r["url"].endswith(key)), None)
    sent = [os.path.join(ROOT, "out", d, key + ".jpg") for d in ("sightings", "photos")]
    asked = next((p for p in sent if os.path.exists(p)), None) if q["kind"] == "who_took_it" or not mine else None
    return asked or (mine or {}).get("file"), [r["file"] for r in here if r is not mine][:3]


def _img(path, label):
    from PIL import Image, ImageOps
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    im.thumbnail((640, 640))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=80)
    return ('<figure style="margin:0;flex:1 1 200px;max-width:320px"><img alt="" style="width:100%%;border-radius:8px" '
            'src="data:image/jpeg;base64,%s"><figcaption>%s</figcaption></figure>'
            % (base64.b64encode(buf.getvalue()).decode(), html.escape(label)))


def _sent(tree_id):
    """Every photograph sent for this tree, or [] without the service key.
    Read for the page on this Mac only; nothing of it goes in the ledger."""
    import sightings_inbox as si
    if not si.KEY:
        return []
    try:
        return si.supa("/rest/v1/sightings?select=id,user_id,lat,lng,taken_at,taken_basis,note"
                       f"&tree_id=eq.{tree_id}") or []
    except Exception:
        return []


def _gap(a, b):
    from datetime import datetime as dt
    try:
        return abs((dt.fromisoformat(a["taken_at"][:19]) - dt.fromisoformat(b["taken_at"][:19])).total_seconds())
    except (KeyError, TypeError, ValueError):
        return None


def facts(q, t, sent):
    """What we know beside the picture, in plain lines (Hidde, 2026-12-20:
    "do you know more info about location or anything just the visual is hard").

    A photograph without a location of its own arrives carrying our own pin,
    digit for digit (move_pin in sightings_publish.py): said as "no GPS", never
    as "0 m away", unless it was taken minutes from the one that set the pin."""
    from sightings_inbox import metres
    loc, out = t.get("location") or {}, []
    where = ", ".join(x for x in (loc.get("address"), loc.get("neighbourhood")) if x)
    size = f", {t['girth_cm'] / 100:.1f} m round" if t.get("girth_cm") else ""
    out.append(f"Our tree: {t.get('species') or 'species unknown'}{size}. {where}".strip())
    if t.get("recognise"):
        out.append(f"How to know it: {t['recognise']}")
    sid, extra = q["photo"].split("-extra-")[0], "-extra-" in q["photo"]
    lead_id = ((t.get("photo") or {}).get("sighting_id") or "").split("-extra-")[0]
    by = {r["id"].lower(): r for r in sent}
    me, lead = by.get(sid.lower()), by.get(lead_id.lower())
    if not me:
        out.append("Where it was taken: could not be looked up.")
        return out
    if extra and lead_id == sid:
        out.append("Sent together with the lead photograph, by the same person, as one tree.")
    elif lead and lead is not me:
        gap = _gap(me, lead)
        if me["user_id"] != lead["user_id"]:
            out.append("Sent by somebody else than the lead photograph.")
        elif gap is not None and gap < 3600 and me.get("taken_basis") == "photo":
            out.append("Same person as the lead photograph, taken "
                       + (f"{gap:.0f} seconds" if gap < 120 else f"{gap / 60:.0f} minutes") + " apart.")
        else:
            out.append("Same person as the lead photograph, sent at another time.")
    if me.get("lat") is None or loc.get("latitude") is None:
        out.append("GPS: none.")
        return out
    d = metres(me["lat"], me["lng"], loc["latitude"], loc["longitude"])
    src = t.get("pin_source") or {}
    setter = by.get((src.get("sighting_id") or "").lower())
    near = setter and setter["user_id"] == me["user_id"] and (_gap(me, setter) or 0) < 900
    if "hand-placed" in (src.get("kind") or ""):
        out.append("GPS: none, the reader placed the pin on the map by hand.")
    elif d < 0.5 and not (src.get("kind") == "reader GPS fix" and near):
        out.append("GPS: none of its own, it carries our pin.")
    elif d < 0.5:
        out.append("GPS: our pin was set from this person's position here, minutes apart at most.")
    else:
        out.append(f"GPS: taken {d:.0f} m from our pin (a phone is often 5 to 20 m off).")
        if lead and lead is not me and lead.get("lat") is not None:
            e = metres(me["lat"], me["lng"], lead["lat"], lead["lng"])
            out.append("Same GPS point as the lead photograph." if e < 0.5
                       else f"The lead photograph was taken {e:.0f} m from where this one was.")
    return out


def digest_html():
    """(how many are open, the block with the pictures) for show_digest.py."""
    qs = open_questions()
    if not qs:
        return 0, None
    import photo_checks
    rows, out, sent = photo_checks.live(), [], {}
    for q in qs:
        t = _tree(q["tree"]) or {}
        tid = q["tree"].rsplit("/", 1)[-1]
        if tid not in sent:
            sent[tid] = _sent(tid)
        known = "".join(f"<li>{html.escape(x)}</li>" for x in facts(q, t, sent[tid]))
        loc = t.get("location") or {}
        if loc.get("latitude") is not None:
            known += ('<li><a href="https://www.google.com/maps/search/?api=1&amp;query=%s,%s" target="_blank">'
                      'Our pin on the map</a></li>' % (loc["latitude"], loc["longitude"]))
        asked, others = pictures(q, rows)
        figs = [_img(asked, "This one")] if asked else ["<p>The photograph is not on this Mac.</p>"]
        if q["kind"] == "same_tree":
            figs += [_img(p, "On the page") for p in others]
        out.append('<section style="margin:0 0 28px"><h3>%s</h3><p>%s</p><ul>%s</ul>'
                   '<div style="display:flex;flex-wrap:wrap;gap:8px">%s</div></section>'
                   % (html.escape(t.get("name") or q["tree"]), html.escape(q["question"]), known, "".join(figs)))
    return len(qs), "".join(out)


def main(argv):
    kind = "same_tree"
    if "--kind" in argv:
        i = argv.index("--kind")
        kind, argv = argv[i + 1], argv[:i] + argv[i + 2:]
    if argv[:1] == ["--add"] and len(argv) == 4:
        return add(argv[1], argv[2], argv[3], kind)
    if argv[:1] == ["--answer"] and len(argv) in (4, 5) and argv[4:] in ([], ["--yes"]):
        return answer(argv[1], argv[2], argv[3], yes=len(argv) == 5)
    if argv[:1] == ["--list"]:
        for q in open_questions():
            print(f"{q['asked']}  {q['tree']}  {q['photo']}  {q['question']}")
        print(f"ask_hidde: {len(open_questions())} open")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
