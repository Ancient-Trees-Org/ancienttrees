"""The first tree a visitor is shown: firstPick() in site/src/lib/first-tree-rule.ts
gives the same answers as the two apps (data/first-tree-cases.json, which
FirstTreeTests.swift and FirstTreeTest.kt read too), as TypeScript and as the
plain text the map page ships.

python3 scripts/test_first_tree.py
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JS = """
import fs from "node:fs";
const { firstPick, firstTreeQuality, treeForClock } = await import(process.argv[1]);
const d = JSON.parse(fs.readFileSync(process.argv[2], "utf-8"));
const shipped = new Function("return " + firstPick.toString())();
const trees = Object.keys(d.trees).reverse().map((k) => [k, d.trees[k][0], d.trees[k][1]]);
const rows = Object.fromEntries(Object.keys(d.trees).map((k) => [k, [d.trees[k][2]]]));
const bad = [];
for (const c of d.cases) for (const f of [firstPick, shipped]) {
  const p = f(c.at, d.near, rows, trees);
  if (!p || p.id !== c.tree || Math.abs(p.km - c.km) > 0.02) bad.push([c, p]);
}
if (firstPick([0, 0], 3, {}, trees) !== null) bad.push("a tree nobody judged was picked");
const plain = { ageMin: 0, opened: 0, line: false, top: false, dull: false, visitor: false, open: true };
if (!(firstTreeQuality({ ...plain, ageMin: 400 }) > firstTreeQuality(plain))) bad.push("age does not count");
if (!(firstTreeQuality({ ...plain, open: false }) < firstTreeQuality(plain))) bad.push("a ticket does not count");
const all = [{ id: "a", at: [1, 1], q: 1, code: "NL" }, { id: "b", at: [2, 2], q: 2, code: "NL" }, { id: "c", at: [0, 0], q: 3, code: "BE" }];
if (treeForClock(all, "NL", [0, 0]) !== "b") bad.push("not the country's best");
if (treeForClock(all, "FR", [0, 0]) !== "c") bad.push("no country, not the best near its city");
console.log(JSON.stringify(bad));
"""


def node():
    found = shutil.which("node")
    if found:
        return found
    try:                        # the Mac has no node of its own; playwright brings one
        import playwright
        own = Path(playwright.__file__).parent / "driver" / "node"
        return str(own) if own.exists() else None
    except ImportError:
        return None


def main():
    n = node()
    if not n:
        print("test_first_tree: no node on this machine, not run")
        return 0
    r = subprocess.run([n, "--no-warnings", "--experimental-strip-types", "--input-type=module", "-e", JS,
                        "--", str(ROOT / "site/src/lib/first-tree-rule.ts"), str(ROOT / "data/first-tree-cases.json")],
                       capture_output=True, text=True, timeout=30)
    if r.returncode or r.stdout.strip() != "[]":
        print("test_first_tree FAILED:", (r.stdout + r.stderr).strip()[:1500])
        return 1
    print("test_first_tree: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
