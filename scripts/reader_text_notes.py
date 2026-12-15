#!/usr/bin/env python3
"""What a reader wrote about the tree they sent becomes their note on its page.

Hidde, 2026-11-15, after finding no reader's words under "From people who
stood here" on the trees readers had sent that day: "Ja, bouw het", and
"maar zeg dus ook dat het openbaar wordt". The convention (CONVENTIONS.md,
"The words somebody types with a photograph"): on Google Maps, komoot,
AllTrails and iNaturalist the words typed with a photo are public on the place,
under the person's name. Ours kept them in a field only we read.

What this does, at each knock: for every published tree a reader found
(`found_by_reader`), it takes the words that reader typed when sending it and
writes them as THEIR note on that tree (supabase/tree-notes.sql: one note per
person per tree, the name shown only when their profile is public, else
"A visitor"). A note they already wrote is never touched (ignore-duplicates on
the primary key), so this only fills an empty slot.

ONLY WORDS TYPED UNDER A FIELD THAT SAID SO. People who wrote before the field
told them it would show on the page wrote to us, not to the next visitor, so
this script leaves them alone. Once, on 2026-12-15, the sentences of theirs that
already stood quoted on our pages were placed by hand as their notes (Hidde:
"ja met naam is wel veel waardevoller"); words never shown stay private. The
cut-off per surface is below:
  WEB_SINCE  the deploy that put "Shows on the tree's page" under the website
             form's "Why is it remarkable?" (site/src/pages/contribute.astro).
  the apps   NOT A DATE, THE BUILD THEY TYPED IN (2026-12-15). Half the
             iPhones still send from 1.0.4, weeks after 1.0.5 carried the line,
             so a date would publish words typed under a field that promised
             nothing. Every recorded tree reaches PostHog with its account and
             build (event sighting_recorded); says_so() reads that build.
             No such event, no note: silence is not a yes.
Our own accounts (scripts/ours.py) are left out. A text that is only a link is
left out: it is a pointer for us, not a word for a visitor.

    python3 scripts/reader_text_notes.py            dry run: prints what it would write
    python3 scripts/reader_text_notes.py --write    writes (needs SUPABASE_SERVICE_KEY)

Record: data/reader-text-notes.json, (code, tree_id) -> date. Codes, never ids,
and never the words (they live in Supabase).
"""
import datetime
import glob
import json
import os
import re
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import people  # noqa: E402
import ours  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUPA = "https://caimvxiyrtifilimlkqw.supabase.co"
KEY = os.environ.get("SUPABASE_SERVICE_KEY")
RECORD = os.path.join(ROOT, "data", "reader-text-notes.json")

WEB_SINCE = "2026-11-15T19:00:00+00:00"
# The first builds whose field says the words show on the tree's page: iPhone
# 1.0.5 (commit 7856828e5), Android versionCode 2 (commit 934439f5a).
IOS_SAYS_SO = (1, 0, 5)
ANDROID_SAYS_SO = 2
# The same send, seen by two clocks: the submission row and the app's event.
SAME_SEND = 600

ONLY_A_LINK = re.compile(r"^\s*(https?://)?[\w.-]+\.[a-z]{2,}(/\S*)?\s*$", re.I)


def eligible(text, sent_at, since):
    """The rule, pure: words typed after the field said they show, and more
    than a link. Returns the body to write, or None."""
    if not since or not sent_at or not text:
        return None
    if sent_at[:19] < since[:19]:
        return None
    body = text.strip()
    if not body or ONLY_A_LINK.match(body):
        return None
    return body[:1000]


def says_so(version, build_number, os_name):
    """Did the app that sent this show "Shows on the tree's page"?"""
    if str(os_name or "").lower().startswith("android"):
        return str(build_number or "").isdigit() and int(build_number) >= ANDROID_SAYS_SO
    try:
        return tuple(int(x) for x in str(version).split(".")) >= IOS_SAYS_SO
    except ValueError:
        return False


def app_sends():
    """{account: [(unix time, said so)]} for every tree sent from an app, or
    {} when PostHog cannot be read: then nothing from the apps is written."""
    import daily_digest as dd
    import posthog
    key = posthog.read_key()
    if not key:
        return {}
    out = {}
    try:
        project, why = dd._ph_project(key)
        if not project:
            raise RuntimeError(why)
        rows = dd._posthog(
            "select lower(toString(properties.account)), toUnixTimestamp(timestamp), properties.app_version, "
            "properties.build_number, properties.os from events where event = 'sighting_recorded' "
            "and timestamp > '2026-11-15' and properties.account is not null order by timestamp limit 20000", key, project)
    except Exception as e:
        print("reader_text_notes: PostHog not read (%s), no app words this time" % str(e)[:80])
        return {}
    for acc, ts, version, build, os_name in rows or []:
        out.setdefault(acc, []).append((int(ts), says_so(version, build, os_name)))
    return out


def app_said_so(sends, user_id, sent_at):
    """The nearest send of this account within SAME_SEND seconds came from a
    build that said so. Two sends equally near that disagree: no."""
    at = datetime.datetime.fromisoformat(sent_at[:19] + "+00:00").timestamp()
    near = sorted((abs(t - at), ok) for t, ok in sends.get(str(user_id).lower(), []) if abs(t - at) <= SAME_SEND)
    return bool(near) and all(ok for d, ok in near if d - near[0][0] <= 5)


