#!/usr/bin/env python3
"""Anything a reader sent that has waited too long without a verdict: three
hours for a tree, a day for the rest.

Hidde, 2026-11-17, on whether the reader system is watertight: the one thing
missing was an alarm, so a tree, photo, report or message that slips through
is seen without anybody asking. health.py reads this (a red RUNG 2 line, so
the night run deals with it first and the digest's quality line goes red), and
the digest's "Open for you" names the rows.

Counted, each only when older than MAX_HOURS:
  - verdict stubs in data/judgements.json without a verdict (photos, leads,
    tips without a photograph);
  - readers' leads still `lead` without a hold (scripts/fetch_waiting_photos.py);
  - reports in tree_reports with no outcome;
  - feedback with no ledger row (scripts/feedback.py);
  - readers' notes that doubt a tree, still open in data/note-checks.json
    (scripts/note_checks.py, Hidde 2026-11-29).
And counted AT ONCE, without the day: a photograph marked `lead` with no lead
in data/leads/_sightings.json (lost_leads below), because nobody can judge it.
Items that wait on purpose are not counted: a `needs_hidde` or `doubt` row is
already in front of him.

THE COUNT AGAINST WHAT CAME IN (Hidde, 2026-12-15, "hoe kunnen we in godsnaam
een boom kwijt raken", then "verbeter dit proces"). Every list between a
reader and the judge can lose a row: cop_064 stood as handled for a day. So
the reader judge no longer trusts those lists alone. Every run compares the
trees in the database with the verdicts in the repository (unjudged below):
a tree with no verdict after RETRY_MINUTES wakes the judge again, about once
an hour for its first day, and the judge gets it by name. After TREE_HOURS it
is late: red in health.py and in the digest's quality line.

    python3 scripts/reader_backlog.py             exit 1 when anything is late
    python3 scripts/reader_backlog.py --unjudged  the trees with no verdict yet
    python3 scripts/reader_backlog.py --count     how many of those
    python3 scripts/reader_backlog.py --wake      exit 0 when the judge has to look again
"""
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
MAX_HOURS = 24
TREE_HOURS = 3         # normally judged within minutes (Hidde, 2026-12-15)
RETRY_MINUTES = 45


def _key():
    key = os.environ.get("SUPABASE_SERVICE_KEY")
    if key:
        return key
    import inbox
    return inbox.load_key()


def _cut(now, **age):
    return (now - datetime.timedelta(**age)).strftime("%Y-%m-%dT%H:%M:%S")


