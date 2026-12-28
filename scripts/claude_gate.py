#!/usr/bin/env python3
"""Is there work for the Claude window of this knock, or would it only re-check?

Hidde, 2026-10-25, after a day of 26 night-run log entries of which 23 said
"nothing shipped" (own supply paused, so the ladder below rung 4 is empty):
"saving tokens is good tbh if we can", on the condition that nothing a reader
sent waits longer. So the knock keeps its two-hour rhythm and every cheap step
(mail, live-first photos, unlinking, outreach batches, page dates, deploy),
and only the Claude window asks first. It starts when:

  - a reader's work waits: an app photograph in the sighting queue, a
    submission sent since the last knock, or a note on a tree nobody has read
    (rungs 1 and 3, which CLAUDE.md wants handled within hours);
  - or this knock falls in a fixed slot, two hours from 00, 06, 12 or 18
    UTC (two slots until 2026-10-29), for outreach mail and everything else on the ladder (rung 2's
    breakage included: a red deploy waits at most until the next slot, and the
    digest names it the same morning).

    python3 scripts/claude_gate.py      # prints the reasons; exit 0 = start, 1 = skip

Any doubt starts the window: an unreadable queue or database is a reason to
look, never a reason to stay quiet. Revert: delete the gate step in
nightly.yml and every knock starts Claude again, as before 2026-10-25.
"""
import datetime
import json
import os
import subprocess
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Four slots since 2026-10-29 (Hidde, "ok", when own supply opened again
# without the photo rule and the two slots left the runs 280 minutes a week):
# 00, 06, 12 and 18 UTC, each two hours wide.
# One slot since 2026-12-07 (Hidde, "Ja, bouw het"): with own research and
# sourcing paused the 06, 12 and 18 slots logged "nothing a run may do" for
# days, and the Mac's night shift (scripts/night_shift.py) now carries the
# digest, the inbox and the Mac-only tests. Research and sourcing code stays;
# the four slots come back by restoring the set below.
# SLOT_HOURS = {0, 1, 6, 7, 12, 13, 18, 19}
SLOT_HOURS = {0, 1}
# OFF SINCE 2026-12-28 (Hidde: "volgens mij kan de nachtrun dan helemaal
# stoppen"). Readers' work is the reader judge's, notes included; press, mail
# and tests are the Mac's; and no trees of our own are added without a press
# appointment, so the window had nothing left (about 20 starts in two days,
# most of them "nothing to ship"). Every cheap step of the knock runs on.
# True brings the slot above back.
AGENT_ON = False
SUPA = "https://caimvxiyrtifilimlkqw.supabase.co"
READER_WORK_STARTS_WINDOW = False


def sighting_queue():
    try:
        q = json.load(open(os.path.join(ROOT, "data", "sighting-queue.json"), encoding="utf-8"))
        return len(q.get("queue") or [])
    except Exception:
        return None


def fresh_submissions():
    """Submissions sent in the last 150 minutes: one knock interval plus room,
    so every new one meets at least one window. Not "without an outcome": a
    worth-it vote never gets one, and that count never reaches zero
    (submissions-processed.json is not kept either; 58 'unprocessed' on
    2026-10-25). Anything a window leaves open, the next slot picks up."""
    key = os.environ.get("SUPABASE_SERVICE_KEY")
    if not key:
        return 0
    since = (datetime.datetime.now(datetime.timezone.utc)
             - datetime.timedelta(minutes=150)).strftime("%Y-%m-%dT%H:%M:%S")
    try:
        req = urllib.request.Request(SUPA + "/rest/v1/submissions?select=id,why&created_at=gte." + since,
                                     headers={"apikey": key, "Authorization": "Bearer " + key})
        with urllib.request.urlopen(req, timeout=30) as r:
            rows = json.load(r)
    except Exception:
        return None
    n = sum(1 for r in rows if not (r.get("why") or "").startswith("vote undone"))
    # Reports and moved pins arrive in tree_reports since step 2 of the split
    # (supabase/tree-reports.sql), never in submissions: count them too, by
    # when they were sent or when their follow-up words came. A 404 (the SQL
    # not pasted yet) counts nothing extra.
    try:
        req = urllib.request.Request(SUPA + "/rest/v1/tree_reports?select=id"
                                     "&or=(created_at.gte.%s,detail_at.gte.%s)" % (since, since),
                                     headers={"apikey": key, "Authorization": "Bearer " + key})
        with urllib.request.urlopen(req, timeout=30) as r:
            n += len(json.load(r))
    except Exception:
        pass
    return n


def unread_notes():
    if not os.environ.get("SUPABASE_SERVICE_KEY"):
        return 0
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "tree_notes.py"), "--waiting"],
                       capture_output=True, text=True)
    try:
        return int(r.stdout.split(":")[1].split()[0])
    except Exception:
        return None


def main():
    if not AGENT_ON:
        print("claude gate: skip, the night agent is off (AGENT_ON, Hidde 2026-12-28); the cheap steps ran")
        return 1
    reasons = []
    hour = datetime.datetime.now(datetime.timezone.utc).hour
    if hour in SLOT_HOURS:
        reasons.append("fixed slot (%02d UTC)" % hour)
    # Readers' photographs, trees, reports and feedback are the reader judge's
    # (reader-judge.yml, within about 15 minutes), so they no longer start a
    # night window: two agents judged the same rows (Hidde, 2026-11-24, "Alleen
    # 1 en 2"). What slips past the judge turns red in reader_backlog.py after
    # 24 hours and is rung-2 work in the next fixed slot. Notes on trees are the
    # judge's too since 2026-12-28 (one plain note started a whole window).
    # READER_WORK_STARTS_WINDOW = True undoes both.
    checks = []
    if READER_WORK_STARTS_WINDOW:
        checks = [("app photograph(s) in the queue", sighting_queue()),
                  ("submission(s) sent since the last knock", fresh_submissions()),
                  ("unread note(s) on trees", unread_notes())]
    for label, n in checks:
        if n is None:
            reasons.append("could not read %s, so looking" % label.split("(s)")[0].strip())
        elif n:
            reasons.append("%d %s" % (n, label))
    if reasons:
        print("claude gate: start (%s)" % "; ".join(reasons))
        return 0
    print("claude gate: skip, no reader work waiting and outside the night slot (%s UTC)" % ", ".join("%02d" % h for h in sorted(SLOT_HOURS)))
    return 1


if __name__ == "__main__":
    sys.exit(main())
