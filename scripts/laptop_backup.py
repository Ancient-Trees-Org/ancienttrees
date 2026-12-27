#!/usr/bin/env python3
"""Nightly encrypted backup of what lives only on Hidde's laptop.

Hidde, 2026-11-24: "maar hebben we dan niet nog steeds een probleem als ik deze
laptop kwijt raak?" GitHub holds the code and Supabase the database; this
covers the rest:

  - the key and env files in the home folder (~/.ancienttrees-*), the Android
    upload key among them
  - repository files that are not on GitHub: changed and untracked files, and
    the gitignored private files under data/ and drafts/ (outreach, replies)
  - Claude's project memory (~/.claude/projects/<this repo>/memory), also of the
    old Documents folder, where sessions still run (2026-12-25)
  - the research behind the press lists (out/press-wave: who was read, on which
    page, with which mark), which is rebuildable only by reading 3,000 people again
  - commits that are not on GitHub (Hidde, 2026-12-27: "Breid de nachtkopie uit"):
    every branch, stash and worktree of this laptop in one git bundle, git/
    unpushed.bundle, with git/refs.txt saying where each one stood; and the
    uncommitted files of the other worktrees, worktrees/<name>/...

One archive, AES-256 with openssl (pbkdf2), written to the Ancient Trees Google
Drive (hidde@ancienttrees.app, Drive for desktop), the last KEEP kept. The
passphrase lives in the Mac keychain, put there by Hidde himself:

    security add-generic-password -a "$USER" -s ancienttrees-backup -w

(it asks for the passphrase twice; nothing else ever sees it). Keep the same
passphrase in his password manager: without it no archive opens.

    python3 scripts/laptop_backup.py            make tonight's archive
    python3 scripts/laptop_backup.py --verify   open the newest and list it
    python3 scripts/laptop_backup.py --dry-run  list what would go in

Restore: openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in <file> -out b.tar.gz
then tar -xzf b.tar.gz (paths inside are home/..., repo/..., memory/...).
The commits: clone the repository from GitHub, and in it
git fetch <path>/git/unpushed.bundle 'refs/*:refs/backup/*'; a branch then stands
under refs/backup/heads/, a stash under refs/backup/stashes/. A branch in
refs.txt that is not in the bundle was on GitHub whole.
Runs nightly from ~/Library/LaunchAgents/app.ancienttrees.laptop-backup.plist.
"""
import datetime
import filecmp
import os
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

HOME = Path.home()
REPO = Path(__file__).resolve().parent.parent
MEMORY = HOME / ".claude/projects/-Users-hidde-Developer-Ancienttrees/memory"
MEMORY_OLD = HOME / ".claude/projects/-Users-hidde-Documents-Ancienttrees/memory"
DRIVE = HOME / "Library/CloudStorage/GoogleDrive-hidde@ancienttrees_app/My Drive"
DEST = DRIVE / "Ancient Trees backup"
KEEP = 14
ITER = "200000"
KEYCHAIN_SERVICE = "ancienttrees-backup"
# Ignored files are taken only from these folders: the rest (build output,
# worktrees, out/, photos) is rebuildable or lives elsewhere.
IGNORED_FROM = ("data/", "drafts/", "out/press-wave/", "out/linkedin-round3/",
                "android/local.properties",
                ".claude/settings.local.json")
MAX_FILE = 50 * 1024 * 1024


def git_list(*args):
    out = subprocess.run(["git", "-C", str(REPO), "ls-files", "-z", *args],
                         capture_output=True, check=True).stdout
    return [p for p in out.decode().split("\0") if p]


def repo_files():
    changed = git_list("-m", "-o", "--exclude-standard")
    ignored = [p for p in git_list("-o", "-i", "--exclude-standard")
               if p.startswith(IGNORED_FROM)]
    files = []
    for rel in sorted(set(changed + ignored)):
        p = REPO / rel
        if p.is_file() and p.stat().st_size <= MAX_FILE:
            files.append((p, "repo/" + rel))
    return files


