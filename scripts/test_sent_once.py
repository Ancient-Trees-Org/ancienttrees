"""The four mail holes of 2026-12-06, each closed.

1+2. sent_once.check() says "sent" for a mail the send log already holds, and
     "blind" (send nothing) when the private store cannot be read. Replayed on
     the real send log when this machine has it: the photo mails repeated on
     2026-11-24 and 2026-11-29, and the Horn-Lehe welcome of 2026-11-28.
3.   The photo-live mail leaves out a sighting that became a new tree (The
     Master Oak, mailed as a tree on 12-04 and as a photo on 12-05).
4.   The "on the site now" template is not sent for a tree the congratulation
     covers.

    python3 scripts/test_sent_once.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contributor_reply  # noqa: E402
import sent_once  # noqa: E402
import tree_approved  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def unit():
    rows = [{"to": "A@x.org", "subject": "Your photo is on the page of X", "sighting_id": "s1"},
            {"to": "b@x.org", "subject": "Looking after Horn-Lehe"}]
    assert sent_once.already(rows, "a@x.org", "Your photo is on the page of X", "s1")
    assert not sent_once.already(rows, "a@x.org", "Your photo is on the page of X", "s2")
    assert not sent_once.already(rows, "c@x.org", "Your photo is on the page of X", "s1")
    assert sent_once.already(rows, "b@x.org", "Looking after Horn-Lehe")
    real = sent_once.fresh_rows
    try:
        sent_once.fresh_rows = lambda: None
        assert sent_once.check("a@x.org", "anything") == "blind"
    finally:
        sent_once.fresh_rows = real


def replay():
    """The old doubles, against the log as it stood before each second copy."""
    path = os.path.join(ROOT, "data", "outreach-sent.json")
    if not os.path.exists(path):
        print("  (no send log on this machine, replay skipped)")
        return
    rows = json.load(open(path, encoding="utf-8"))["sent"]
    cases = [("1bd94bb4", "2026-11-24", "sighting-published"),
             ("434147d1", "2026-11-29", "sighting-published"),
             (None, "2026-11-28", "ambassador-welcome")]
    for pref, day, batch in cases:
        # the LAST copy on that day is the second one
        for i in range(len(rows) - 1, -1, -1):
            r = rows[i]
            if r.get("batch") != batch or r.get("date") != day:
                continue
            if pref and not str(r.get("sighting_id") or "").startswith(pref):
                continue
            if batch == "ambassador-welcome" and "Horn-Lehe" not in r.get("subject", ""):
                continue
            before = rows[:i]
            ref = r.get("sighting_id") if pref else None
            assert sent_once.already(before, r["to"], r["subject"], ref), (pref, day)
            break
        else:
            raise AssertionError(f"case {pref or batch} {day} not found in the send log")


def photo_after_tree():
    sids = tree_approved.lead_sightings()
    assert "e9916415-757b-4d0c-a276-76df57f500a3" in sids, "The Master Oak is a new-tree sighting"


def template_after_congratulation():
    covered = {"tip-1201", "0d0eb3f0-bfe3-4863-8bdf-d594e43512b8"}
    assert contributor_reply.congratulated_elsewhere({"kind": "tree", "id": 1201}, covered)
    assert contributor_reply.congratulated_elsewhere(
        {"kind": "tree", "id": 9, "tree": "0D0EB3F0-BFE3-4863-8BDF-D594E43512B8"}, covered)
    assert not contributor_reply.congratulated_elsewhere({"kind": "tree", "id": 1202}, covered)
    assert not contributor_reply.congratulated_elsewhere({"kind": "correction", "id": 1201}, covered)
    assert not contributor_reply.congratulated_elsewhere(
        {"kind": "tree", "id": 1201, "_table": "tree_reports"}, covered)


def main():
    unit()
    replay()
    photo_after_tree()
    template_after_congratulation()
    print("test_sent_once: ok")


if __name__ == "__main__":
    main()
