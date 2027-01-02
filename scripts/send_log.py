"""The one way to write data/outreach-sent.json.

2027-01-02: two sessions sent a mail half a second apart, each wrote the whole
log back from the copy it had read at its start, and the first one's row was
gone, here and in the private store. So a writer never saves a copy it holds:
it says what to change, and the change is made on the file as it is at that
moment, one writer at a time, and put in place whole so no reader sees half.

    send_log.add(row)                 # one mail that went; returns the log
    send_log.update(change)           # change(doc) edits it in place

`python3 scripts/test_send_log.py`. scripts/private_store.py takes the same lock.
"""
import contextlib
import fcntl
import json
import os
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "data", "outreach-sent.json")


@contextlib.contextmanager
def folder_lock(folder):
    """One process at a time. The lock is on the folder itself, so there is no
    lock file to leave behind, and it ends with the process. Never take the
    same one twice in one process: the second waits for the first."""
    fd = os.open(os.path.realpath(folder), os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)


def put(path, text):
    """Replace a file in one step."""
    path = os.path.realpath(path)
    fd, tmp = tempfile.mkstemp(prefix=".%s." % os.path.basename(path), dir=os.path.dirname(path))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise


def update(change, path=None):
    """Read the log as it is now, let `change(doc)` edit it, write it, return
    it. A log that cannot be read raises: it is never replaced by a new one."""
    path = os.path.realpath(path or PATH)
    with folder_lock(os.path.dirname(path)):
        try:
            with open(path, encoding="utf-8") as fh:
                doc = json.load(fh)
        except FileNotFoundError:
            doc = {"sent": []}
        change(doc)
        put(path, json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
    return doc


def add(row, path=None):
    return update(lambda doc: doc.setdefault("sent", []).append(row), path)