def git(*args, repo=None, **kw):
    return subprocess.run(["git", "-C", str(repo or REPO), *args], check=True,
                          capture_output=True, text=True, **kw).stdout


def worktrees():
    """The other work folders of this repository that still exist."""
    paths = [Path(line[9:]) for line in git("worktree", "list", "--porcelain").splitlines()
             if line.startswith("worktree ")]
    return [p for p in paths if p.is_dir() and p.resolve() != REPO.resolve()]


def worktree_files():
    """Uncommitted files of the other worktrees, except a plain copy of ours."""
    files = []
    for w in worktrees():
        out = git("ls-files", "-z", "-m", "-o", "--exclude-standard", repo=w)
        for rel in sorted({r for r in out.split("\0") if r}):
            p, ours = w / rel, REPO / rel
            if not p.is_file() or p.stat().st_size > MAX_FILE:
                continue
            if ours.is_file() and filecmp.cmp(p, ours, shallow=False):
                continue
            files.append((p, f"worktrees/{w.name}/{rel}"))
    return files


def on_github():
    """Commits GitHub holds now. Our own remote-tracking refs would also name
    branches deleted there since, and their commits would be left out."""
    try:
        out = git("ls-remote", "--heads", "--tags", "origin", timeout=60,
                  env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))
        shas = {line.split()[0] for line in out.splitlines()}
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        print("GitHub not reached; its main as last fetched is the measure")
        shas = {git("rev-parse", "refs/remotes/origin/main").strip()}
    known = git("cat-file", "--batch-check", input="\n".join(sorted(shas)) + "\n")
    return [line.split()[0] for line in known.splitlines()
            if not line.endswith("missing")]


def unpushed(tmp):
    """[(file, name in the archive)]: the bundle and the list of refs."""
    tmp = Path(tmp)
    refs = {}
    for line in git("for-each-ref", "--format=%(objectname) %(refname)",
                    "refs/heads").splitlines():
        sha, name = line.split(" ", 1)
        refs[name] = sha
    for i, sha in enumerate(git("stash", "list", "--format=%H").split()):
        refs[f"refs/stashes/{i}"] = sha
    for w in worktrees():
        refs[f"refs/worktrees/{w.name}"] = git("rev-parse", "HEAD", repo=w).strip()
    # The refs are made in a throwaway repository that borrows our objects, so
    # the real one is only read.
    bare = tmp / "refs.git"
    subprocess.run(["git", "init", "-q", "--bare", str(bare)], check=True)
    common = Path(git("rev-parse", "--git-common-dir").strip())
    objects = (REPO / common / "objects").resolve()
    (bare / "objects/info/alternates").write_text(f"{objects}\n")
    git("update-ref", "--stdin", repo=bare,
        input="".join(f"create {n} {s}\n" for n, s in refs.items()))
    listing = tmp / "refs.txt"
    listing.write_text("".join(f"{s} {n}\n" for n, s in sorted(refs.items())))
    files = [(listing, "git/refs.txt")]
    have = "".join(f"^{s}\n" for s in on_github())
    count = git("rev-list", "--count", "--all", "--stdin", repo=bare, input=have).strip()
    if count != "0":
        bundle = tmp / "unpushed.bundle"
        git("bundle", "create", str(bundle), "--all", "--stdin", repo=bare, input=have)
        files.append((bundle, "git/unpushed.bundle"))
    print(f"{count} commits not on GitHub")
    return files


def home_files():
    return [(p, "home/" + p.name) for p in sorted(HOME.glob(".ancienttrees-*"))
            if p.is_file()]


def memory_files():
    return [(p, name + "/" + str(p.relative_to(root)))
            for name, root in (("memory", MEMORY), ("memory-documents", MEMORY_OLD))
            if root.is_dir() for p in sorted(root.rglob("*")) if p.is_file()]


