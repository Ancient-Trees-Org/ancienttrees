#!/usr/bin/env python3
"""Let the photographs in every worktree share their disk space with the main folder's.

Hidde, 2026-12-29 ("storage is weer bijna vol", 8 GB free): git writes 2 GB of
site/public/photos into every worktree, and 41 of them held the same files.
An APFS clone is a file of its own that uses no space until one side changes,
so nothing is deleted and nothing looks different. The first round gave 33 GB.

A photograph is replaced only when the clone equals it byte for byte, by an
atomic rename, so a program reading it keeps what it has. A worktree git used
in the last BUSY_MINUTES is left for the next round.

    python3 scripts/share_photos.py --dry-run
    python3 scripts/share_photos.py

weekly_cleanup.py runs it.
"""
import argparse
import ctypes
import os
import pathlib
import struct
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
PHOTOS = "site/public/photos"
BUSY_MINUTES = 30
TEMP = ".sharetmp"
libc = ctypes.CDLL(None, use_errno=True)


class AttrList(ctypes.Structure):
    _fields_ = [("count", ctypes.c_ushort), ("reserved", ctypes.c_ushort),
                *((n, ctypes.c_uint32) for n in ("common", "vol", "dir", "file", "fork"))]


def own_bytes(path):
    """The space only this file uses (ATTR_CMNEXT_PRIVATESIZE): about 0 once shared."""
    want, buf = AttrList(5, 0, 0, 0, 0, 0, 0x8), ctypes.create_string_buffer(64)
    if libc.getattrlist(os.fsencode(path), ctypes.byref(want), buf, 64, 0x20):
        return 0
    return struct.unpack_from("<q", buf.raw, 4)[0]


def git(folder, *args):
    return subprocess.run(["git", "-C", str(folder), *args], capture_output=True, check=True).stdout


def index_of(worktree):
    return pathlib.Path(os.fsdecode(git(worktree, "rev-parse", "--absolute-git-dir").strip())) / "index"


def busy(index):
    return (index.with_name("index.lock").exists() or not index.exists()
            or time.time() - index.stat().st_mtime < BUSY_MINUTES * 60)


def same_state(a, b):
    return (a.st_ino, a.st_size, a.st_mtime_ns, a.st_mode) == (b.st_ino, b.st_size, b.st_mtime_ns, b.st_mode)


def share_file(source, target, dry=False):
    """Bytes given back; 0 when it was shared already, differs, or is not a plain file."""
    if any(p.is_symlink() or not p.is_file() for p in (source, target)):
        return 0
    was = target.stat()
    if was.st_size != source.stat().st_size or own_bytes(target) <= was.st_size / 2:
        return 0
    if dry:
        return was.st_size
    temp = target.with_name(target.name + TEMP)
    temp.unlink(missing_ok=True)
    try:
        if libc.clonefile(os.fsencode(source), os.fsencode(temp), 0):
            raise OSError(ctypes.get_errno(), "clonefile failed", str(target))
        if temp.read_bytes() != target.read_bytes():
            return 0
        os.chmod(temp, was.st_mode & 0o7777)
        os.utime(temp, ns=(was.st_atime_ns, was.st_mtime_ns))
        if not same_state(target.stat(), was):
            return 0
        os.rename(temp, target)
        return was.st_size
    finally:
        temp.unlink(missing_ok=True)


def share_worktree(root, worktree, dry=False):
    index = index_of(worktree)
    used = index.stat()
    freed = 0
    for rel in filter(None, git(worktree, "ls-files", "-z", PHOTOS).split(b"\0")):
        rel = os.fsdecode(rel)
        freed += share_file(root / rel, worktree / rel, dry)
    if freed and not dry:
        # The files are new to git, so without this every later status reads
        # all 2 GB again. The index keeps its time: devices_tidy.py reads it
        # to tell when somebody last used the worktree.
        git(worktree, "status", "--porcelain", "-uno")
        os.utime(index, ns=(used.st_atime_ns, used.st_mtime_ns))
    return freed


def share(root, dry=False):
    failed = total = 0
    folder = root / ".claude" / "worktrees"
    for w in sorted(folder.iterdir()) if folder.is_dir() else []:
        if not (w / ".git").is_file():
            continue
        try:
            if busy(index_of(w)):
                continue
            freed = share_worktree(root, w, dry)
        except (OSError, subprocess.CalledProcessError) as e:
            failed += 1
            print(f"  FAILED: photos of {w.name}: {e}")
            continue
        total += freed
        if freed > 1e7:
            print(f"  {'would share' if dry else 'shared'} {freed / 1e9:.1f} GB of photos: {w.name}", flush=True)
    print(f"  photos {'that could be shared' if dry else 'shared'}: {total / 1e9:.1f} GB")
    return 1 if failed else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--root", type=pathlib.Path, default=ROOT)
    a = ap.parse_args()
    sys.exit(share(a.root.resolve(), a.dry_run))
