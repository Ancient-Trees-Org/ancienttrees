"""Writes data/first-tree-cases.json: made-up trees, places somebody stands, and
the tree each should be shown first. The sum is worked out here on its own, so
the three copies of it are held to the same answers: Kit/FirstTree.swift
(FirstTreeTests.swift), FirstTree.kt (FirstTreeTest.kt) and firstPick() in
first-tree-rule.ts (scripts/test_first_tree.py). Run it again only when the rule changes.
"""
import json
import math
import random
from pathlib import Path

NEAR = 3.0


def km(a, b):
    f, g = math.radians(a[0]), math.radians(b[0])
    h = math.sin((g - f) / 2) ** 2 + math.cos(f) * math.cos(g) * math.sin(math.radians(b[1] - a[1]) / 2) ** 2
    return 2 * 6371.0 * math.asin(min(1, math.sqrt(h)))


def main():
    r = random.Random(7)
    trees = {f"aaa_{i:03d}": [round(r.uniform(50, 53), 4), round(r.uniform(3, 8), 4), round(r.uniform(0.6, 3.2), 2)]
             for i in range(60)}
    # Two of the same on one spot: the lower id.
    trees["zzz_002"] = trees["zzz_001"] = [-10.0, -170.0, 1.0]
    cases = []
    for p in [[round(r.uniform(49, 54), 4), round(r.uniform(2, 9), 4)] for _ in range(40)] + [[-10.1, 179.0], [69.65, 18.95]]:
        order = sorted(trees, key=lambda i: ((km(p, trees[i]) + NEAR) / trees[i][2], i))
        a, b = ((km(p, trees[i]) + NEAR) / trees[i][2] for i in order[:2])
        if order[0] != "zzz_001" and b - a < 0.01:
            continue        # too close to call across three sine tables
        cases.append({"at": p, "tree": order[0], "km": round(km(p, trees[order[0]]), 2)})
    out = {"near": NEAR, "far": 30, "trees": trees, "cases": cases}
    Path(__file__).resolve().parent.parent.joinpath("data/first-tree-cases.json").write_text(
        json.dumps(out, separators=(",", ":")) + "\n")
    print(len(cases), "cases")


if __name__ == "__main__":
    main()
