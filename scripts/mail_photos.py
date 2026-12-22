"""Every photograph people mail us gets an outcome, written down per file.

Hidde, 2026-12-11: "volgens mij hebben we dit nu al meerdere keren besproken en
kom ik er toch achter dat je foto's vergeet". The Union Ridge trustee sent six
photographs; four went live, IMG_1287 sat on disk unplaced and nobody noticed,
because "done" was judged per mail thread (we answered him) and never per file.
The audit that day found six more like it from three other senders (Cammo ash,
the Barcelona plane), saved in October and November and never placed.

So the unit is the FILE, not the thread. Every file under out/mail-photos/
(written by outreach_inbox.py --read, which since this day saves every
person's attachments) and every photo link a mail carried (Google Drive,
iCloud, Dropbox, WeTransfer, Google Photos; out/mail-photos/_links.jsonl) gets
one row in data/mail-photos.json:

    live      on a tree page:        --set <file|url> live <city>/<tree_id>
    declined  decided against, why:  --set <file|url> declined "why"
    waiting   needs an answer first: --set <file|url> waiting "what we asked"

Rows are keyed by a hash of the file's bytes (or the url), never a path or a
name: out/ holds the sender's address in its folder names and the repo is
public. Exact duplicates share one hash, so one row covers every copy.

late() is what health.py and brief.py read: a file or link over MAX_HOURS
with no row, and a `waiting` row over WAITING_DAYS (an answer we asked for and
never chased). Only where out/mail-photos exists (the Mac); CI has no mail.

    python3 scripts/mail_photos.py --open          what has no outcome yet
    python3 scripts/mail_photos.py --check         exit 1 when something is late
    python3 scripts/mail_photos.py --set <file|url|hash> live|declined|waiting <tree or why>
"""
import datetime
import hashlib
import json
import os
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOLDER = ROOT / "out" / "mail-photos"
LINKS = FOLDER / "_links.jsonl"
LEDGER = ROOT / "data" / "mail-photos.json"
MAX_HOURS = 24
WAITING_DAYS = 14
OUTCOMES = ("live", "declined", "waiting")
LINK_HOSTS = ("drive.google.com", "docs.google.com/uc", "photos.app.goo.gl", "photos.google.com",
              "icloud.com/photos", "share.icloud.com", "dropbox.com", "wetransfer.com", "we.tl/",
              "flickr.com", "onedrive.live.com", "1drv.ms")


def key_of_bytes(data):
    return hashlib.sha256(data).hexdigest()[:16]


def key_of_url(url):
    return "url-" + hashlib.sha256(url.strip().encode()).hexdigest()[:16]


def load(path=None):
    p = pathlib.Path(path or LEDGER)
    if not p.exists():
        return {"items": {}}
    return json.loads(p.read_text(encoding="utf-8"))


