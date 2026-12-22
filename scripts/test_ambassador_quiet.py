#!/usr/bin/env python3
"""The quiet-ambassador ladder: 3, 9 and 12 months (Hidde, 2026-12-22).

    python3 scripts/test_ambassador_quiet.py
"""
import contextlib
import datetime
import io
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ambassador
import ambassador_quiet as q
import ours
import reader_mail_replies as replies

D = datetime.date
START = D(2026, 11, 2)


def walk(days, signs=(), held=()):
    """Every night from START; returns [(day number, step)] as if each mail
    went, except on day numbers in `held` (the week's rest)."""
    state, sign, out = {}, START, []
    for n in range(days):
        today = START + datetime.timedelta(days=n)
        if n in signs:
            sign = today
        step, state = q.next_step(state, sign, today)
        if step and n not in held:
            out.append((n, step))
            if step == "goodbye":
                break
            state = {**state, step: today.isoformat()}
    return out


assert walk(500) == [(91, "hello"), (274, "ask"), (365, "goodbye")]
assert walk(90) == []
# A sign after any mail starts the whole count again.
assert walk(400, signs=(300,)) == [(91, "hello"), (274, "ask"), (391, "hello")]
# A held question moves the goodbye; a held goodbye moves itself.
assert walk(500, held=range(274, 300)) == [(91, "hello"), (300, "ask"), (390, "goodbye")]
assert walk(500, held=range(365, 370))[-1] == (370, "goodbye")
# Already quiet for a year when this starts: still the hello first.
assert q.next_step({}, D(2025, 1, 1), D(2026, 12, 22))[0] == "hello"

# The mails: one question at most, no chores, their answer is filed.
ambassador._list_link = lambda s: ambassador.BASE_URL + "/" + s
for step in ("hello", "ask", "goodbye"):
    for names in (["Leuven"], ["Calvos", "Vales", "Braga"]):
        subject, body = q.mail_text(step, [n.lower() for n in names], names)
        ok, why = q.text_ok(body)
        assert ok, why
        assert body.count("?") <= 1 and "{" not in body and "photo" not in body
        assert replies.NEW_SUBJECT_RE.match(subject.lower()), subject
assert "badge" not in q.mail_text("hello", ["leuven"], ["Leuven"])[1]

# The whole run, with a fake mailbox and a fake table.
with tempfile.TemporaryDirectory() as root:
    ambassador.FILE = os.path.join(root, "a.json")
    people = {"u1": "2026-11-02", "u2": "2026-11-02", "u3": "2026-11-02"}
    rows = [{"user_id": u, "place_slug": s, "place_name": s.title(), "since": d}
            for (u, d), s in zip(people.items(), ("leuven", "sofia", "pamplona"))]
    rows.append({**rows[0], "place_slug": "gent", "place_name": "Gent"})
    rows.append({"user_id": None, "place_slug": "prague", "place_name": "Prague", "since": "2026-10-05"})
    q._save({"ambassadors": rows, "quiet_by_hand": ["p_u3"], "told": {"x": 1}})
    q.people.accounts = lambda: {"u1": 1}
    q.people.ref = lambda u: "p_" + u
    ours.is_ours = lambda u: False
    sent, revoked, back = [], [], {}
    q.last_signs = lambda uids: ({}, {u: u + "@example.org" for u in uids})
    asked = []
    q.last_replies = lambda due, since: asked.append(set(due)) or back
    q.send_mail = lambda addr, subject, body, ref, creds: sent.append((addr, subject)) or True

    def revoke(uid, slug):
        revoked.append((uid, slug))
        d = q._load()
        d["ambassadors"] = [e for e in d["ambassadors"] if (e["user_id"], e["place_slug"]) != (uid, slug)]
        q._save(d)
    ambassador.revoke = revoke
    for k in ("SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS", "FROM"):
        os.environ["OUTREACH_" + k] = "x"

    def night(n, send=True):
        with contextlib.redirect_stdout(io.StringIO()):
            return q.run(send, START + datetime.timedelta(days=n))
    before = q._load()
    q.APPROVED = False
    assert night(100) == 0 and not sent and q._load() == before, "locked until he approves"
    q.APPROVED = True
    night(100, send=False)
    assert not sent and q._load() == before
    asked.clear()
    night(100)
    night(100)
    assert len(asked) == 1, "one mailbox login a day at most"
    night(101)
    night(120)
    assert len(asked) == 1, "nobody due, no login"
    assert sorted(a for a, _ in sent) == ["u1@example.org", "u2@example.org"], sent  # one each, never u3
    assert ("u1@example.org", "The trees of Leuven and Gent") in sent
    night(274)
    back["u2@example.org"] = (START + datetime.timedelta(days=280)).isoformat()  # "busy now"
    ok_mail, q.send_mail = q.send_mail, lambda *a: False
    night(365)
    assert not revoked, "no goodbye, no badge off"
    q.send_mail = ok_mail
    night(366)
    assert sorted(revoked) == [("u1", "gent"), ("u1", "leuven")], revoked
    assert sent[-1] == ("u1@example.org", "Your ambassador badge for Leuven and Gent"), sent
    doc = q._load()
    assert "p_u1" not in doc["quiet"] and doc["told"] == {"x": 1}
    assert [e["place_slug"] for e in doc["ambassadors"]] == ["sofia", "pamplona", "prague"]
    assert [r["what"] for r in doc["quiet_log"]].count("badge off") == 1
    night(367)
    assert sum(r["place"] == "Pamplona" for r in q._load()["quiet_log"]) == 3, "told once per step"

    # What cannot be read is not silence.
    def broken(*a):
        raise OSError("mailbox")
    q.last_replies = broken
    n = len(sent)
    assert night(900) == 1 and len(sent) == n and len(revoked) == 2
    q.last_replies, q.people.accounts = (lambda *a: {}), (lambda: None)
    assert night(900) == 1 and len(sent) == n and len(revoked) == 2
print("test_ambassador_quiet: ok")
