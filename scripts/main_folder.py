#!/usr/bin/env python3
"""Bring this checkout level with GitHub's main, or say in one line why not.

The Mac's main folder stood 17 commits ahead and 732 behind on 2026-12-28, and
the digest page came out four days old. Every night task ran `git pull --rebase
--autostash -q`, and every one stopped on the same thing: a session had
committed here, then put the same commits on main from a clean worktree, with a
line changed on the way. Git saw two different commits touching the same lines,
gave up, and `-q` in the middle of a long task meant nobody heard it.

So the night tasks run this instead of the pull:

    python3 scripts/main_folder.py            # update; exit 1 and one line when it cannot
    python3 scripts/main_folder.py --check    # only say how far behind it is

What it does that the pull did not:
- a commit here whose twin is on main (same author, same second, same subject:
  a cherry-pick keeps all three) is left out. The old position stays under
  refs/kept/, so nothing is lost;
- an untracked file that main now has, with exactly the same content, no longer
  blocks the update. One that differs is named and nothing is touched;
- unsaved changes that clash with main leave no conflict marks behind: those
  files take main's version and the local one stays in the stash it names.

A real clash (a commit here that main does not have) is never solved: the
folder goes back to how it was and the line says which commit.
"""
import datetime
import os
import subprocess
import sys

ROOT = os.environ.get("MAIN_FOLDER_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPSTREAM = "origin/main"


def git(*args, env=None):
    r = subprocess.run(["git", "-C", ROOT] + list(args), capture_output=True, text=True,
                       env=dict(os.environ, **(env or {})))
    return r.returncode, r.stdout.strip(), (r.stdout + r.stderr).strip()


def out(*args):
    return git(*args)[1]


def count(span):
    return int(out("rev-list", "--count", span) or 0)


def twins():
    """Commits here that are on main already under another id."""
    def look(span):
        return [line.split(" ", 1) for line in
                out("log", "--no-merges", "--format=%H %at|%ae|%s", span).splitlines()]
    there = {key for _, key in look("HEAD..%s" % UPSTREAM)}
    return [sha for sha, key in look("%s..HEAD" % UPSTREAM) if key in there]


def in_the_way():
    """(same, different): untracked files here that main has as well."""
    new = set(out("-c", "core.quotepath=off", "diff", "--name-only", "--no-renames",
                  "--diff-filter=A", "HEAD", UPSTREAM).splitlines())
    here = set(out("-c", "core.quotepath=off", "ls-files", "--others").splitlines())
    same, different = [], []
    for f in sorted(new & here):
        ours = out("hash-object", "--", f)
        (same if ours == out("rev-parse", "%s:%s" % (UPSTREAM, f)) else different).append(f)
    return same, different


def drop(todo):
    """Git's own list of commits to replay: the twins become `drop`."""
    gone = os.environ["MAIN_FOLDER_TWINS"].split()
    with open(todo, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    for i, line in enumerate(lines):
        word = line.split()
        if len(word) > 1 and word[0] == "pick" and any(t.startswith(word[1]) for t in gone):
            lines[i] = "drop " + line.split(" ", 1)[1]
    with open(todo, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    return 0


def fail(why):
    print("main folder NOT updated, %d behind: %s" % (count("HEAD..%s" % UPSTREAM), why))
    return 1


def update():
    code, _, said = git("fetch", "-q", "origin", "main")
    if code:
        return fail("GitHub did not answer (%s)" % said[-120:])
    if out("rev-parse", "--abbrev-ref", "HEAD") != "main":
        return fail("this folder is not on the branch main")
    if not count("HEAD..%s" % UPSTREAM):
        print("main folder: level with GitHub")
        return 0
    same, different = in_the_way()
    if different:
        return fail("these files here differ from the ones on main: " + ", ".join(different[:5]))
    gone = twins()
    if gone:
        git("update-ref", "refs/kept/%s" % datetime.datetime.now().strftime("%Y%m%d-%H%M%S"), "HEAD")
    before = out("rev-parse", "-q", "--verify", "refs/stash")
    for f in same:
        os.remove(os.path.join(ROOT, f))
    code, _, said = git("rebase", "-i", "--autostash", UPSTREAM, env={
        "GIT_SEQUENCE_EDITOR": '"%s" "%s" --drop' % (sys.executable, os.path.abspath(__file__)),
        "GIT_EDITOR": "true", "MAIN_FOLDER_TWINS": " ".join(gone)})
    if code:
        clash = out("log", "-1", "--format=%h %s", "REBASE_HEAD")
        git("rebase", "--abort")
        for f in same:
            with open(os.path.join(ROOT, f), "wb") as fh:
                fh.write(subprocess.run(["git", "-C", ROOT, "show", "%s:%s" % (UPSTREAM, f)],
                                        capture_output=True).stdout)
        return fail(("this commit clashes with main: " + clash) if clash else said[-200:])
    note = ""
    stash = out("rev-parse", "-q", "--verify", "refs/stash")
    if stash != before:
        clashed = out("-c", "core.quotepath=off", "diff", "--name-only", "--diff-filter=U").splitlines()
        if clashed:
            git("reset", "-q")
            git("checkout", "HEAD", "--", *clashed)
        note = "; unsaved changes that clashed (%s) are in stash %s" % (
            ", ".join(clashed[:5]) or "none put back", stash[:9])
    print("main folder: level with GitHub, %d commit(s) here still to push%s"
          % (count("%s..HEAD" % UPSTREAM), note))
    return 0


def main():
    if "--drop" in sys.argv:
        return drop(sys.argv[-1])
    if "--check" in sys.argv:
        git("fetch", "-q", "origin", "main")
        behind = count("HEAD..%s" % UPSTREAM)
        print("main folder: %d behind GitHub, %d commit(s) not pushed" % (behind, count("%s..HEAD" % UPSTREAM)))
        return 1 if behind else 0
    return update()


if __name__ == "__main__":
    sys.exit(main())
