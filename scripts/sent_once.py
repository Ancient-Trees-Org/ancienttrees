"""One mail, once: the send log as the private store holds it NOW, read just
before a mail to a reader goes and written back just after it.

2026-12-06 (Hidde: "Ja, zet ze dicht"), after a look at the send log:
- a run and a session on the Mac each sent the Horn-Lehe welcome on
  2026-11-28, because the log went back to the private store only at the end
  of a whole step, so the other side read an old copy;
- a run's ledger in git (photo-live-mailed.json and the like) was lost when its
  push failed, and the same photo mail went again the next day (2026-11-23 and
  24, 2026-11-28 and 29). The send log in the private store had the mail all
  along, and nobody read it.

So every automatic mail to a reader asks `check()` first and calls `record()`
after a successful send. `check()` answers:
  "send"  nothing in the log says this mail went;
  "sent"  this address already had this subject (for this `ref` when given,
          a sighting or feedback id), so it is not sent again;
  "blind" the private store cannot be read: nothing is sent, as with a failed
          pull (scripts/private_store.py).
`record()` appends the row to the local log and pushes that one file at once.

    python3 scripts/test_sent_once.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SENT = "data/outreach-sent.json"
SENT_PATH = os.path.join(ROOT, SENT)


def fresh_rows():
    """The send log's rows as the private store holds them now, or None."""
    try:
        import private_store
        got = private_store.remote([SENT]).get(SENT)
    except BaseException:  # private_store exits without a key
        return None
    if not got:
        return None
    try:
        return json.loads(got).get("sent", [])
    except ValueError:
        return None


def already(rows, addr, subject, ref=None):
    """True when `rows` hold this subject to this address (and this ref, if given)."""
    a = (addr or "").strip().lower()
    for r in rows or []:
        if (r.get("to") or "").strip().lower() != a or r.get("subject") != subject:
            continue
        if ref is None or str(r.get("sighting_id") or "") == str(ref):
            return True
    return False


def check(addr, subject, ref=None, rows=None):
    rows = fresh_rows() if rows is None else rows
    if rows is None:
        return "blind"
    # The local copy too: a mail this machine sent but could not push yet.
    try:
        local = json.load(open(SENT_PATH, encoding="utf-8")).get("sent", [])
    except (OSError, ValueError):
        local = []
    return "sent" if already(rows, addr, subject, ref) or already(local, addr, subject, ref) else "send"


def record(row, push=True):
    """Append `row` to the send log here and push the log to the private store now."""
    try:
        doc = json.load(open(SENT_PATH, encoding="utf-8"))
    except (OSError, ValueError):
        doc = {"sent": []}
    doc.setdefault("sent", []).append(row)
    with open(SENT_PATH, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    if push:
        try:
            import private_store
            private_store.push(only=[SENT])
        except BaseException as e:  # the step's own push at the end still sends it
            print(f"sent_once: send log not pushed now ({e.__class__.__name__}); the step's push follows")
