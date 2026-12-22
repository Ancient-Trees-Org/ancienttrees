#!/usr/bin/env python3
"""Which trees many people opened in the app in the last thirty days.

For one thing: "... is popular" in a notification must be true (push_trees.py,
Hidde, 2026-12-18: "actualiteit faken?", never). A count per tree of people,
ours left out, only where at least fifteen opened it, so no line says anything
about a person. Never used to choose a tree for somebody by what they looked at.
Nightly from data-digest.yml into data/tree-popular.json; without the key, or
with an answer that is suspiciously short, the last one stays.

    python3 scripts/tree_popular.py          # needs POSTHOG_READ_KEY
"""
import datetime
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import daily_digest as dd  # noqa: E402
import posthog  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "tree-popular.json"
LEAST = 15


def main():
    key = posthog.read_key()
    if not key:
        print("tree_popular: no key, the last count stays")
        return 0
    project, _ = dd._ph_project(key)
    ours = dd._ph_ours()[0]
    rows = dd._posthog(
        "SELECT properties.tree, count(distinct person_id) n FROM events WHERE event='tree_opened' "
        "AND timestamp > now() - INTERVAL 30 DAY %s GROUP BY 1 HAVING n >= %d ORDER BY n DESC LIMIT 5000"
        % ("AND " + ours if ours else "", LEAST), key, project)
    got = {r[0]: int(r[1]) for r in rows or [] if r[0]}
    if len(got) < 20:
        print("tree_popular: only %d trees, the last count stays" % len(got))
        return 0
    OUT.write_text(json.dumps({
        "_note": "People who opened each tree in the app in thirty days, 15 or more, counts only. scripts/tree_popular.py",
        "day": datetime.date.today().isoformat(), "trees": dict(sorted(got.items()))}, indent=1) + "\n", encoding="utf-8")
    print("tree_popular: %d trees" % len(got))
    return 0


if __name__ == "__main__":
    sys.exit(main())
