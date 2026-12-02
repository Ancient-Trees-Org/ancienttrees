#!/usr/bin/env python3
"""Did a red reader-judge run leave work behind that no later run judged?

The poll in reader-judge.yml asks Supabase whether a reader sent anything
since the last green run. A green run that found nothing waiting also counts
as green, so after a red run (the judge agent could not judge) the work it left
was never looked at again until a reader sent something new. On 2026-12-02 the
agent failed from 02:40 to 05:50 UTC on Claude's weekly limit; the 06:00 run
was green with nothing new since 03:00, and from then on every poll said
"nothing new" while 20 submissions and 15 photographs waited (Hidde, the same
morning: "heeft er nog een reader judge iets gedaan sinds gister?", then "go").

The rule: walk the recent runs newest first, skipping this run and cancelled
ones. A failure met before any run whose "Judge and publish" step succeeded
means the gap is open: exit 0, and the workflow looks (the "Is anything
waiting" step still decides whether an agent starts). A run that judged met
first, or no failure at all, means closed: exit 1. Any error also exits 1, so
the poll behaves exactly as before when this script cannot tell.

    python3 scripts/judge_gap.py --run-id <this run's id>

Needs GH_TOKEN and GITHUB_REPOSITORY (both set in the workflow).
Tests: python3 scripts/test_judge_gap.py
"""
import json
import os
import sys
import urllib.request

WORKFLOW = "reader-judge.yml"
JUDGE_STEP = "Judge and publish"
LOOK_BACK = 30


def gap_open(runs, judged):
    """runs: newest first, dicts with id and conclusion. judged(run_id) says
    whether that run's judge step succeeded. True when a failure comes before
    any run that judged."""
    if not any(r.get("conclusion") == "failure" for r in runs):
        return False
    for r in runs:
        c = r.get("conclusion")
        if c == "failure":
            return True
        if c == "success" and judged(r["id"]):
            return False
    return False


def _get(path):
    req = urllib.request.Request(
        "https://api.github.com" + path,
        headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                 "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def main():
    a = sys.argv[1:]
    me = int(a[a.index("--run-id") + 1]) if "--run-id" in a else None
    repo = os.environ["GITHUB_REPOSITORY"]
    data = _get(f"/repos/{repo}/actions/workflows/{WORKFLOW}/runs"
                f"?status=completed&per_page={LOOK_BACK}")
    runs = [r for r in data.get("workflow_runs", [])
            if r.get("id") != me and r.get("conclusion") in ("success", "failure")]

    def judged(run_id):
        jobs = _get(f"/repos/{repo}/actions/runs/{run_id}/jobs").get("jobs", [])
        return any(s.get("name") == JUDGE_STEP and s.get("conclusion") == "success"
                   for j in jobs for s in j.get("steps", []))

    if gap_open(runs, judged):
        print("judge_gap: a red run left work no later run judged; looking")
        return 0
    print("judge_gap: no gap")
    return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # never decide on an error: the poll stays as it was
        print(f"judge_gap: could not tell ({type(e).__name__}); no gap assumed")
        sys.exit(1)