def passphrase():
    r = subprocess.run(["security", "find-generic-password", "-s",
                        KEYCHAIN_SERVICE, "-w"], capture_output=True, text=True)
    if r.returncode != 0 or not r.stdout.strip():
        sys.exit("No passphrase in the keychain (service "
                 f"'{KEYCHAIN_SERVICE}'); see the docstring for the command.")
    return r.stdout.rstrip("\n")


def openssl(mode, src, dst, pw):
    env = dict(os.environ, AT_BACKUP_PASS=pw)
    cmd = ["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-iter", ITER,
           "-pass", "env:AT_BACKUP_PASS", "-in", str(src), "-out", str(dst)]
    cmd.insert(2, "-d" if mode == "decrypt" else "-salt")
    subprocess.run(cmd, env=env, check=True)


def archives():
    return sorted(DEST.glob("laptop-*.tar.gz.enc"), key=lambda p: p.stat().st_mtime)


def make(dry):
    files = home_files() + repo_files() + memory_files() + worktree_files()
    total = sum(p.stat().st_size for p, _ in files)
    print(f"{len(files)} files, {total / 1e6:.1f} MB before compression "
          f"(home {len(home_files())}, memory {len(memory_files())})")
    if dry:
        for _, name in files:
            print("  " + name)
        with tempfile.TemporaryDirectory() as tmp:
            for _, name in unpushed(tmp):
                print("  " + name)
        return
    if not DRIVE.is_dir():
        sys.exit(f"Drive folder not found: {DRIVE}")
    pw = passphrase()
    DEST.mkdir(exist_ok=True)
    for stale in DEST.glob("*.part"):
        remove(stale)
    # A file Drive is still uploading cannot be overwritten or deleted, so
    # every archive gets its own name and nothing is ever replaced.
    stamp = datetime.datetime.now().strftime("%Y-%m-%d-%H%M")
    out = DEST / f"laptop-{stamp}.tar.gz.enc"
    failed = None
    with tempfile.TemporaryDirectory() as tmp:
        tgz = Path(tmp) / "b.tar.gz"
        try:
            files += unpushed(tmp)
        except (subprocess.CalledProcessError, OSError) as e:
            # The rest of the night's copy still goes out.
            failed = getattr(e, "stderr", None) or e
        with tarfile.open(tgz, "w:gz") as tar:
            for p, name in files:
                tar.add(p, arcname=name, recursive=False)
        part = out.with_suffix(".part")
        openssl("encrypt", tgz, part, pw)
        part.rename(out)
    print(f"wrote {out.name} ({out.stat().st_size / 1e6:.1f} MB)")
    for old in archives()[:-KEEP]:
        remove(old)
    if failed:
        sys.exit(f"The commits that are not on GitHub are NOT in it: {failed}")


def remove(path):
    """Delete, or leave it for the next night when Drive holds it."""
    try:
        path.unlink()
        print(f"removed {path.name}")
    except PermissionError:
        print(f"kept {path.name} for now (Drive is busy with it)")


def verify():
    found = archives()
    if not found:
        sys.exit("no archive yet")
    newest = found[-1]
    with tempfile.TemporaryDirectory() as tmp:
        tgz = Path(tmp) / "b.tar.gz"
        openssl("decrypt", newest, tgz, passphrase())
        with tarfile.open(tgz) as tar:
            names = tar.getnames()
            heads = []
            if "git/unpushed.bundle" in names:
                tar.extract("git/unpushed.bundle", tmp)
                bundle = str(Path(tmp) / "git/unpushed.bundle")
                git("bundle", "verify", bundle)
                heads = git("bundle", "list-heads", bundle).splitlines()
    groups = {}
    for n in names:
        groups[n.split("/")[0]] = groups.get(n.split("/")[0], 0) + 1
    print(f"{newest.name} opens: {len(names)} files {groups}, "
          f"{len(heads)} branches, stashes and worktrees with work not on GitHub")


if __name__ == "__main__":
    if "--verify" in sys.argv:
        verify()
    else:
        make("--dry-run" in sys.argv)
