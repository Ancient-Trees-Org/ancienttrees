#!/usr/bin/env python3
"""Refuse a push that puts a person's address or account id in this public repo.

Hidde, 2026-12-29: "hoe voorkomen we dit in de toekomst?", "Ja, bouw ze". The
qa checks knew some files and some mail providers; this reads everything a
push ADDS, in every file, and the messages of its commits, before it is public.
Deleting it afterwards is not enough: GitHub keeps what was pushed once.

Refused: an address that is not ours or an example; an account id beside a
name like user_id (write people.ref(uid)). Under data/ a source's own contact
(a town hall in a register) and in a test a made-up newspaper may stand, unless it is somebody we mailed or a
personal mailbox.

Every push runs it, through qa.py --source-only in the push hook.

    python3 scripts/publiccheck.py [<base>] [<head>]   default origin/main HEAD

Tests: scripts/test_publiccheck.py. The weekly look from outside: outsider.py.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import log_safe  # noqa: E402

# Nobody's: reserved names, one-letter test domains, and the placeholder in
# the sign-in field in each language.
EXAMPLE = re.compile(
    r"@(?:[\w.\-]+\.)?(?:example|test|invalid|localhost)$|@(?:[\w.\-]+\.)?example\.\w+$|"
    r"@[a-z]\.[a-z]{2,3}$|@(?:voorbeeld|exemplo|exemple|ejemplo|esempio|beispiel)\.\w+$|"
    r"@(?:[\w.\-]+\.)?gserviceaccount\.com$|^(?:git|noreply|no-reply|support)@", re.I)
PERSONAL = re.compile(
    r"@(?:gmail|googlemail|hotmail|outlook|live|icloud|me|mac|yahoo|gmx|web|aol|proton|protonmail|"
    r"privaterelay\.appleid|ziggo|kpnmail|xs4all|planet|hetnet|home|casema|sapo|t-online|libero|orange|"
    r"free|wanadoo|telenet|skynet|btinternet|bluewin)\.[a-z.]+$", re.I)
ACCOUNT = re.compile(
    r"\b(?:\w*user_id|uid|owner|contributor|account(?:_id)?|follower|followee)\b[\"']?\s*[:=]+\s*[\"']?"
    r"([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\b", re.I)
SAME = re.compile(r"^([0-9a-f])\1{7}-|^00000000-|^12345678-", re.I)
# Tests of these very checks make up addresses.
SKIP = {"scripts/publiccheck.py", "scripts/test_publiccheck.py", "scripts/test_log_safe.py"}
BINARY = (".jpg", ".jpeg", ".png", ".webp", ".pdf", ".ttf", ".woff2", ".mp4", ".lock")


def mailed():
    """Everybody in the private send log, where this machine has it."""
    out = set()
    try:
        common = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
                                cwd=ROOT, capture_output=True, text=True).stdout.strip()
        for top in {str(ROOT), os.path.dirname(common)}:
            p = os.path.join(top, "data", "outreach-sent.json")
            if os.path.isfile(p):
                with open(p, encoding="utf-8") as fh:
                    for row in json.load(fh).get("sent", []):
                        out |= {a.lower() for a in log_safe.EMAIL.findall(str(row.get("to") or ""))}
    except (OSError, ValueError):
        pass
    return out


def faults(path, line, known=frozenset()):
    """What is wrong with one added line: a list of plain words, no address."""
    if path in SKIP or path.endswith(BINARY):
        return []
    out = []
    if "@" in line:
        for a in log_safe.EMAIL.findall(line):
            low = a.lower()
            if low.endswith(log_safe.OPEN) or low in log_safe.OPEN_WHOLE or EXAMPLE.search(low):
                continue
            source = path.startswith(("data/", "scripts/test_")) or path.startswith("ios/AncientTrees/AncientTrees/Data/")
            if low in known or PERSONAL.search(low) or not source:
                out.append("an address at " + low.split("@")[1])
    # A public ambassador's profile is linked from the website by its id.
    if path != "data/ambassadors.json":
        out += ["an account id where people.ref(uid) belongs"
                for m in ACCOUNT.finditer(line) if not SAME.search(m.group(1))]
    return out


def added(base, head):
    """(file, line) for every line the push adds."""
    out = subprocess.run(["git", "diff", "-U0", "--no-color", "--no-ext-diff", base, head],
                         cwd=ROOT, capture_output=True, text=True, errors="replace").stdout
    path = None
    for line in out.split("\n"):
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else None
        elif path and line.startswith("+"):
            yield path, line[1:]


def messages(base, head):
    out = subprocess.run(["git", "log", "--format=%h%x00%B%x01", base + ".." + head],
                         cwd=ROOT, capture_output=True, text=True, errors="replace").stdout
    for block in out.split("\x01"):
        sha, _, body = block.strip().partition("\0")
        for line in body.split("\n"):
            yield "the message of commit " + sha, line


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
    head = sys.argv[2] if len(sys.argv) > 2 else "HEAD"
    known, hits = mailed(), {}
    for source in (added(base, head), messages(base, head)):
        for path, line in source:
            for f in faults(path, line, known):
                hits[(path, f)] = hits.get((path, f), 0) + 1
    if hits:
        print("People in a public repository. Keep them in Supabase (private_store.py),")
        print("write a@example.org in a test, and people.ref(uid) for an account:")
        for (path, f), n in sorted(hits.items()):
            print("  %s: %s%s" % (path, f, " (%d times)" % n if n > 1 else ""))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
