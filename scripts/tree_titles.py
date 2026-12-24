"""Tree titles in the app's languages (Hidde, 2026-12-14: "Ja, vertaal ze"; "en in het vervolg maak je meerdere titels aan").

Our titles are descriptions we wrote in English ("The Oak of Baarn"), not names, so a Dutch phone should
read "De eik van Baarn". Place names and a tree's own established name stay as they are (Hidde: "steden
etc ga je niet vertalen"). The titles live in data/tree-titles.json, keyed by tree id, each with the
English title it was made from: when the English changes, the old translations stop being served
(site/src/lib/tree-titles.ts) and the tree shows up again under --todo. Until a title exists the phone's
own translator handles it, as before.

  python3 scripts/tree_titles.py --seed            fill from our own translation overlays (data/i18n/<lang>/)
  python3 scripts/tree_titles.py --todo [--out F]  what is missing or stale, per language (writes a brief)
  python3 scripts/tree_titles.py --apply F.json    merge {"<lang>": {"<id>": "title"}} into the file
  python3 scripts/tree_titles.py --status          counts per language
"""
import argparse
import glob
import json
import os

LANGS = ["nl", "de", "fr", "es", "it", "pt", "ja", "ko"]
PATH = "data/tree-titles.json"


def trees():
    out = {}
    for f in sorted(glob.glob("data/cities/*.json")):
        d = json.load(open(f, encoding="utf-8"))
        for t in d.get("trees", []):
            if t.get("id") and t.get("name"):
                out[t["id"]] = {"name": t["name"], "city": d.get("city") or d.get("name") or os.path.basename(f)[:-5],
                                "country": d.get("country", ""), "species": t.get("species", "")}
    return out


def load():
    return json.load(open(PATH, encoding="utf-8")) if os.path.exists(PATH) else {}


def save(d):
    d = {k: d[k] for k in sorted(d)}
    open(PATH, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=0, sort_keys=False) + "\n")


def entry(d, tid, en):
    e = d.get(tid)
    if not e or e.get("en") != en:
        e = {"en": en}
        d[tid] = e
    return e


def seed():
    live, d, n = trees(), load(), 0
    for lang in LANGS:
        for f in glob.glob("data/i18n/%s/*.json" % lang):
            for tid, t in (json.load(open(f, encoding="utf-8")).get("trees") or {}).items():
                if tid in live and isinstance(t, dict) and t.get("name") and t["name"] != live[tid]["name"]:
                    e = entry(d, tid, live[tid]["name"])
                    if lang not in e:
                        e[lang] = t["name"]
                        n += 1
    save(d)
    print("seeded %d titles from our own translations" % n)


def todo(out):
    live, d = trees(), load()
    missing = {lang: [] for lang in LANGS}
    for tid, t in live.items():
        e = d.get(tid) if d.get(tid, {}).get("en") == t["name"] else {}
        for lang in LANGS:
            if lang not in (e or {}):
                missing[lang].append({"id": tid, "en": t["name"], "city": t["city"], "country": t["country"], "species": t["species"]})
    for lang in LANGS:
        print("%s: %d to translate" % (lang, len(missing[lang])))
    if out:
        json.dump(missing, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def apply(path):
    live, d, n = trees(), load(), 0
    new = json.load(open(path, encoding="utf-8"))
    for lang, rows in new.items():
        if lang not in LANGS:
            continue
        for tid, title in rows.items():
            if tid in live and isinstance(title, str) and title.strip() and "—" not in title:
                entry(d, tid, live[tid]["name"])[lang] = title.strip()
                n += 1
    save(d)
    print("applied %d titles" % n)


MAX_MISSING = 15  # health.py rings above this: a day's new trees fit under it, a forgotten step does not


def missing():
    """Live trees without a current title in at least one language."""
    live, d = trees(), load()
    return [tid for tid, t in live.items()
            if d.get(tid, {}).get("en") != t["name"] or any(l not in d[tid] for l in LANGS)]


def status():
    live, d = trees(), load()
    for lang in LANGS:
        have = sum(1 for tid, t in live.items() if d.get(tid, {}).get("en") == t["name"] and lang in d[tid])
        print("%s: %d of %d" % (lang, have, len(live)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--todo", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--apply")
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    if a.seed:
        seed()
    elif a.todo:
        todo(a.out)
    elif a.apply:
        apply(a.apply)
    else:
        status()
