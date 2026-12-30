#!/usr/bin/env python3
"""What people answered to the Ancient Trees Plus question.

    python3 scripts/plus_answers.py          the ranking, every idea word for word,
                                             and how many asked to be told

The question sits under the ambassador on every city page (web,
site/src/components/PlusAsk.astro) and in the app's city sheet and Settings
(Screens/PlusAsk.swift). Hidde, 2026-11-04. Tables: supabase/plus-answers.sql.
Read with the service key (SUPABASE_SERVICE_KEY, or
~/.ancienttrees-supabase.env, as inbox.py).

HOW TO READ IT (the rules agreed before it went live, 2026-11-04):
  - It is a RANKING, not a rate. Only people who opened the question answer,
    so nothing here is a share of all visitors.
  - "Tell me" is the number that counts: a raised hand, not an opinion.
  - The options were shuffled per person; the position each winner was shown
    in is printed so a first-place bias can be seen.
  - The ideas are printed whole, never summed up (Hidde, 2026-10-25).
  - Decide before it runs what each outcome means; it ends at 100 answers or
    six weeks, whichever comes first.

PRIVACY: plus_answers holds no account, session or IP. plus_waitlist holds
account ids only; this prints their count, never who.
"""
import collections
import json
import os
import sys
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ours  # noqa: E402
from inbox import SUPA, load_key  # noqa: E402

LABELS = {
    "walks": "Recommended tree walks for a city trip",
    "offline": "Download offline maps",
    "season": "Seasonal alerts when trees are at their best",
    "log": "A richer log of every tree you've collected",
    "other": "Something else",
    "none": "None of these",
}


def get(key, path):
    import supa_page  # a table read pages past Supabase's 1,000 cap (2026-11-30)
    if supa_page.wants_paging(path):
        first = {}

        def one(p):
            rows, total = get(key, p)
            first.setdefault("total", total)
            return rows
        rows = supa_page.read_all(one, path)
        return rows, first.get("total", str(len(rows)))
    req = urllib.request.Request(SUPA + path, headers={"apikey": key, "Authorization": "Bearer " + key,
                                                       "Prefer": "count=exact"})
    with urllib.request.urlopen(req, timeout=30) as r:
        total = r.headers.get("Content-Range", "*/0").split("/")[-1]
        return json.load(r), total


def not_counted():
    """Rows that are our own tests, by created_at (Hidde, 2026-11-09), and under
    "robots" the ones Google Play's pre-launch robots wrote (2026-12-07). They stay
    in the database and leave every count here and in the digest."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "plus-answers-not-counted.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def robot_rows(rows, robot_times):
    """created_at of the app rows Google Play's pre-launch robots wrote: the row
    lands within ROBOT_SECONDS after the robot's own plus-answer event in PostHog
    (Hidde, 2026-12-07; daily_digest.PLAY_ROBOTS says who they are). The table
    holds no install id, so the time is the only link."""
    import datetime

    def sec(s):
        return datetime.datetime.strptime(str(s)[:19], "%Y-%m-%dT%H:%M:%S")
    ts = [sec(t) for t in robot_times]
    out = set()
    for r in rows:
        if r.get("surface") != "app" or not r.get("created_at"):
            continue
        c = sec(r["created_at"])
        if any(0 <= (c - t).total_seconds() <= ROBOT_SECONDS for t in ts):
            out.add(r["created_at"])
    return out


ROBOT_SECONDS = 10


def counted_answers(rows, robot_times=None):
    skip = set(not_counted()["answers"]) | set(not_counted().get("robots") or [])
    if robot_times is None:
        try:
            import daily_digest
            robot_times = daily_digest._ph_play_robot_times("plus-answer")
        except Exception:
            robot_times = []
    skip |= robot_rows(rows, robot_times)
    return [r for r in rows if r.get("created_at") not in skip
            and not ours.is_robot_words(r.get("idea"), r.get("other_text"))]


def waitlist_count(key):
    skip = set(not_counted()["waitlist"])
    rows, _ = get(key, "/rest/v1/plus_waitlist?select=created_at")
    return sum(1 for r in rows if r.get("created_at") not in skip)


def main():
    key = load_key()
    if not key:
        print("No service key (SUPABASE_SERVICE_KEY or ~/.ancienttrees-supabase.env).")
        return 1
    try:
        cols = "created_at,surface,lang,city,opened_from,choices,idea,shown_order"
        try:
            # other_text arrived 2026-11-05 ("Something else"); a table not yet
            # upgraded reads without it.
            rows, _ = get(key, f"/rest/v1/plus_answers?select={cols},other_text&order=created_at.asc")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise
            print("(other_text column missing: paste supabase/plus-answers.sql again)\n")
            rows, _ = get(key, f"/rest/v1/plus_answers?select={cols}&order=created_at.asc")
        listed = waitlist_count(key)
        rows = counted_answers(rows)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print("The plus tables are not there yet: paste supabase/plus-answers.sql into the Supabase SQL editor.")
            return 0
        raise
    answered = [r for r in rows if r.get("choices")]
    print(f"Plus question: {len(answered)} answers, {listed} asked to be told when it is here.\n")
    if not answered:
        return 0
    # Up to two per person (2026-11-05), so a column can add up to more than
    # the number of people; "Picked by" is people, not a share of the votes.
    count = collections.Counter(c for r in answered for c in r["choices"])
    first = collections.Counter()
    for r in answered:
        order = (r.get("shown_order") or "").split(",")
        if order and order[0] in r["choices"]:
            first[order[0]] += 1
    print("| Choice | Picked by | Of which it was shown first |")
    print("|---|---:|---:|")
    for k, n in count.most_common():
        print(f"| {LABELS.get(k, k)} | {n} | {first.get(k, 0)} |")
    by = collections.Counter(f"{r['surface']} / {r.get('opened_from') or '?'}" for r in answered)
    print("\nWhere it was opened: " + ", ".join(f"{k} {n}" for k, n in by.most_common()))
    ideas = [r for r in rows if (r.get("idea") or "").strip()]
    if ideas:
        print("\nTheir own words (the open question, word for word):\n")
        for r in ideas:
            print(f"- {r['created_at'][:10]} {r['surface']} {r.get('city') or ''} ({r.get('lang')}): {r['idea'].strip()}")
    others = [r for r in rows if (r.get("other_text") or "").strip()]
    if others:
        print("\nSomething else, word for word:\n")
        for r in others:
            print(f"- {r['created_at'][:10]} {r['surface']} {r.get('city') or ''} ({r.get('lang')}): {r['other_text'].strip()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