def unjudged(now=None, key=None):
    """Every tree a stranger sent over RETRY_MINUTES ago with no verdict anywhere."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    return trees_without_a_verdict(key or _key(), _cut(now, minutes=RETRY_MINUTES))


def wake(rows, now):
    """The judge looks again: in the first twelve minutes of each hour a tree
    has waited (the judge's clock runs every ten), for its first day. After
    that it is a fault for a session, and an agent an hour solves nothing."""
    for _sid, sent, _what in rows:
        try:
            at = datetime.datetime.fromisoformat(sent.replace("Z", "+00:00"))
        except ValueError:
            return True
        minutes = (now - at).total_seconds() / 60 - RETRY_MINUTES
        if minutes < 24 * 60 and minutes % 60 < 12:
            return True
    return False


def late():
    now = datetime.datetime.now(datetime.timezone.utc)
    cut_day = (now - datetime.timedelta(hours=MAX_HOURS)).date().isoformat()
    cut_ts = (now - datetime.timedelta(hours=MAX_HOURS)).strftime("%Y-%m-%dT%H:%M:%S")
    out = []
    try:
        for j in json.load(open(os.path.join(ROOT, "data", "judgements.json")))["judgements"]:
            if not j.get("verdict") and (j.get("seen") or "9999") < cut_day:
                out.append("verdict missing: %s (%s, seen %s)" % (j["id"], j.get("kind"), j.get("seen")))
    except (OSError, ValueError):
        out.append("data/judgements.json unreadable")
    try:
        import fetch_waiting_photos
        for l in fetch_waiting_photos.waiting():
            if (l.get("seen") or "9999") < cut_day:
                out.append("reader lead waiting: %s (seen %s)" % ((l.get("sighting_id") or "?")[:12], l.get("seen")))
    except Exception as e:  # noqa: BLE001
        out.append("leads unreadable (%s)" % str(e)[:60])
    try:
        for sid in lost_leads():
            out.append("reader's tree marked as a lead but its lead is gone: %s" % sid[:12])
    except Exception as e:  # noqa: BLE001
        out.append("lost leads unreadable (%s)" % str(e)[:60])
    try:
        import note_checks
        for k, v in note_checks.late(MAX_HOURS):
            out.append("note doubting a tree, not investigated: %s (%s, flagged %s)"
                       % (v["tree_id"], ",".join(v["kinds"]), v["flagged"][:10]))
    except Exception as e:  # noqa: BLE001
        out.append("note checks unreadable (%s)" % str(e)[:60])
    try:
        import reader_edits
        for k, v in reader_edits.late(MAX_HOURS):
            out.append("reader's edit to their own tree, not taken in: %s (since %s)"
                       % (v["tree"], v["edit_since"][:10]))
    except Exception as e:  # noqa: BLE001
        out.append("reader edits unreadable (%s)" % str(e)[:60])
    key = os.environ.get("SUPABASE_SERVICE_KEY")
    if not key:
        try:
            import inbox
            key = inbox.load_key()
        except Exception:  # noqa: BLE001
            key = None
    if key:
        try:
            import inbox
            import ours
            import tree_reports
            for r in tree_reports.rows(lambda p: inbox.get(p, key)) or []:
                if not r.get("outcome") and not ours.is_ours(r.get("user_id")) and (r.get("created_at") or "9999") < cut_ts:
                    out.append("report open: %s (%s)" % (r.get("id"), r.get("reason") or r.get("kind")))
        except Exception as e:  # noqa: BLE001
            out.append("reports unreadable (%s)" % str(e)[:60])
        try:
            for sid, when, what in trees_without_a_verdict(key, _cut(now, hours=TREE_HOURS)):
                out.append("tree sent %s without a verdict: submission %s (%s)" % (when[:10], sid, what))
        except Exception as e:  # noqa: BLE001
            out.append("tree submissions unreadable (%s)" % str(e)[:60])
        try:
            os.environ["SUPABASE_SERVICE_KEY"] = key
            import feedback
            for r in feedback.unhandled() or []:
                if (r.get("created_at") or "9999") < cut_ts:
                    out.append("feedback without a verdict: %s" % r["id"])
        except Exception as e:  # noqa: BLE001
            out.append("feedback unreadable (%s)" % str(e)[:60])
        # A copyright notice is promised a take-down within a day (terms,
        # /contribute?kind=copyright; Hidde, 2026-12-06), so one older than
        # that is late like a reader's tree, and red in health.py.
        try:
            import copyright_claims
            out.extend(copyright_claims.late(copyright_claims.notices(key), copyright_claims.ledger()))
        except Exception as e:  # noqa: BLE001
            out.append("copyright notices unreadable (%s)" % str(e)[:60])
    return out


def lost_leads(done=None, leads=None):
    """Sighting ids marked `lead` that have no lead (2026-12-14, cop_064)."""
    if done is None:
        with open(os.path.join(ROOT, "data", "sightings-processed.json"), encoding="utf-8") as fh:
            done = json.load(fh).get("done", {})
    if leads is None:
        with open(os.path.join(ROOT, "data", "leads", "_sightings.json"), encoding="utf-8") as fh:
            leads = json.load(fh).get("leads", [])
    have = {str(l.get("sighting_id")).lower() for l in leads}
    return sorted(k for k, v in done.items() if v.get("outcome") == "lead" and k.lower() not in have)


def trees_without_a_verdict(key, cut_ts):
    """Every tree or city a stranger sent before cut_ts that has no verdict
    anywhere, counted from when THEY SENT it (Hidde, 2026-11-17: the stub
    check above counts from the day a stub was written, so a tip of 11-15
    stubbed on 11-17 looked new; 23 trees were late while the alarm said 3).

    A verdict is any of: the row's own outcome; a judgement with a verdict
    under tip:<id>, lead:<sighting> or sight:<sighting>; a lead or a processed
    photograph that is no longer waiting; or a published tree whose
    found_by_reader names the sighting or tip-<id>."""
    import glob
    import inbox
    import ours
    rows = inbox.get("/rest/v1/submissions?select=id,created_at,kind,tree,city,outcome,user_id"
                     "&kind=in.(tree,city)&outcome=is.null&created_at=lt.%s&order=created_at.asc" % cut_ts, key) or []
    verdicts = set()
    try:
        for j in json.load(open(os.path.join(ROOT, "data", "judgements.json")))["judgements"]:
            if j.get("verdict"):
                verdicts.add(str(j["id"]).lower())
    except (OSError, ValueError):
        pass
    decided = set()
    try:
        for l in json.load(open(os.path.join(ROOT, "data", "leads", "_sightings.json")))["leads"]:
            if l.get("status") != "lead" or l.get("hold"):
                decided.add((l.get("sighting_id") or "").lower())
    except (OSError, ValueError):
        pass
    try:
        for k, v in json.load(open(os.path.join(ROOT, "data", "sightings-processed.json")))["done"].items():
            if v.get("outcome") not in ("lead", None):
                decided.add(k.lower())
    except (OSError, ValueError):
        pass
    for f in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        try:
            for t in json.load(open(f, encoding="utf-8")).get("trees") or []:
                fbr = t.get("found_by_reader") or {}
                if fbr.get("sighting_id"):
                    decided.add(str(fbr["sighting_id"]).lower())
        except (OSError, ValueError):
            continue
    out = []
    for r in rows:
        if ours.is_ours(r.get("user_id")):
            continue
        sid = str(r["id"])
        tree = (r.get("tree") or "").strip().lower()
        keys = {"tip:" + sid, "lead:" + tree, "sight:" + tree, sid}
        if keys & verdicts or tree in decided or ("tip-" + sid) in decided:
            continue
        out.append((sid, r.get("created_at") or "", (r.get("city") or r.get("tree") or "")[:40]))
    return out


def main():
    if {"--unjudged", "--count", "--wake"} & set(sys.argv):
        now = datetime.datetime.now(datetime.timezone.utc)
        rows = unjudged(now)
        if "--count" in sys.argv:
            print(len(rows))
            return 0
        print("reader backlog: %d tree(s) sent over %d minutes ago have no verdict" % (len(rows), RETRY_MINUTES))
        for sid, when, what in rows:
            print("  submission %s, sent %s (%s)" % (sid, when[:16], what))
        return 0 if "--wake" not in sys.argv or wake(rows, now) else 1
    rows = late()
    limits = "%dh for a tree, %dh for the rest" % (TREE_HOURS, MAX_HOURS)
    if not rows:
        print("reader backlog: nothing a reader sent waits too long (%s)" % limits)
        return 0
    print("reader backlog: %d item(s) waited too long (%s)" % (len(rows), limits))
    for r in rows:
        print("  " + r)
    return 1


if __name__ == "__main__":
    sys.exit(main())
