#!/usr/bin/env python3
"""feedback.replied() closes a row once the sender had a reply, and only then.

Hidde, 2026-12-04: three answered mails stayed in the digest's "Open for you"
("hoe houden we goed dit bij zodat we dit niet elke keer hoeven bespreken").
"""
import json
import os
import sys
import tempfile
import types

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feedback  # noqa: E402


def run():
    tmp = tempfile.mkdtemp()
    feedback.LEDGER = os.path.join(tmp, "ledger.json")
    feedback.SENT_LOG = os.path.join(tmp, "sent.json")
    json.dump({"rows": {
        "1": {"status": "needs_hidde", "what": "reply drafted"},
        "2": {"status": "needs_hidde", "what": "reply drafted"},
        "3": {"status": "doubt", "what": "unsure"},
        "4": {"status": "needs_hidde", "what": "answered before they wrote again"},
        "5": {"status": "needs_hidde", "what": "the row names an account, no address"},
    }}, open(feedback.LEDGER, "w"))
    json.dump({"note": "x", "sent": [
        {"date": "2026-12-03", "to": "A@x.org", "outlet": "A, question (reply)", "batch": "reply-a-2026-12-03"},
        {"date": "2026-12-03", "to": "b@x.org", "outlet": "reader (app)", "batch": "sighting-published"},
        {"date": "2026-12-04", "to": "c@x.org", "outlet": "sent by hand", "batch": "sent by hand from Gmail"},
        {"date": "2026-11-01", "to": "d@x.org", "outlet": "sent by hand", "batch": "sent by hand from Gmail"},
    ]}, open(feedback.SENT_LOG, "w"))
    feedback._key = lambda: "k"
    sys.modules["inbox"] = types.SimpleNamespace(get=lambda path, key: {"email": "A@x.org"} if "/users/u5" in path else [
        {"id": 1, "email": "a@x.org", "created_at": "2026-12-03T14:01:00"},
        {"id": 2, "email": "b@x.org", "created_at": "2026-12-03T15:21:00"},
        {"id": 3, "email": "c@x.org", "created_at": "2026-12-03T18:21:00"},
        {"id": 4, "email": "d@x.org", "created_at": "2026-12-02T10:00:00"},
        {"id": 5, "email": None, "user_id": "u5", "created_at": "2026-12-03T09:00:00"},
    ])
    closed = feedback.replied()
    rows = json.load(open(feedback.LEDGER))["rows"]
    assert sorted(closed) == ["1", "3", "5"], closed                      # a reply, any case of address
    assert rows["2"]["status"] == "needs_hidde"                       # an automatic mail answers nothing
    assert rows["4"]["status"] == "needs_hidde"                       # a reply older than their mail
    assert rows["1"]["status"] == "handled" and "send log" in rows["1"]["what"]
    print("test_feedback_replied: ok")


if __name__ == "__main__":
    run()
