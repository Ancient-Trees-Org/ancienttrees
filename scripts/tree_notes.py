#!/usr/bin/env python3
"""Notes from visitors (supabase/tree-notes.sql): what the night run reads.

A note goes live for everyone the moment it is written (Hidde, 2026-10-24:
"zet gewoon live en we kunnen altijd wegmodereren later"), so somebody has to
read them afterwards. This is that reader.

  python3 scripts/tree_notes.py --new            every note not yet read, with the tree
  python3 scripts/tree_notes.py --seen           mark what the last --new printed as read
  python3 scripts/tree_notes.py --waiting        how many are unread (exit 0 if any), marks nothing
  python3 scripts/tree_notes.py --hide <code> <tree_id> "<why>"
                                                 take one down (hidden=true; the person
                                                 still sees and can edit their own)
  python3 scripts/tree_notes.py --move <code> <from_tree> <to_tree> "<why>"
                                                 a note written under the wrong tree goes
                                                 under the one it is about (2026-11-29)
  python3 scripts/tree_notes.py --show <code> <tree_id>
                                                 put it back
  python3 scripts/tree_notes.py --answer <code> <tree_id> "<our words>"
  python3 scripts/tree_notes.py --unanswer <code> <tree_id>
                                                 our answer under that note, shown as
                                                 "Ancient Trees" on web and app (2026-12-08)
  python3 scripts/tree_notes.py --push-answers   push answers Supabase does not have yet
  python3 scripts/tree_notes.py --count          one line for the digest
  python3 scripts/tree_notes.py --noted          write data/tree-notes-live.json (tree ids
                                                 with a visible reader's note; Google reads
                                                 those pages as reader content)

Needs SUPABASE_SERVICE_KEY. What has been read is in data/notes-seen.json as
(code, tree_id, updated_at): codes, never ids (scripts/people.py), and never
the text, which stays in Supabase. A note is taken down for the closed list
only: another person's name or address, abuse, an instruction that harms the
tree (CLAUDE.md, Stories), spam. A writer who signs their own note chose to
share their name, and it stays (Hidde, 2026-11-17, the Maria Aurora fig: "mensen
kiezen hier zelf voor"). A wrong fact is answered on the page, never
deleted: readers correct us too.
"""
import datetime
import json
import os
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import people  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUPA = "https://caimvxiyrtifilimlkqw.supabase.co"
KEY = os.environ.get("SUPABASE_SERVICE_KEY")
SEEN = os.path.join(ROOT, "data", "notes-seen.json")
NOTED = os.path.join(ROOT, "data", "tree-notes-live.json")
# What the last --new printed, so --seen marks exactly the notes somebody read
# and never one that arrived in between. Until 2026-10-25 the knock ran
# `--new --seen` into the Actions log, so every note was marked read and no run
# ever saw one.
PENDING = os.path.join(ROOT, "out", "tmp", "notes-pending.json")


def supa(path, method="GET", body=None):
    import supa_page  # a table read pages past Supabase's 1,000 cap (2026-11-30)
    if supa_page.wants_paging(path, method) and body is None:
        return supa_page.read_all(lambda p: supa(p, method, body), path)
    h = {"apikey": KEY, "Authorization": "Bearer " + KEY}
    data = None
    if body is not None:
        h["Content-Type"] = "application/json"
        h["Prefer"] = "return=minimal"
        data = json.dumps(body).encode()
    req = urllib.request.Request(SUPA + path, data=data, method=method, headers=h)
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
        return json.loads(raw) if raw else None


def load_seen():
    try:
        return json.load(open(SEEN, encoding="utf-8"))
    except Exception:
        return {"_note": "Visitor notes the night run has read: (code, tree_id) -> updated_at. "
                         "Codes, never ids; the words stay in Supabase.", "seen": {}}


