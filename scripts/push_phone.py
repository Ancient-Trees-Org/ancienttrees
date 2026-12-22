#!/usr/bin/env python3
"""Show one person's tree notifications on a phone in your hand (Hidde, 2026-12-22:
"zullen we m eerst gaan testen op mijn telefoon").

The words, photographs and links are the sender's own (push_trees.pick(), push_send.message());
the phone makes them itself, twenty seconds apart, in a DEBUG build (Push.swift, PUSH_SERIES).
Nothing goes through Apple, our server or the database, so this does not test delivery.
What is new on the map is made up here: the real list needs the service key.

    python3 scripts/push_phone.py                         print the series
    python3 scripts/push_phone.py --sim <udid>            start it on a simulator
    python3 scripts/push_phone.py --phone <identifier> [--here]    start it on an iPhone (devicectl)
"""
import argparse
import datetime
import json
import os
import random
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import push_send as P  # noqa: E402
import push_trees as T  # noqa: E402

APP = "app.ancienttrees.AncientTrees"


def series(at, start, most=8):
    """The first messages somebody at this place would get, a due date apart."""
    cat, names = T.trees(), P.titles()
    ids, told, out, now = sorted(i for i, t in cat.items() if t["photo"]), [], [], start
    for n in range(24):
        added = random.Random(n).sample(ids, 60)
        world = {"trees": cat, "new": {i: now - 2 * T.DAY for i in added}, "opens": T.popular()}
        got = T.pick({"place": at, "saved": [], "own": []}, told, now, world)
        if got:
            told.append([got["kind"], got["id"], now.date().isoformat()])
            m = P.message(("nearby", got["kind"], got, None, None, None), "en", names, form="ask")
            if m:
                out.append({k: str(v) for k, v in m.items() if v})
        if len(out) == most:
            break
        now += T.gap(len(told))
    return out


def personal():
    """What other people did, in the sender's words. The people are made up, the trees are ours."""
    names = P.titles()
    tree = {"tree_id": "brn_002", "tree_name": "The Cantonspark Giant Sequoia"}
    items = [("tree", "tree", {}, tree, "/baarn#tree=brn_002"), ("followers", "follower", {"who": "Anna"}, None, None),
             ("reactions", "like", {"who": "Anna"}, tree, None), ("reactions", "likes", {"n": 4}, tree, None),
             ("reactions", "note", {"who": "Anna"}, tree | {"said": "We walked past it this morning, the bark is so soft."}, None),
             ("following", "post", {"who": "Anna"}, tree, None), ("saved", "saw", {"who": "Anna"}, tree, "/baarn#tree=brn_002")]
    return [{k: str(v) for k, v in P.message(i + (None,), "en", names).items() if v} for i in items]


def lives(phone):
    """Where this phone is, rounded to about ten kilometres by the app, or None. Shown nowhere, kept nowhere."""
    try:
        out = subprocess.run(["xcrun", "devicectl", "device", "process", "launch", "--console", "--terminate-existing", "--device", phone,
                              "--environment-variables", '{"PUSH_WHERE": "1"}', APP], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=12).stdout
    except subprocess.TimeoutExpired as e:  # the console stays open as long as the app does
        out = e.stdout or b""
    got = re.search(r"PUSH_WHERE (-?[\d.]+),(-?[\d.]+)", out.decode(errors="replace"))
    return got and (float(got[1]), float(got[2]))


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--at", default="51.5,-0.12", help="lat,lon (default London)")
    a.add_argument("--here", action="store_true", help="with --phone: the place that phone is at")
    a.add_argument("--personal", action="store_true", help="first a follower, likes, a note, your tree on the map")
    a.add_argument("--sim")
    a.add_argument("--phone")
    a = a.parse_args()
    at = lives(a.phone) if a.here else tuple(float(x) for x in a.at.split(","))
    if not at:
        return print("the phone gave no place (locked, or the app may not use its location)") or 1
    rows = (personal() if a.personal else []) + series(at, datetime.datetime.now(datetime.timezone.utc))
    for m in rows:
        print(m["what"], "|", m["title"], "|", m.get("body", ""), "|", m["link"], "| photo" if m.get("image") else "| no photo")
    text = json.dumps(rows, ensure_ascii=False)
    if a.sim:
        return subprocess.run(["xcrun", "simctl", "launch", "--terminate-running-process", a.sim, APP],
                              env=os.environ | {"SIMCTL_CHILD_PUSH_SERIES": text}).returncode
    if a.phone:
        return subprocess.run(["xcrun", "devicectl", "device", "process", "launch", "--terminate-existing", "--device", a.phone,
                               "--environment-variables", json.dumps({"PUSH_SERIES": text}), APP]).returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