def supa(path, method="GET", body=None, prefer="return=minimal"):
    import supa_page  # a table read pages past Supabase's 1,000 cap (2026-11-30)
    if supa_page.wants_paging(path, method) and body is None:
        return supa_page.read_all(lambda p: supa(p, method, body, prefer), path)
    h = {"apikey": KEY, "Authorization": "Bearer " + KEY}
    data = None
    if body is not None:
        h["Content-Type"] = "application/json"
        h["Prefer"] = prefer
        data = json.dumps(body).encode()
    req = urllib.request.Request(SUPA + path, data=data, method=method, headers=h)
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
        return json.loads(raw) if raw else None


def reader_trees():
    """(tree_id, sighting_id or None, tip submission id or None) per reader-found tree."""
    out = []
    for fp in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        try:
            c = json.load(open(fp, encoding="utf-8"))
        except Exception:
            continue
        for t in c.get("trees", []):
            f = t.get("found_by_reader") or {}
            sid = str(f.get("sighting_id") or "")
            if not sid:
                continue
            if sid.startswith("tip-"):
                out.append((t["id"], None, sid[4:]))
            else:
                out.append((t["id"], sid, None))
    return out


def candidates():
    found = []
    sends = app_sends()
    sighted, sent = {}, {}
    if sends:
        sighted = {r["id"].lower(): r for r in supa("/rest/v1/sightings?select=id,user_id,note") or []}
        # When it was sent stands on the submission row, not on the sighting.
        for r in supa("/rest/v1/submissions?kind=eq.tree&select=tree,created_at&order=id") or []:
            sent.setdefault(str(r.get("tree") or "").lower(), r["created_at"])
    for tree_id, sid, tip in reader_trees():
        row = sighted.get(sid.lower()) if sid else None
        if row and sid.lower() in sent:
            # Any words, whenever typed: the build decides, not a date.
            body = eligible(row.get("note"), "9999", "0000")
            if body and app_said_so(sends, row["user_id"], sent[sid.lower()]):
                found.append((tree_id, row["user_id"], body, sent[sid.lower()]))
        if tip and WEB_SINCE:
            rows = supa(f"/rest/v1/submissions?id=eq.{tip}&select=user_id,why,created_at") or []
            for r in rows:
                body = eligible(r.get("why"), r.get("created_at"), WEB_SINCE)
                if body and r.get("user_id"):
                    found.append((tree_id, r["user_id"], body, r["created_at"]))
    return [f for f in found if not ours.is_ours(f[1])]


def follow(sid):
    """The reader edited what they wrote about a tree they added (Edit tree,
    Hidde 2026-11-30): their note on that tree follows, since the field they
    typed in says it shows on the tree's page. Only their own note on the tree
    their sighting became; empty text leaves the note as it is."""
    tree_id = next((t for t, s, _ in reader_trees() if s and s.lower() == sid.lower()), None)
    rows = supa(f"/rest/v1/sightings?id=eq.{sid}&select=user_id,note") or []
    if not tree_id or not rows or not (rows[0].get("note") or "").strip():
        print("reader_text_notes: nothing to follow for %s" % sid)
        return 0
    uid, body = rows[0]["user_id"], rows[0]["note"].strip()[:1000]
    supa("/rest/v1/tree_notes?on_conflict=user_id,tree_id", "POST",
         {"user_id": uid, "tree_id": tree_id, "body": body},
         prefer="resolution=merge-duplicates,return=minimal")
    print("reader_text_notes: note on %s follows the reader's edit" % tree_id)
    return 0


def main(argv):
    if not KEY:
        print("reader_text_notes: no SUPABASE_SERVICE_KEY, nothing done")
        return 0
    if argv[:1] == ["--follow"] and len(argv) > 1:
        return follow(argv[1])
    write = "--write" in argv
    try:
        rec = json.load(open(RECORD, encoding="utf-8"))
    except Exception:
        rec = {"_note": "Readers' own words written as their note on the tree they sent: "
                        "(code|tree_id) -> date. Codes, never ids; the words stay in Supabase.",
               "written": {}}
    n = 0
    for tree_id, uid, body, sent_at in candidates():
        key = f"{people.ref(uid)}|{tree_id}"
        if key in rec["written"] or tree_id in rec.get("left", {}):
            continue
        if not write:
            print(f"  would write {key}: {body[:80]}")
            continue
        supa("/rest/v1/tree_notes?on_conflict=user_id,tree_id", "POST",
             # Dated the day they sent it, not the day we placed it (2026-12-15).
             {"user_id": uid, "tree_id": tree_id, "body": body, "created_at": sent_at},
             prefer="resolution=ignore-duplicates,return=minimal")
        rec["written"][key] = datetime.date.today().isoformat()
        n += 1
    if write:
        with open(RECORD, "w", encoding="utf-8") as fh:
            json.dump(rec, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
    print(f"reader_text_notes: {n} written" if write else "reader_text_notes: dry run")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
