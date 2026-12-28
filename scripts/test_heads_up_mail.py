#!/usr/bin/env python3
"""The ambassador heads-up mail is one question, in Hidde's words (2026-12-20).

    python3 scripts/test_heads_up_mail.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ambassador
from contributor_reply import mailcheck_ok

LIST = "https://ancienttrees.app/baarn"
many = ambassador.heads_up_body("Baarn", ["The Beech", "The Willow"],
                                f"The Beech: {LIST}/beech\nThe Willow: {LIST}/willow", LIST)
one = ambassador.heads_up_body("Baarn", ["The Beech"], f"The Beech: {LIST}/beech", LIST)

assert "since you're Baarn ambassador: 2 new trees have joined the Baarn list" in many
assert "What do you think of the new trees, are they worth the detour?" in many
assert "one new tree, The Beech, has joined the Baarn list" in one
assert "What do you think of the new tree, is it worth the detour?" in one
for body in (many, one):
    assert body.count("?") == 1, "one question, never a list of chores"
    assert "\n- " not in body and "{" not in body
    ok, why = mailcheck_ok(body, app_user=True)
    assert ok, why
if "--show" in sys.argv:
    print(many, one, sep="\n=====\n")

# Every ambassador of a place is told, not only the first (Toronto, 2026-12-21).
ambassador.people.ref = lambda uid: "p_" + uid
two = [{"user_id": "cher"}, {"user_id": "second"},
       {"user_id": None, "linked_user_id": "cher", "display_name": "Cher"}]  # one person, two rows
rec = {"trees": ["t1"]}
ambassador.note_new_trees(rec, ["t2"], two)
assert rec["owed"] == {"p_cher": ["t2"], "p_second": ["t2"]}, rec
rec["owed"].pop("p_cher")  # the first one's mail went
ambassador.note_new_trees(rec, ["t2", "t3"], two)
assert rec["owed"] == {"p_cher": ["t3"], "p_second": ["t2", "t3"]}, rec
ambassador.note_new_trees(rec, [], two + [{"user_id": "late"}])
assert "p_late" not in rec["owed"], "a newcomer starts from the baseline"
ambassador.note_new_trees(rec, [], two[:1])
assert "p_second" not in rec["owed"], "somebody who left is owed nothing"

# And the whole knock, with a fake mailbox: two ambassadors, two mails, then none.
import contextlib
import json
import tempfile

with tempfile.TemporaryDirectory() as root:
    os.makedirs(os.path.join(root, "data", "cities"))
    ambassador.ROOT, ambassador.FILE = root, os.path.join(root, "data", "ambassadors.json")
    with open(os.path.join(root, "data", "cities", "baarn.json"), "w") as fh:
        json.dump({"city": "Baarn", "trees": [{"id": "t1", "name": "Old"}, {"id": "t2", "name": "The Beech"}]}, fh)
    with open(os.path.join(root, "data", "outreach-sent.json"), "w") as fh:
        json.dump({"sent": []}, fh)
    with open(ambassador.FILE, "w") as fh:
        json.dump({"ambassadors": [dict(e, place_slug="baarn") for e in two],
                   "told": {"baarn": {"trees": ["t1"]}}}, fh)
    ambassador.KEY = "test"
    ambassador._tree_urls = lambda: {"t1": "/baarn/old", "t2": "/baarn/beech"}
    ambassador._address = lambda uid: uid + "@example.org"
    for k in ("SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS", "FROM"):
        os.environ["OUTREACH_" + k] = "test@example.org"
    got, refuse = [], {"second@example.org"}

    class Box:
        def send_message(self, msg):
            if msg["To"] in refuse:
                raise RuntimeError("a week's rest")
            got.append(msg["To"])

    ambassador.mailer.connect = lambda *a, **k: contextlib.nullcontext(Box())
    ambassador.heads_up(True)
    assert got == ["cher@example.org"], got
    refuse.clear()  # the week is over: the second one is still told, the first not twice
    ambassador.heads_up(True)
    ambassador.heads_up(True)
    assert got == ["cher@example.org", "second@example.org"], got
    # Their own tree is not told to them, only to the other ambassador (2026-12-28).
    with open(os.path.join(root, "data", "cities", "baarn.json"), "w") as fh:
        json.dump({"city": "Baarn", "trees": [{"id": "t1", "name": "Old"}, {"id": "t2", "name": "The Beech"},
                                              {"id": "t3", "name": "Mine", "photo": {"contributor_user_id": "p_cher"}}]}, fh)
    ambassador._tree_urls = lambda: {"t1": "/baarn/old", "t2": "/baarn/beech", "t3": "/baarn/mine"}
    got.clear()
    ambassador.heads_up(True)
    ambassador.heads_up(True)
    assert got == ["second@example.org"], got
    with open(ambassador.FILE) as fh:
        assert not json.load(fh)["told"]["baarn"]["owed"], "nothing stays waiting"
print("heads-up mail: ok")
