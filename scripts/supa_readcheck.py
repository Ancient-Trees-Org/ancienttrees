#!/usr/bin/env python3
"""Refuse a script that reads a Supabase table without paging past 1,000 rows.

Hidde, 2026-11-30: "ik wil geen alarm ik wil dat dit niet meer gebeurd". The
reader intake read the oldest 1,000 shared sightings and sixteen readers'
trees fell off the end unseen (scripts/supa_page.py says why). This check
walks every function in scripts/ that opens a URL itself and could GET a
table from /rest/v1/: it either goes through supa_page (the helper's first
line hands a table GET to supa_page.read_all) or is on ALLOW below with the
reason it can never hit the cap.

    python3 scripts/supa_readcheck.py     exit 1 and the list when one slips

Run by qa.py check_every_supabase_read_pages() on every push.
"""
import ast
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# function -> why it never reads more than one page of a table.
ALLOW = {
    # They page themselves with the Range header, written before supa_page.
    "daily_digest.py:_supa_rows": "pages by the Range header (2026-11-17)",
    "leaderboard.py:fetch_all": "pages by the Range header",
    "tree_saves.py:rows": "pages by the Range header",
    "tree_saves.py:fetch": "pages by the Range header",
    # One row, or a fixed handful, by id.
    "bug_fixed_mail.py:submission": "one submission by id=eq",
    "tree_approved.py:display_name": "one profile by user_id=eq",
    "tree_approved.py:full_note": "one row by id=eq",
    "sightings_publish.py:supa_coordinates": "50 ids at a time by id=in",
    # Not a table read.
    "sightings_inbox.py:fetch_photo": "a file from storage, not a table",
    "pagecheck.py:_rest": "writes the test account's rows, returns the status only",
    # A window that cannot hold 1,000.
    "claude_gate.py:fresh_submissions": "submissions of the last 150 minutes",
}

PATHLIKE = {"path", "p", "q", "url", "query"}


def suspects():
    out = []
    for f in sorted((ROOT / "scripts").glob("*.py")):
        if f.name.startswith("test_") or f.name in ("supa_page.py", "supa_readcheck.py"):
            continue
        src = f.read_text(errors="ignore")
        if "/rest/v1/" not in src or "urlopen(" not in src:
            continue
        # A limit above the cap is cut to 1,000 without a word (web_errors.py
        # asked 5,000 and sightings_link.py 10,000 and 100,000 until 2026-11-30).
        for i, line in enumerate(src.splitlines(), 1):
            for m in re.findall(r"[?&]limit=(\d+)", line):
                if int(m) > 1000 and not line.lstrip().startswith("#"):
                    out.append("%s:%d asks limit=%s, the server stops at 1,000" % (f.name, i, m))
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue
        parents = {}
        for node in ast.walk(tree):
            for child in ast.iter_child_nodes(node):
                parents[child] = node
        for fn in ast.walk(tree):
            if not isinstance(fn, ast.FunctionDef):
                continue
            body = ast.get_source_segment(src, fn) or ""
            if "urlopen(" not in body:
                continue
            # Only the innermost function that opens the URL.
            if any(isinstance(n, ast.FunctionDef) and n is not fn
                   and "urlopen(" in (ast.get_source_segment(src, n) or "")
                   for n in ast.walk(fn)):
                continue
            args = {a.arg for a in fn.args.args}
            can_get = "data=" not in body or "method" in args
            literal_read = bool(re.search(r"rest/v1/[a-z_]+\?[^\"']*select=", body)) \
                and not all("limit=" in m for m in re.findall(r"rest/v1/[a-z_]+\?[^\"']*", body))
            helper = bool(args & PATHLIKE) and ("rest/v1" in body or "SUPA" in body or "SB" in body
                                                or "SUPABASE" in body)
            if not can_get or not (literal_read or helper):
                continue
            if "supa_page" in body:
                continue
            # An inner fetch handed to supa_page.read_all by its enclosing function.
            up, inside = parents.get(fn), False
            while up is not None:
                if isinstance(up, ast.FunctionDef) and "supa_page" in (ast.get_source_segment(src, up) or ""):
                    inside = True
                    break
                up = parents.get(up)
            if inside:
                continue
            name = "%s:%s" % (f.name, fn.name)
            if name in ALLOW:
                continue
            out.append("%s:%d %s()" % (f.name, fn.lineno, fn.name))
    return out


def main():
    bad = suspects()
    if not bad:
        print("supa_readcheck: every table read pages past 1,000 rows")
        return 0
    print("supa_readcheck: %d function(s) read a Supabase table in one request, which stops "
          "silently at 1,000 rows (2026-11-30). Hand a table GET to supa_page.read_all, "
          "or add the function to ALLOW in scripts/supa_readcheck.py with why it cannot "
          "reach 1,000:" % len(bad))
    for b in bad:
        print("  " + b)
    return 1


if __name__ == "__main__":
    sys.exit(main())
