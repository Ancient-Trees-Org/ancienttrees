#!/usr/bin/env python3
"""The nightly laptop backup carries the commits that are not on GitHub.

python3 scripts/test_laptop_backup.py

A small GitHub, a laptop with an unpushed branch, a stash, a second worktree and
a branch deleted on GitHub since; the backup's git part is then restored into a
fresh clone, as on a new laptop."""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import laptop_backup as lb


def sh(cwd, *args):
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t.test",
                           "-c", "core.hooksPath=/dev/null", *args], cwd=cwd,
                          check=True, capture_output=True, text=True).stdout.strip()


def commit(cwd, name, text):
    (cwd / name).write_text(text)
    sh(cwd, "add", name)
    sh(cwd, "commit", "-qm", name)
    return sh(cwd, "rev-parse", "HEAD")


with tempfile.TemporaryDirectory() as t:
    t = Path(t).resolve()
    hub, mac, tree, new, out = (t / n for n in ("hub.git", "mac", "side", "new", "out"))
    out.mkdir()
    sh(t, "init", "-q", "--bare", "-b", "main", str(hub))
    sh(t, "clone", "-q", str(hub), str(mac))
    sh(mac, "checkout", "-qb", "main")
    pushed = commit(mac, "a.txt", "one")
    sh(mac, "push", "-q", "origin", "main")
    # pushed, then deleted on GitHub by somebody else: our tracking ref stays
    sh(mac, "checkout", "-qb", "gone")
    gone = commit(mac, "gone.txt", "gone")
    sh(mac, "push", "-q", "origin", "gone")
    sh(hub, "update-ref", "-d", "refs/heads/gone")
    sh(mac, "checkout", "-qb", "plus", "main")
    plus = commit(mac, "plus.txt", "plus")
    sh(mac, "checkout", "-q", "main")
    (mac / "a.txt").write_text("stashed")
    sh(mac, "stash")
    stash = sh(mac, "rev-parse", "stash@{0}")
    sh(mac, "worktree", "add", "-q", "--detach", str(tree), "main")
    side = commit(tree, "side.txt", "side")
    (mac / "same.txt").write_text("same")
    (tree / "same.txt").write_text("same")
    (tree / "loose.txt").write_text("loose")
    refs_before = sh(mac, "for-each-ref")

    lb.REPO = mac
    assert [n for _, n in lb.worktree_files()] == ["worktrees/side/loose.txt"], \
        "a worktree's own loose file goes in, a copy of ours does not"
    files = dict((n, p) for p, n in lb.unpushed(out))
    assert sh(mac, "for-each-ref") == refs_before, "the real repository is only read"

    sh(t, "clone", "-q", str(hub), str(new))
    sh(new, "fetch", "-q", str(files["git/unpushed.bundle"]), "refs/*:refs/backup/*")
    back = {r.split()[2]: r.split()[0] for r in sh(new, "for-each-ref").splitlines()}
    for ref, sha in (("heads/plus", plus), ("heads/gone", gone),
                     ("stashes/0", stash), ("worktrees/side", side)):
        assert back.get("refs/backup/" + ref) == sha, f"{ref} did not come back"
    assert "refs/backup/heads/main" not in back, "what GitHub has stays out"
    assert f"{pushed} refs/heads/main" in files["git/refs.txt"].read_text()

    # GitHub out of reach: more goes in, never less
    sh(mac, "remote", "set-url", "origin", str(t / "nowhere"))
    out2 = t / "out2"
    out2.mkdir()
    files = dict((n, p) for p, n in lb.unpushed(out2))
    heads = sh(mac, "bundle", "list-heads", str(files["git/unpushed.bundle"]))
    assert plus in heads and gone in heads and stash in heads

    # Everything pushed: no bundle, and no crash on an empty one
    clean, out3 = t / "clean", t / "out3"
    out3.mkdir()
    sh(t, "clone", "-q", str(hub), str(clean))
    lb.REPO = clean
    assert [n for _, n in lb.unpushed(out3)] == ["git/refs.txt"]

print("ok")
