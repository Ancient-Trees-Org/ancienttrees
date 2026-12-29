"""python3 scripts/hooks/test_verdict_stop.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verdict_stop as v

ROW = {"id": "lead:tip-1", "tree": "A plane", "city": "X", "verdict": "hold", "shown": ["2026-11-26"]}
MSGS = [("u1", "dd"), ("u2", "deze is doorgestuurd")]
SHOWN = "python3 scripts/inspect_readers.py"

# He wrote something new after seeing the list: the turn is held, with the id.
r = v.decide({}, SHOWN, MSGS, [ROW], "")
assert r and "lead:tip-1" in r and "Never file silence" in r, r
# Same message already handled: no second hold.
assert v.decide({}, SHOWN, MSGS, [ROW], "u2") is None
# Already held once this stop: never loops.
assert v.decide({"stop_hook_active": True}, SHOWN, MSGS, [ROW], "") is None
# Nothing open, or a session that never showed him the trees: quiet.
assert v.decide({}, SHOWN, MSGS, [], "") is None
assert v.decide({}, "other work", MSGS, [ROW], "") is None
# Listed once this session: a later message about something else stays quiet ...
ASKED = {"last": "u2", "asked": ["lead:tip-1"]}
MORE = MSGS + [("u3", "is build 9 klaar?")]
assert v.decide({}, SHOWN, MORE, [ROW], ASKED) is None
# ... but a message naming its city or its name holds the turn again.
assert v.decide({}, SHOWN, MSGS + [("u3", "die plane mag live")], [ROW], ASKED)
CPH = {"id": "sight:c", "tree": "The Ancient Cycad of the Palm House", "city": "Copenhagen", "verdict": "hold", "shown": ["2026-11-27"]}
assert v.decide({}, SHOWN, MORE, [CPH], {"last": "u2", "asked": ["sight:c"]}) is None
assert v.decide({}, SHOWN, MSGS + [("u3", "copenhagen cycad is prima")], [CPH], {"last": "u2", "asked": ["sight:c"]})
assert v.decide({}, SHOWN, MSGS + [("u3", "the house is done")], [CPH], {"last": "u2", "asked": ["sight:c"]}) is None
# A newly shown tree is listed even when another was asked already.
assert v.decide({}, SHOWN, MORE, [ROW, CPH], ASKED)
# An old plain-uuid marker still works.
assert v.decide({}, SHOWN, MSGS, [ROW], "u2") is None

# ONLY A COMMAND THAT RAN COUNTS (2026-12-02): CLAUDE.md names both scripts and
# is in every transcript, so a session that only loaded it is not one that showed him trees.
import json
import tempfile
with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as f:
    f.write(json.dumps({"type": "user", "message": {"content": "<system-reminder>CLAUDE.md: run python3 scripts/inspect_readers.py</system-reminder>"}}) + "\n")
    f.write(json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Bash", "input": {"command": "./gradlew test"}}]}}) + "\n")
assert "inspect_readers.py" not in v.commands_run(f.name)
assert v.decide({}, v.commands_run(f.name), MSGS, [ROW], "") is None
with open(f.name, "a") as g:
    g.write(json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Bash", "input": {"command": "python3 scripts/inspect_readers.py"}}]}}) + "\n")
assert v.decide({}, v.commands_run(f.name), MSGS, [ROW], "")
os.unlink(f.name)
# A worktree reads and marks in the main checkout.
assert v.main_checkout("/r/.claude/worktrees/x") == "/r"
assert v.main_checkout("/r") == "/r"
# SEARCHING THE FILE IS NOT RUNNING IT, AND ONLY HIS OWN MESSAGES COUNT (2026-12-29:
# a session that had grepped the script was held twice, the second time because the
# summary of its own long conversation named the trees).
for ran in ("python3 scripts/inspect_readers.py --open", "cd /r && python3 scripts/show_digest.py",
            "git pull; /usr/bin/python3 -u /r/scripts/inspect_readers.py", "X=1 python3 scripts/show_digest.py | tail -3"):
    assert v.RAN.search(ran), ran
for not_ran in ('grep -n "rest/v1" scripts/inbox.py scripts/inspect_readers.py | head', "sed -n 1,20p scripts/show_digest.py",
                "    if 'inspect_readers.py' in l: print(l)", "python3 scripts/hooks/test_verdict_stop.py"):
    assert not v.RAN.search(not_ran), not_ran
with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as f:
    for e in ({"uuid": "a", "origin": {"kind": "human"}, "message": {"content": "klaar?"}},
              {"uuid": "b", "isCompactSummary": True, "message": {"content": "the Copenhagen cycad"}},
              {"uuid": "c", "origin": {"kind": "task-notification"}, "message": {"content": "Copenhagen done"}},
              {"uuid": "d", "message": {"content": "an older transcript, no origin"}}):
        f.write(json.dumps(dict(e, type="user")) + "\n")
assert [u for u, _ in v.human_messages(f.name)] == ["a", "d"]
os.unlink(f.name)
print("verdict_stop: 26 cases ok")
