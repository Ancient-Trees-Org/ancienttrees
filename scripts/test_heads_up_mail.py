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
print("heads-up mail: ok")
