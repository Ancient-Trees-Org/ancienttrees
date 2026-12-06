#!/usr/bin/env python3
"""crash_ledger.py - every crash a person had names the check that catches it again.

data/crash-fixes.json says what happened and how it was answered;
data/crash-replays.json says, per cause, which check in the release check
(scripts/release_check.py) would catch it before the next release, or plainly
that nothing can and what keeps watching instead.

    python3 scripts/crash_ledger.py --check            # exit 1 on a crash without a row
    python3 scripts/crash_ledger.py --checks ios       # the checks the ledger asks of iOS
    python3 scripts/crash_ledger.py --table            # the ledger, for the report

Hidde, 2026-12-06: "een teststraat ... die zorgt dat we niet nog een keer
dezelfde crash fout krijgen". The check is what makes that hold: fixing a crash
without saying how it is caught next time fails the push.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIXES = ROOT / "data" / "crash-fixes.json"
REPLAYS = ROOT / "data" / "crash-replays.json"


def crashes():
    """(platform, signature, build) for every crash in crash-fixes.json."""
    out = []
    for f in json.loads(FIXES.read_text())["fixes"]:
        platform = f.get("platform", "ios")
        builds = f.get("builds") or ([f["build"]] if f.get("build") else ["?"])
        for b in builds:
            out.append((platform, f["signature"], str(b)))
    return out


def ledger():
    return json.loads(REPLAYS.read_text())["causes"]


def covered():
    have = set()
    for c in ledger():
        for s in c["signatures"]:
            for b in s["builds"]:
                have.add((c["platform"], s["signature"], str(b)))
    return have


def problems():
    out = []
    have = covered()
    for crash in crashes():
        if crash not in have:
            out.append("no row in data/crash-replays.json for %s %r on build %s" % crash)
    for c in ledger():
        if not c.get("caught_by") and not c.get("not_reproducible"):
            out.append(f"{c['id']}: names neither a check nor why none can catch it")
    return out


def checks(platform):
    seen = []
    for c in ledger():
        for check in c.get("caught_by", []):
            if check.startswith(platform + ":") and check not in seen:
                seen.append(check)
    return seen


def main():
    if "--checks" in sys.argv:
        for c in checks(sys.argv[sys.argv.index("--checks") + 1]):
            print(c)
        return 0
    if "--table" in sys.argv:
        for c in ledger():
            by = ", ".join(c.get("caught_by", [])) or "nothing"
            gap = "  (gap: " + c["not_reproducible"] + ")" if c.get("not_reproducible") else ""
            print(f"{c['platform']:8} {c['id']:34} {by}{gap}")
        return 0
    bad = problems()
    for p in bad:
        print("crash ledger: " + p)
    if not bad:
        print(f"crash ledger: all {len(crashes())} crashes name how they are caught")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