def save_seen(doc):
    with open(SEEN, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def tree_names():
    out = {}
    import glob
    for fp in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        try:
            c = json.load(open(fp, encoding="utf-8"))
        except Exception:
            continue
        for t in c.get("trees", []):
            out[t.get("id")] = (t.get("name"), c.get("city"))
    return out


def rows():
    return supa("/rest/v1/tree_notes?select=user_id,tree_id,body,hidden,created_at,updated_at"
                "&order=updated_at.desc&limit=500") or []


def unread():
    seen = load_seen().setdefault("seen", {})
    out = []
    for r in rows():
        k = f"{people.ref(r['user_id'])}|{r['tree_id']}"
        if seen.get(k) != r["updated_at"]:
            out.append((k, r))
    return out


def new():
    names = tree_names()
    fresh = unread()
    os.makedirs(os.path.dirname(PENDING), exist_ok=True)
    with open(PENDING, "w", encoding="utf-8") as fh:
        json.dump({k: r["updated_at"] for k, r in fresh}, fh)
    if not fresh:
        print("tree notes: nothing new")
        return 0
    print(f"tree notes: {len(fresh)} new or changed. Read each; hide only for the closed "
          "list (--hide), then --seen.")
    for k, r in fresh:
        name, city = names.get(r["tree_id"], (r["tree_id"], "?"))
        flag = " HIDDEN" if r.get("hidden") else ""
        try:
            import note_checks
            doubt = note_checks.kinds(r.get("body"))
            if doubt:
                # Investigated by the reader judge (note_checks.py --open).
                flag += "  DOUBTS THE TREE: " + ",".join(doubt)
        except Exception:  # noqa: BLE001
            pass
        print(f"\n  {k}  {r['updated_at'][:10]}  {name} ({city}){flag}")
        print("    " + (r["body"] or "").replace("\n", "\n    "))
    return 0


def mark_seen():
    try:
        printed = json.load(open(PENDING, encoding="utf-8"))
    except Exception:
        print("tree notes: run --new first and read what it prints; nothing marked")
        return 1
    doc = load_seen()
    doc.setdefault("seen", {}).update(printed)
    save_seen(doc)
    os.remove(PENDING)
    print(f"tree notes: {len(printed)} marked read")
    return 0


def waiting():
    n = len(unread())
    print(f"tree notes: {n} unread")
    return 0 if n else 1


def set_hidden(code, tree_id, hidden, why=""):
    uid = people.uid(code)
    if not uid:
        print(f"tree notes: no account behind code {code}")
        return 1
    q = f"/rest/v1/tree_notes?user_id=eq.{uid}&tree_id=eq.{urllib.parse.quote(tree_id)}"
    supa(q, "PATCH", {"hidden": hidden})
    doc = load_seen()
    doc.setdefault("taken_down", []).append({"code": code, "tree_id": tree_id, "hidden": hidden,
                                             "why": why[:200], "on": datetime.date.today().isoformat()})
    save_seen(doc)
    print(f"tree notes: {code} on {tree_id} {'hidden' if hidden else 'shown again'}")
    return 0


def move(code, from_tree, to_tree, why=""):
    """Put a note under the tree it is about (Hidde, 2026-11-29: "kunnen we
    die verplaatsen naar de juiste?", the Varese cedar written under a
    Bavarian oak). Refused when the writer already has a note on the target,
    since a person keeps one note per tree."""
    uid = people.uid(code)
    if not uid:
        print(f"tree notes: no account behind code {code}")
        return 1
    if to_tree not in tree_names():
        print(f"tree notes: no published tree {to_tree}")
        return 1
    there = supa(f"/rest/v1/tree_notes?select=tree_id&user_id=eq.{uid}&tree_id=eq.{urllib.parse.quote(to_tree)}")
    if there:
        print(f"tree notes: {code} already has a note on {to_tree}; nothing moved")
        return 1
    q = f"/rest/v1/tree_notes?user_id=eq.{uid}&tree_id=eq.{urllib.parse.quote(from_tree)}"
    if not supa(q.replace("tree_notes?", "tree_notes?select=tree_id&")):
        print(f"tree notes: {code} has no note on {from_tree}")
        return 1
    supa(q, "PATCH", {"tree_id": to_tree})
    doc = load_seen()
    doc.setdefault("moved", []).append({"code": code, "from": from_tree, "to": to_tree,
                                        "why": why[:200], "on": datetime.date.today().isoformat()})
    save_seen(doc)
    print(f"tree notes: {code}'s note moved from {from_tree} to {to_tree}")
    return 0


ANSWERS = os.path.join(ROOT, "data", "note-answers.json")


def load_answers():
    try:
        return json.load(open(ANSWERS, encoding="utf-8"))
    except Exception:
        return {"_note": "Our answers under readers' notes (Hidde, 2026-12-08, 'Ja, bouw het'): "
                         "(code|tree_id) -> our words, the day, and whether Supabase has it. "
                         "Written by scripts/tree_notes.py --answer; pushed to note_answers "
                         "(supabase/note-hearts-answers.sql). Our words only, never the reader's.",
                "answers": {}}


def save_answers(doc):
    with open(ANSWERS, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def answer(code, tree_id, text):
    """Our answer under one note, shown under it on web and app as "Ancient
    Trees" (Hidde, 2026-12-08: the owner's response on Google Maps). Kept in
    data/note-answers.json and pushed to Supabase; a push that cannot land
    yet (the SQL not pasted, offline) waits for push_answers()."""
    text = (text or "").strip()
    if not text or len(text) > 600:
        print("tree notes: an answer is 1 to 600 characters")
        return 1
    if "—" in text or "–" in text:
        print("tree notes: no em or en dashes in an answer (hard rule 3)")
        return 1
    if not people.uid(code):
        print(f"tree notes: no account behind code {code}")
        return 1
    doc = load_answers()
    doc.setdefault("answers", {})[f"{code}|{tree_id}"] = {
        "text": text, "on": datetime.date.today().isoformat(), "pushed": False}
    save_answers(doc)
    n = push_answers(doc)
    print(f"tree notes: answer on {code}|{tree_id} saved" + ("" if n else ", waits for Supabase"))
    return 0


def unanswer(code, tree_id):
    """Take our answer off a note (Hidde, 2026-12-10, on the Trate linden:
    "deze voelt echt n beetje nutteloos toch haal weg"): from Supabase and
    from data/note-answers.json."""
    doc = load_answers()
    key = f"{code}|{tree_id}"
    uid = people.uid(code)
    if not uid:
        print(f"tree notes: no account behind code {code}")
        return 1
    import supa_page
    got = supa_page.read_all(
        supa, f"/rest/v1/tree_notes?select=id&user_id=eq.{uid}&tree_id=eq.{urllib.parse.quote(tree_id)}")
    if isinstance(got, list) and got and got[0].get("id"):
        h = {"apikey": KEY, "Authorization": "Bearer " + KEY, "Prefer": "return=minimal"}
        req = urllib.request.Request(SUPA + f"/rest/v1/note_answers?note_id=eq.{got[0]['id']}",
                                     method="DELETE", headers=h)
        urllib.request.urlopen(req, timeout=30).read()
    doc.get("answers", {}).pop(key, None)
    save_answers(doc)
    print(f"tree notes: answer on {key} taken off")
    return 0


def push_answers(doc=None):
    """Push every answer Supabase does not have yet. Returns how many landed."""
    if not KEY:
        return 0
    doc = load_answers() if doc is None else doc
    landed = 0
    for k, a in doc.get("answers", {}).items():
        if a.get("pushed"):
            continue
        code, tree_id = k.split("|", 1)
        uid = people.uid(code)
        if not uid:
            continue
        try:
            got = supa(f"/rest/v1/tree_notes?select=id&user_id=eq.{uid}&tree_id=eq.{urllib.parse.quote(tree_id)}")
            if not got or not got[0].get("id"):
                continue
            h = {"apikey": KEY, "Authorization": "Bearer " + KEY, "Content-Type": "application/json",
                 "Prefer": "resolution=merge-duplicates,return=minimal"}
            body = json.dumps({"note_id": got[0]["id"], "body": a["text"],
                               "answered_at": a["on"] + "T12:00:00Z"}).encode()
            req = urllib.request.Request(SUPA + "/rest/v1/note_answers?on_conflict=note_id",
                                         data=body, method="POST", headers=h)
            urllib.request.urlopen(req, timeout=30).read()
        except Exception:  # noqa: BLE001  the table or the column is not there yet
            continue
        a["pushed"] = True
        landed += 1
    if landed:
        save_answers(doc)
    return landed


def count():
    r = rows()
    live = [x for x in r if not x.get("hidden")]
    print(f"{len(live)} visitor note(s) live, {len(r) - len(live)} taken down")
    return 0


def noted():
    """Write data/tree-notes-live.json: the trees a reader wrote a note on that
    is up (not hidden), our own accounts left out. Tree ids only, never who or
    what. thin_pages.reader_content() reads it, so a note puts the tree's page
    back in Google like a reader's photograph does (Hidde, 2026-10-25: "laat
    een boom met een notitie van een lezer ook meetellen als lezersinhoud")."""
    import ours
    trees = sorted({r["tree_id"] for r in rows()
                    if not r.get("hidden") and not ours.is_ours(r.get("user_id"))})
    doc = {"note": "Trees with a visible note from a reader, ids only. Written by "
                   "scripts/tree_notes.py --noted; read by thin_pages.reader_content().",
           "trees": trees}
    with open(NOTED, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print(f"tree notes: {len(trees)} tree(s) carry a reader's note")
    return 0


def main():
    global KEY
    if not KEY and "--noted" not in sys.argv[1:]:
        KEY = people.service_key()  # the Mac's env file, as note_checks.py reads it
    if "--noted" in sys.argv[1:] and not KEY:
        print("tree notes: SUPABASE_SERVICE_KEY absent, data/tree-notes-live.json left as it is")
        return 0
    if not KEY:
        print("tree notes: SUPABASE_SERVICE_KEY absent, nothing read")
        return 0
    a = sys.argv[1:]
    if "--new" in a and "--seen" in a:
        print("tree notes: --new and --seen together marks notes nobody read; run them apart")
        return 1
    if "--new" in a:
        return new()
    if "--seen" in a:
        return mark_seen()
    if "--waiting" in a:
        return waiting()
    if "--hide" in a:
        i = a.index("--hide")
        return set_hidden(a[i + 1], a[i + 2], True, a[i + 3] if len(a) > i + 3 else "")
    if "--show" in a:
        i = a.index("--show")
        return set_hidden(a[i + 1], a[i + 2], False)
    if "--move" in a:
        i = a.index("--move")
        return move(a[i + 1], a[i + 2], a[i + 3], a[i + 4] if len(a) > i + 4 else "")
    if "--answer" in a:
        i = a.index("--answer")
        return answer(a[i + 1], a[i + 2], a[i + 3] if len(a) > i + 3 else "")
    if "--unanswer" in a:
        i = a.index("--unanswer")
        return unanswer(a[i + 1], a[i + 2])
    if "--push-answers" in a:
        print(f"tree notes: {push_answers()} answer(s) pushed")
        return 0
    if "--count" in a:
        return count()
    if "--noted" in a:
        return noted()
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
