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
    python3 scripts/ask_hidde.py --answer <city>/<tree id> <sighting id or file name> "<his words>"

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


def answer(where, photo, words):
    doc = load()
    q = next((q for q in doc["questions"] if q["tree"] == where and q["photo"] == photo and not q.get("answer")), None)
    if not q or not words.strip():
        sys.exit("ask_hidde: no such open question, or no answer given")
    q["answer"], q["answered"] = words.strip(), datetime.date.today().isoformat()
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


def digest_html():
    """(how many are open, the block with the pictures) for show_digest.py."""
    qs = open_questions()
    if not qs:
        return 0, None
    import photo_checks
    rows, out = photo_checks.live(), []
    for q in qs:
        t = _tree(q["tree"]) or {}
        asked, others = pictures(q, rows)
        figs = [_img(asked, "This one")] if asked else ["<p>The photograph is not on this Mac.</p>"]
        if q["kind"] == "same_tree":
            figs += [_img(p, "On the page") for p in others]
        out.append('<section style="margin:0 0 28px"><h3>%s</h3><p>%s</p>'
                   '<div style="display:flex;flex-wrap:wrap;gap:8px">%s</div></section>'
                   % (html.escape(t.get("name") or q["tree"]), html.escape(q["question"]), "".join(figs)))
    return len(qs), "".join(out)


def main(argv):
    kind = "same_tree"
    if "--kind" in argv:
        i = argv.index("--kind")
        kind, argv = argv[i + 1], argv[:i] + argv[i + 2:]
    if argv[:1] == ["--add"] and len(argv) == 4:
        return add(argv[1], argv[2], argv[3], kind)
    if argv[:1] == ["--answer"] and len(argv) == 4:
        return answer(argv[1], argv[2], argv[3])
    if argv[:1] == ["--list"]:
        for q in open_questions():
            print(f"{q['asked']}  {q['tree']}  {q['photo']}  {q['question']}")
        print(f"ask_hidde: {len(open_questions())} open")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