def save(ledger, path=None):
    p = pathlib.Path(path or LEDGER)
    p.write_text(json.dumps(ledger, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    import digest_state  # the digest page hides and rebuilds itself (2026-12-22)
    digest_state.changed("a mailed photo settled", p)


def kind_of(data):
    head = data[:16]
    if head.startswith(b"\xff\xd8"):
        return "jpeg"
    if head.startswith(b"\x89PNG"):
        return "png"
    if b"ftypheic" in data[:32] or b"ftypmif1" in data[:32]:
        return "heic"
    if head.startswith(b"%PDF"):
        return "pdf"
    if head.lstrip().lower().startswith((b"<!doctype html", b"<html")):
        return "locked-link-page"  # a share link that answered with a sign-in page
    return "other"


def received(folder=None):
    """{key: {"paths": [...], "kind": .., "age_h": ..}} for every file and link received."""
    folder = pathlib.Path(folder or FOLDER)
    seen = {}
    if not folder.exists():
        return seen
    now = time.time()
    for f in sorted(folder.rglob("*")):
        if not f.is_file() or f.name.startswith(".") or f.name == LINKS.name:
            continue
        data = f.read_bytes()
        k = key_of_bytes(data)
        row = seen.setdefault(k, {"paths": [], "kind": kind_of(data), "age_h": 0.0})
        row["paths"].append(str(f.relative_to(folder)))
        row["age_h"] = max(row["age_h"], (now - f.stat().st_mtime) / 3600)
    links = folder / LINKS.name
    if links.exists():
        for line in links.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            k = key_of_url(r["url"])
            age = 0.0
            try:
                age = (now - datetime.datetime.fromisoformat(r["seen"]).timestamp()) / 3600
            except Exception:
                pass
            row = seen.setdefault(k, {"paths": [], "kind": "link", "age_h": age})
            row["paths"].append(r["url"])
            row["from"] = r.get("folder")
    return seen


def open_items(folder=None, ledger_path=None):
    """Received things with no outcome, and `waiting` rows nobody chased, newest last."""
    ledger = load(ledger_path)["items"]
    out = []
    for k, r in received(folder).items():
        row = ledger.get(k)
        if not row:
            out.append((k, r, "no outcome"))
        elif row["outcome"] == "waiting":
            try:
                days = (datetime.date.today() - datetime.date.fromisoformat(row["date"])).days
            except Exception:
                days = 0
            if days > WAITING_DAYS:
                out.append((k, r, f"waiting {days} days: {row.get('why', '')}"))
    return sorted(out, key=lambda x: -x[1]["age_h"])


def late(folder=None, ledger_path=None):
    """One line per late item, for health.py and brief.py."""
    lines = []
    for k, r, why in open_items(folder, ledger_path):
        if why == "no outcome" and r["age_h"] < MAX_HOURS:
            continue
        lines.append(f"{r['paths'][0]} ({r['kind']}, {why})")
    return lines


def resolve(arg, folder=None):
    """A path under out/mail-photos, a url, or a key, to the ledger key."""
    folder = pathlib.Path(folder or FOLDER)
    if arg.startswith("http"):
        return key_of_url(arg)
    for p in (pathlib.Path(arg), folder / arg, ROOT / arg):
        if p.is_file():
            return key_of_bytes(p.read_bytes())
    return arg


def set_outcome(arg, outcome, what, ledger_path=None, folder=None, today=None):
    if outcome not in OUTCOMES:
        raise SystemExit(f"outcome must be one of {OUTCOMES}")
    if not what.strip():
        raise SystemExit("say where it went (city/tree_id) or why")
    if outcome == "live" and "/" not in what:
        raise SystemExit("live needs <city>/<tree_id>")
    ledger = load(ledger_path)
    k = resolve(arg, folder)
    row = {"outcome": outcome, "date": today or datetime.date.today().isoformat()}
    row["tree" if outcome == "live" else "why"] = what
    ledger["items"][k] = row
    save(ledger, ledger_path)
    return k


def main():
    a = sys.argv[1:]
    if "--set" in a:
        i = a.index("--set")
        k = set_outcome(a[i + 1], a[i + 2], " ".join(a[i + 3:]))
        print("recorded", k)
        return 0
    items = open_items()
    if "--check" in a:
        bad = late()
        for l in bad:
            print("LATE", l)
        print(f"{len(bad)} mailed photo(s) or link(s) late" if bad else "every mailed photo has an outcome")
        return 1 if bad else 0
    if not items:
        print("every mailed photo and link has an outcome")
        return 0
    for k, r, why in items:
        print(f"{k}  {r['kind']:16s} {r['age_h']:6.0f}h  {why}")
        for p in r["paths"]:
            print("      ", p)
    print(f"\n{len(items)} open. Record each: python3 scripts/mail_photos.py --set <file|url> "
          "live <city>/<id> | declined \"why\" | waiting \"what we asked\"")
    return 0


if __name__ == "__main__":
    sys.exit(main())
