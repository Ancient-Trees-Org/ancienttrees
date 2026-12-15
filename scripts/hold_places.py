#!/usr/bin/env python3
"""One faulty place never holds up the whole site.

Hidde, 2026-12-15 ("Ja, bouw dat"), after Akaroa's cover photograph and one
Latin name in Bradford on Avon stopped every deploy of an afternoon while
readers' trees waited behind them.

deploy.yml runs its four gates through this script. A gate that passes changes
nothing. A gate that fails is read line by line: when EVERY line names a place
whose files changed since the version that is live, those places alone go back
to their live version, in this build only, and the gate runs again. The rest
of the site goes out; main keeps the new version, and the next build tries it
again, so a repaired place goes live by itself.

What it never does:
  - let a fault through: a line that names no changed place (code, a page
    script, a count) stops the deploy as before, and so does a gate that still
    fails after the places went back;
  - put back more than MAX_PLACES places: that many is a fault in a script;
  - show anything older than what is live: a place that is already held goes
    back to the version it was held at (the `held-places` artifact).

A place goes back as a whole (its city file and its translations), because its
texts and counts are written for the trees it has. So a good tree in a held
place waits with the faulty one.

    python3 scripts/hold_places.py --gate preflight|i18n|build|qa
    python3 scripts/hold_places.py --status      what the live site holds back

health.py reads --status as rung 2, so a held place is repaired, not forgotten.
Test: scripts/test_hold_places.py (run by qa.py's source checks).
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "out", "held-places.json")
ARTIFACT = "held-places"
MAX_PLACES = 8
ROUNDS = 2          # qa prints the first few of a long list, so look twice
PY = sys.executable
GATES = {
    "preflight": [PY, "scripts/preflight.py"],
    "i18n": [PY, "scripts/i18ncheck.py"],
    "build": ["npx", "astro", "build"],
    "qa": [PY, "scripts/qa.py"],
}
TREE_ID = re.compile(r"\b[a-z]{2,5}_\d{2,4}\b")
ANSI = re.compile(r"\x1b\[[0-9;]*m")


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def gh(*args):
    return subprocess.run(["gh", *args], cwd=ROOT, capture_output=True, text=True,
                          check=True, timeout=90).stdout


def run(cmd, cwd=ROOT):
    """Run it, show it as it comes, and keep what it said."""
    p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True, errors="replace")
    said = []
    for line in p.stdout:
        sys.stdout.write(line)
        sys.stdout.flush()
        said.append(ANSI.sub("", line.rstrip("\n")))
    return p.wait(), said


def fault_lines(gate, said):
    """The lines that say what is wrong, one per fault."""
    if gate == "preflight":
        return [l for l in said if l.startswith("FAIL ")]
    if gate == "qa":
        return [l[4:] for l in said if l.startswith("  - ")]
    if gate == "i18n":
        out = []
        for l in said:
            # "de/stuttgart     2 problem(s)", its detail lines, "SPLIT SPECIES ..."
            if re.match(r"^\S+/\S+\s+(\d+ problem\(s\)|ERROR )", l) or l.startswith("SPLIT SPECIES"):
                out.append(l)
        return out
    # The build throws one Error: its message is the block right above Astro's
    # "Location:" or "Stack trace:", under the last timestamped line.
    end = next((n for n, l in enumerate(said) if re.match(r"^\s*(Location|Stack trace):", l)), None)
    if end is None:
        return []
    out = []
    for l in reversed(said[:end]):
        if re.match(r"^\d\d:\d\d:\d\d ", l) or "generating static routes" in l:
            break
        if l.strip() and not re.match(r"^\s*Hint:", l):
            out.insert(0, l.strip())
    # A city file the schema refuses: the first line names it, the rest is the field.
    schema = [l for l in out if "data does not match" in l]
    return schema or out


def named(line, changed):
    """Which of the changed places a fault line names. `changed` is
    {slug: {"city": display name, "ids": tree ids}}. Only the shapes the gates
    print count, never a loose word: Nice, Bath and Split are words too."""
    ids = set(TREE_ID.findall(line))
    hit = set()
    for slug, c in changed.items():
        s = re.escape(slug)
        name = re.escape(c.get("city") or slug)
        if (ids & c["ids"]
                or re.search(r"(?<![\w-])%s(?:\.html|\.json|/[\w-]|:)" % s, line)
                or re.search(r"(?<![\w-])[a-z]{2}/%s(?![\w-])" % s, line)
                or re.search(r"(?:\bin |, )%s(?=$|[,;]| and others)" % s, line)
                or re.search(r"cities\W+%s\W.*data does not match" % s, line)
                or re.search(r"(?:^|[:;] )%s: hero " % name, line)):
            hit.add(slug)
    return hit


def decide(lines, changed):
    """(places to hold, why not). Every line has to name a changed place."""
    if not lines:
        return set(), "the gate failed without a line this script can read"
    hold = set()
    for l in lines:
        hit = named(l, changed)
        if not hit:
            return set(), "this line names no place that changed since the live version: " + l[:300]
        hold |= hit
    if len(hold) > MAX_PLACES:
        return set(), "%d places at once (limit %d) is a fault in a script, not in a place" % (len(hold), MAX_PLACES)
    return hold, ""


def live():
    """{"sha", "held"}: the commit the live site was built from, and the places
    in it that were held at an older one. Raises when GitHub cannot say."""
    runs = json.loads(gh("run", "list", "--workflow", "deploy.yml", "--branch", "main",
                         "--status", "success", "-L", "1", "--json", "databaseId,headSha"))
    if not runs:
        raise RuntimeError("no successful deploy found")
    r = runs[0]
    repo = os.environ.get("GITHUB_REPOSITORY") or json.loads(
        gh("repo", "view", "--json", "nameWithOwner"))["nameWithOwner"]
    arts = json.loads(gh("api", "repos/%s/actions/runs/%s/artifacts?name=%s"
                         % (repo, r["databaseId"], ARTIFACT)))["artifacts"]
    held = {}
    if arts:
        with tempfile.TemporaryDirectory() as d:
            gh("run", "download", str(r["databaseId"]), "-R", repo, "-n", ARTIFACT, "-D", d)
            with open(os.path.join(d, "held-places.json"), encoding="utf-8") as fh:
                held = json.load(fh).get("held") or {}
    return {"sha": r["headSha"], "held": held}


def files_of(slug, sha):
    """Every file of a place, now or at that commit."""
    now = [os.path.relpath(p, ROOT) for p in
           glob.glob(os.path.join(ROOT, "data", "i18n", "*", glob.escape(slug) + ".json"))]
    city = "data/cities/%s.json" % slug
    if os.path.exists(os.path.join(ROOT, city)):
        now.append(city)
    then = [f for f in git("ls-tree", "-r", "--name-only", sha, "--", "data/cities", "data/i18n").split("\n")
            if f == city or re.fullmatch(r"data/i18n/[^/]+/%s\.json" % re.escape(slug), f)]
    return now, then


def changed_places(base):
    """The places whose files differ from what is live, with what names them."""
    paths = git("diff", "--name-only", base["sha"], "--", "data/cities", "data/i18n").split("\n")
    slugs = {os.path.basename(p)[:-5] for p in paths if p.endswith(".json")} | set(base["held"])
    out = {}
    for slug in slugs:
        ids, city = set(), slug
        texts = []
        try:
            with open(os.path.join(ROOT, "data", "cities", slug + ".json"), encoding="utf-8") as fh:
                texts.append(fh.read())
        except OSError:
            pass
        old = subprocess.run(["git", "show", "%s:data/cities/%s.json" % (base["held"].get(slug, {}).get("sha") or base["sha"], slug)],
                             cwd=ROOT, capture_output=True, text=True)
        if old.returncode == 0:
            texts.append(old.stdout)
        for t in texts:
            try:
                doc = json.loads(t)
            except ValueError:
                continue
            city = doc.get("city") or city
            ids |= {x.get("id") for x in doc.get("trees") or [] if x.get("id")}
        out[slug] = {"city": city, "ids": ids}
    return out


def put_back(slug, sha):
    now, then = files_of(slug, sha)
    for f in set(now) - set(then):
        os.remove(os.path.join(ROOT, f))
    if then:
        git("checkout", sha, "--", *then)


def load_state():
    try:
        with open(STATE, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {"held": {}}


def save_state(state):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    with open(STATE, "w", encoding="utf-8") as fh:
        json.dump(state, fh, ensure_ascii=False, indent=1)


def prepare_and_build():
    """The steps between the data and the pages, again, on what is held."""
    git("checkout", "HEAD", "--", "data/lastmod.json", "data/noindex.json")
    for cmd in ([PY, "scripts/lastmod.py", "--write"], [PY, "scripts/thin_pages.py"]):
        if run(cmd)[0]:
            return 1, []
    return run(GATES["build"], cwd=os.path.join(ROOT, "site"))


def run_gate(gate):
    return run(GATES[gate], cwd=os.path.join(ROOT, "site") if gate == "build" else ROOT)


def gate(name):
    state = load_state()
    save_state(state)                       # the artifact exists on a clean build too
    code, said = run_gate(name)
    first = fault_lines(name, said) if code else []
    base = None
    for _ in range(ROUNDS):
        if not code:
            return 0
        lines = fault_lines(name, said)
        try:
            base = base or live()
            changed = {s: c for s, c in changed_places(base).items() if s not in state["held"]}
        except Exception as e:  # noqa: BLE001
            print("::error::hold_places: cannot tell what is live (%s), so nothing is held." % str(e)[:200])
            return code
        hold, why = decide(lines, changed)
        if not hold:
            print("::error::hold_places: nothing held, the deploy stops. " + why)
            return code
        for slug in sorted(hold):
            sha = (base["held"].get(slug) or {}).get("sha") or base["sha"]
            put_back(slug, sha)
            reason = next((l for l in lines if slug in named(l, {slug: changed[slug]})), lines[0])
            state["held"][slug] = {"sha": sha, "city": changed[slug]["city"], "why": reason[:400]}
            print("::warning title=Held back: %s::The rest of the site goes live; this place stays as it was. %s"
                  % (changed[slug]["city"], reason[:400]))
        save_state(state)
        if name in ("preflight", "i18n"):
            # These read main's ledgers beside the places, so putting a place
            # back makes new lines of its own ("published, but on no page").
            # Only the faults that were there have to be gone: everything else
            # passed with the new version, and the old one is live already.
            code, said = run_gate(name)
            left = set(fault_lines(name, said)) & set(first)
            if code and not left and fault_lines(name, said):
                print("hold_places: the faults are gone; the lines left come from putting the place back.")
                return 0
        elif name == "build":
            code, said = prepare_and_build()
        else:
            code, said = prepare_and_build()
            if code:
                print("::error::hold_places: the build fails with the place put back.")
                return code
            code, said = run_gate(name)
    if code:
        print("::error::hold_places: %s still fails with %s put back; the deploy stops."
              % (name, ", ".join(sorted(state["held"])) or "nothing"))
    return code


def status_lines():
    return ["%s (%s)" % (v.get("city") or k, v.get("why")) for k, v in sorted(live()["held"].items())]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gate", choices=sorted(GATES))
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    if a.gate:
        return gate(a.gate)
    rows = status_lines()
    print("held back on the live site: %d place(s)" % len(rows))
    for r in rows:
        print("  " + r)
    return 1 if rows else 0


if __name__ == "__main__":
    sys.exit(main())
