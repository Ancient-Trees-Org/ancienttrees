"""The commits at the edge of a shallow clone.

CI checks out a limited history (fetch-depth 300 and less). Git grafts the
oldest fetched commit, so `git log -- <file>` shows it as if it added every
file: a script that reads "when did this file last change" from git sees that
day for every file older than the window. On 2026-12-14 privacycheck.py read
it as a privacy page change and refused every push of the data digest for a
night. Any script that dates files from git skips these commits.
"""
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def edge_commits(root=ROOT):
    """The grafted commits of a shallow clone; empty in a full clone."""
    try:
        r = subprocess.run(["git", "rev-parse", "--git-path", "shallow"], cwd=root,
                           capture_output=True, text=True, timeout=20)
        path = r.stdout.strip()
        if not path:
            return set()
        path = os.path.join(root, path)
        if not os.path.exists(path):
            return set()
        return set(open(path, encoding="utf-8").read().split())
    except (OSError, subprocess.SubprocessError):
        return set()
