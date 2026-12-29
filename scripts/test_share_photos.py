"""Tests for scripts/share_photos.py in a made-up repository (needs a Mac's APFS disk).
python3 scripts/test_share_photos.py"""
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import share_photos as sp

if sys.platform != "darwin":
    print("skipped: file clones are a Mac thing")
    sys.exit(0)

fails = []


def expect(name, got, want):
    ok = got == want
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f": got {got!r}, want {want!r}"))
    if not ok:
        fails.append(name)


def git(folder, *args):
    return subprocess.run(["git", "-C", str(folder), "-c", "user.name=t", "-c", "user.email=t@example.com", *args],
                          capture_output=True, text=True, check=True).stdout


with tempfile.TemporaryDirectory() as t:
    root = Path(t).resolve() / "repo"
    photos = root / sp.PHOTOS
    photos.mkdir(parents=True)
    git(root, "init", "-q")
    old = os.urandom(400_000)
    for n in ("same.jpg", "changed.jpg", "edited here.jpg"):
        (photos / n).write_bytes(old)
    git(root, "add", ".")
    git(root, "commit", "-qm", "x")
    w = root / ".claude" / "worktrees" / "one"
    git(root, "worktree", "add", "-q", "-b", "one", str(w))
    mine = w / sp.PHOTOS
    (photos / "changed.jpg").write_bytes(os.urandom(400_000))
    edited = os.urandom(400_000)
    (mine / "edited here.jpg").write_bytes(edited)
    os.sync()
    index = sp.index_of(w)
    before = (mine / "same.jpg").stat()

    sp.share(root)
    expect("a worktree git just used is left alone", (mine / "same.jpg").stat().st_ino, before.st_ino)

    hours_ago = time.time() - 5 * 3600
    os.utime(index, (hours_ago, hours_ago))
    sp.share(root, dry=True)
    expect("a dry run changes nothing", (mine / "same.jpg").stat().st_ino, before.st_ino)

    expect("it ends well", sp.share(root), 0)
    after = (mine / "same.jpg").stat()
    expect("an equal photograph is shared", (after.st_ino != before.st_ino, sp.own_bytes(mine / "same.jpg") < 200_000),
           (True, True))
    expect("with its date and rights kept", (after.st_mtime_ns, after.st_mode), (before.st_mtime_ns, before.st_mode))
    expect("one that is newer in the main folder keeps its own version", (mine / "changed.jpg").read_bytes() == old, True)
    expect("one edited in the worktree keeps the edit", (mine / "edited here.jpg").read_bytes() == edited, True)
    expect("the worktree does not look freshly used", abs(index.stat().st_mtime - hours_ago) < 1, True)
    expect("git sees only the edit", git(w, "status", "--porcelain").strip(), f'M "{sp.PHOTOS}/edited here.jpg"')
    expect("nothing is left behind", [p.name for p in mine.iterdir() if p.name.endswith(sp.TEMP)], [])
    os.utime(index, (hours_ago, hours_ago))
    expect("a second round has nothing to do", sp.share_worktree(root, w), 0)
    (mine / "same.jpg").write_bytes(b"new")
    expect("changing the copy leaves the main folder's photograph", (photos / "same.jpg").read_bytes() == old, True)

print(f"\n{len(fails)} failed" if fails else "\nall passed")
sys.exit(1 if fails else 0)
