"""The four mail holes of 2026-12-06, each closed.

1+2. sent_once.check() says "sent" for a mail the send log already holds, and
     "blind" (send nothing) when the private store cannot be read. Replayed on
     the real send log when this machine has it: the photo mails repeated on
     2026-11-24 and 2026-11-29, and the Horn-Lehe welcome of 2026-11-28.
3.   The photo-live mail leaves out a sighting that became a new tree (The
     Master Oak, mailed as a tree on 12-04 and as a photo on 12-05).
4.   The "on the site now" template is not sent for a tree the congratulation
     covers.
5.   (2026-12-29) One reader refused by the 36-hour guard waits; the readers
     after them in the queue still get their answer.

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


def one_refusal_does_not_stop_the_rest():
    """2026-12-29: a second question under the same subject was refused, and the
    run ended there; two other readers waited behind it all evening."""
    import contextlib
    import io
    import tempfile
    from unittest import mock
    text = "Thanks for the oak!\n\nCan it be seen from a street or path?\n\nThanks again,\nAncient Trees\n"
    rows = [{"id": n, "kind": "tree", "email": a, "tree": "The Oak", "why": "", "outcome": "open_question",
             "reply_text": text, "replied_at": None} for n, a in ((1, "a@example.org"), (2, "b@example.org"))]
    stamped, sent = [], []

    def supa(path, key, method="GET", body=None):
        if method == "PATCH":
            stamped.append(path)
            return None
        if path.startswith("/rest/v1/submissions?"):
            return rows
        return {"users": []} if "/admin/users" in path else []

    class Server:
        def send_message(self, msg, recent_ok=None):
            if msg["To"] == "a@example.org":
                raise contributor_reply.mailer.SentByAnotherRun("already got it; not sent twice")
            sent.append(msg["To"])

        def quit(self):
            pass

    env = {"SUPABASE_SERVICE_KEY": "x", "OUTREACH_SMTP_HOST": "h", "OUTREACH_SMTP_PORT": "1",
           "OUTREACH_SMTP_USER": "u", "OUTREACH_SMTP_PASS": "p", "OUTREACH_FROM": "info@ancienttrees.app"}
    with tempfile.TemporaryDirectory() as tmp:
        log = os.path.join(tmp, "sent.json")
        json.dump({"sent": []}, open(log, "w"))
        with mock.patch.object(contributor_reply, "supa", supa), \
                mock.patch.object(contributor_reply, "SENT_PATH", log), \
                mock.patch.object(contributor_reply, "HEALTH_PATH", os.path.join(tmp, "health.json")), \
                mock.patch.object(contributor_reply.mailer, "connect", lambda *a, **k: Server()), \
                mock.patch.dict(os.environ, env), mock.patch.object(sys, "argv", ["x", "--send"]), \
                contextlib.redirect_stdout(io.StringIO()):
            contributor_reply.main()
    assert sent == ["b@example.org"], sent
    assert len(stamped) == 1 and "id=eq.2" in stamped[0], stamped


def main():
    unit()
    replay()
    photo_after_tree()
    template_after_congratulation()
    one_refusal_does_not_stop_the_rest()
    print("test_sent_once: ok")


if __name__ == "__main__":
    main()
