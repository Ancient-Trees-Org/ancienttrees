"""Tests for scripts/weekly_cleanup.py on made-up folders; nothing real is touched.
python3 scripts/test_weekly_cleanup.py"""
import os
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import devices_tidy as dt
import weekly_cleanup as wc

fails = []


def expect(name, got, want):
    ok = got == want
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f": got {got!r}, want {want!r}"))
    if not ok:
        fails.append(name)


def age(path, hours):
    t = time.time() - hours * 3600
    for p in [*path.rglob("*"), path]:
        os.utime(p, (t, t))


def build(path, hours):
    (path / "Build").mkdir(parents=True)
    (path / "info.plist").write_text("x")
    (path / "Build" / "app").write_text("x")
    age(path, hours)


with tempfile.TemporaryDirectory() as t:
    t = Path(t).resolve()
    root, wc.SESSIONS, wc.DERIVED = t / "repo", t / "sessions", t / "derived"
    wc.PAGES, wc.CLONES = wc.SESSIONS / "presswave", t / "clones"
    pad = wc.SESSIONS / "s" / "1" / "scratchpad"
    build(pad / "calmdd", 60)
    build(pad / "fit" / "dd", 60)
    build(pad / "fresh", 1)
    build(pad / "yesterday", 20)
    build(root / "out" / "tmp" / "walk", 60)
    (pad / "notes" / "Build").mkdir(parents=True)
    (pad / "notes" / "text.md").write_text("x")
    age(pad / "notes", 60)
    build(pad / "touched", 60)
    (pad / "touched" / "Build" / "app").write_text("new")
    wc.PAGES.mkdir()
    for n, h in (("p-old", 60), ("p-new", 1), ("r-old", 60)):
        (wc.PAGES / n).write_text("x")
        age(wc.PAGES / n, h)
    now = time.time()

    def names(hours):
        return sorted(p.name for p in wc.build_folders(root, now - hours * 3600))

    expect("a build goes whatever its name, two levels deep; a folder without info.plist stays",
           names(48), ["calmdd", "dd", "walk"])
    expect("on a low disk yesterday's build goes too, a fresh or touched one stays",
           names(12), ["calmdd", "dd", "walk", "yesterday"])
    expect("only old downloaded pages go",
           [p.name for p in wc.old_pages(now - 48 * 3600)], ["p-old"])

    wc.open_files = lambda: [str(pad / "calmdd" / "Build" / "app")]
    (root / "data").mkdir()
    wc.clean(root, True, 48)
    expect("a dry run deletes nothing", (pad / "fit" / "dd").exists() and (wc.PAGES / "p-old").exists(), True)
    wc.clean(root, False, 48)
    expect("a build with an open file stays", (pad / "calmdd").exists(), True)
    expect("an idle build is gone", (pad / "fit" / "dd").exists(), False)
    expect("an old page is gone, a new one stays",
           ((wc.PAGES / "p-old").exists(), (wc.PAGES / "p-new").exists()), (False, True))

expect("04:00 always runs", wc.due(4, 200, 1), True)
expect("a daytime tick with room does nothing", wc.due(14, 200, 10), False)
expect("a daytime tick on a low disk runs", wc.due(14, 39, 1), True)
expect("a night missed by sleep is caught up", wc.due(10, 200, 31), True)
expect("a worktree a program works in is in use", dt.in_use(Path("/w/a"), ["/w/a/site"]), True)
expect("a neighbour with a longer name is not", dt.in_use(Path("/w/a"), ["/w/ab/site"]), False)

print(f"\n{len(fails)} failed" if fails else "\nall passed")
sys.exit(1 if fails else 0)
