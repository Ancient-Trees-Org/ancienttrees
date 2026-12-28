#!/usr/bin/env python3
"""The rulebook stays short (Hidde, 2026-12-28, "Put it live").

CLAUDE.md was cut to about 5,000 words on 2026-10-12 and had grown back to
18,417 by 2026-12-28, because every ruling was added beside the one it
replaced. So each file has a word limit in data/rulebook-limits.json, and a
new rule makes room by replacing or shortening an old one. Also refuses a
rules/ file without a limit or one CLAUDE.md does not name.

Run by scripts/hooks/pre-push, never by the deploy: a long rulebook must not
keep a reader's tree off the site.

    python3 scripts/rulebookcheck.py     exit 1 when something is too long
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def problems(root=ROOT):
    limits = json.loads((root / "data/rulebook-limits.json").read_text(encoding="utf-8"))["words"]
    out = []
    for name, limit in limits.items():
        path = root / name
        if not path.exists():
            out.append(f"{name} has a limit but does not exist")
            continue
        words = len(path.read_text(encoding="utf-8").split())
        if words > limit:
            out.append(f"{name} is {words} words, the limit is {limit}. Replace or shorten an "
                       "old rule; quotes, dates and the story go to DECISIONS.md. "
                       "Raising a limit needs Hidde.")
    core = (root / "CLAUDE.md").read_text(encoding="utf-8")
    for path in sorted((root / "rules").glob("*.md")):
        name = f"rules/{path.name}"
        if name not in limits:
            out.append(f"{name} has no limit in data/rulebook-limits.json")
        if name not in core:
            out.append(f"CLAUDE.md never names {name}, so nobody will read it")
    return out


if __name__ == "__main__":
    found = problems()
    for line in found:
        print(line)
    if not found:
        print("rulebook: within its limits")
    sys.exit(1 if found else 0)
