"""Stop hook: Hidde's word on a reader's tree is filed before the turn ends.

Hidde, 2026-11-26, after the Tsagarada plane came back on his list for the
third time: "maar je moet het onthouden als ik ooit reageer", and "je kunt er
niet vanuit gaan als ik nooit op een boom heb gereageerd dat het akkoord is".
The page remembers what it showed him (`shown` in data/judgements.json), but
only a session can hear his answer, and sessions forgot to file it. So in a
session that showed him the trees (its transcript ran inspect_readers.py or
show_digest.py), every time he has written something new and a tree shown to
him in the last three days still has no answer, the turn is held once with
the list: file what he said with judgement.py --feedback, or carry on when
he said nothing about them. Silence is never filed as agreement.

Once per message of his (the marker in out/tmp/), never twice in a row
(`stop_hook_active`), and silent when anything goes wrong.

ONCE PER TREE, THEN ONLY WHEN HE NAMES IT (Hidde, 2026-11-29: "can you stop
mentioning this in every conversation", after the Copenhagen cycad was named
under every reply of an Android session): a tree is listed the first time it
is open in a session; after that the turn is held again only when his new
message names its city or a word of its name, or a newly shown tree is open."""
import datetime
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main_checkout(here=HERE):
    """The main checkout, also when this runs from a worktree under .claude/worktrees/.

    ONE ROOT FOR EVERY WORKTREE (2026-12-02, the Warsaw maple listed twice in one
    session): a session that moved into a worktree read its own copy of
    judgements.json and kept its own marker, so a tree already asked about was
    asked again, and an answer filed in the main checkout was not seen."""
    marker = os.sep + os.path.join(".claude", "worktrees") + os.sep
    i = here.find(marker)
    return here[:i] if i >= 0 else here


ROOT = main_checkout()
DAYS = 3


def commands_run(path):
    """Every shell command the session itself ran (Bash tool calls), one per line.

    ONLY WHAT RAN COUNTS (2026-12-02, Hidde: "why does this turn up in every
    conv"): the hook looked for inspect_readers.py or show_digest.py anywhere in
    the transcript, and CLAUDE.md, loaded into every session, names both, so
    every session counted as one that had shown him the trees."""
    out = []
    for line in open(path, encoding="utf-8"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") != "assistant":
            continue
        for b in (e.get("message") or {}).get("content") or []:
            if isinstance(b, dict) and b.get("type") == "tool_use":
                cmd = (b.get("input") or {}).get("command")
                if isinstance(cmd, str):
                    out.append(cmd)
    return "\n".join(out)


# The script being run, at the start of a command. A search through the file or a
# line that prints its name shows him nothing.
RAN = re.compile(r"(?:^|[;&|(]|\bdo\b)\s*(?:\w+=\S+\s+)*(?:\S*/)?python3?\s+(?:-\w+\s+)*[\"']?(?:\S*/)?"
                 r"(?:inspect_readers|show_digest)\.py\b", re.M)


def typed(e):
    """True for a message he typed himself.

    NOT EVERY "USER" LINE IS HIS (2026-12-29, "volgens mij een dikke error"): the
    summary written when a conversation gets long and the notices of finished
    background commands are user lines too. The summary named three trees from an
    earlier question, so they were asked again under an answer he had not replied to."""
    if e.get("type") != "user" or e.get("isMeta") or e.get("isCompactSummary") or e.get("isSidechain"):
        return False
    kind = (e.get("origin") or {}).get("kind")
    return kind in (None, "human")


def human_messages(path):
    """(uuid, text) of every message he typed, oldest first."""
    out = []
    for line in open(path, encoding="utf-8"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if not typed(e):
            continue
        c = (e.get("message") or {}).get("content")
        if isinstance(c, list):
            if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c):
                continue
            c = " ".join(b.get("text", "") for b in c if isinstance(b, dict))
        if isinstance(c, str) and c.strip():
            out.append((e.get("uuid") or str(len(out)), c))
    return out


def pending(today=None):
    today = today or datetime.date.today()
    since = (today - datetime.timedelta(days=DAYS)).isoformat()
    rows = json.load(open(os.path.join(ROOT, "data/judgements.json"), encoding="utf-8"))
    out = []
    # A later publish verdict on the same photograph settles an earlier hold
    # (inspect_readers.settled_sightings; the Trephina olive, 2026-12-11).
    settled = {str(j.get("id", "")).split(":", 1)[-1].lower()
               for j in rows.get("judgements", []) if j.get("verdict") == "publish"}
    for j in rows.get("judgements", []):
        if j.get("hidde"):
            continue
        if j.get("verdict") != "publish" and str(j.get("id", "")).split(":", 1)[-1].lower() in settled:
            continue
        if any(str(d) >= since for d in (j.get("shown") or [])):
            out.append(j)
    return out


def names_it(text, j):
    """His message names the tree: its city, or a word of five letters or more of its name."""
    low = text.lower()
    words = [j.get("city") or ""] + re.findall(r"[^\W\d_]{5,}", j.get("tree") or "")
    common = {"ancient", "great", "giant", "tree", "trees", "house", "garden", "church", "park"}
    return any(w and w.lower() not in common and re.search(r"\b%s\b" % re.escape(w.lower()), low) for w in words)


def read_marker(raw):
    """{"last": uuid of his message last handled, "asked": ids already listed}; an old plain marker is a uuid."""
    try:
        m = json.loads(raw)
        if isinstance(m, dict):
            return {"last": m.get("last", ""), "asked": list(m.get("asked") or [])}
    except ValueError:
        pass
    return {"last": raw or "", "asked": []}


def decide(event, transcript_text, msgs, rows, marker):
    """The reason to hold the turn, or None. marker is read_marker()'s dict."""
    if isinstance(marker, str):
        marker = read_marker(marker)
    if event.get("stop_hook_active") or not rows or not msgs:
        return None
    if not RAN.search(transcript_text):
        return None
    last, said = msgs[-1]
    if marker["last"] == last:
        return None
    rows = [j for j in rows if j.get("id") not in marker["asked"] or names_it(said, j)]
    if not rows:
        return None
    lines = ["%s  %s (%s), our verdict %s" % (j.get("id"), j.get("tree"), j.get("city") or "?", j.get("verdict"))
             for j in rows]
    return ("Trees shown to Hidde in the last %d days with no answer filed:\n%s\n\n"
            "If anything he wrote in this conversation is his word on one of them, file it now, "
            "his own words: python3 scripts/judgement.py --feedback <id> \"<his words>\" agreed "
            "(leave off agreed when he overrules us). Never file silence as agreement. "
            "If he said nothing about them, just finish." % (DAYS, "\n".join(lines)))


def main():
    try:
        event = json.load(sys.stdin)
        path = event.get("transcript_path") or ""
        if not os.path.exists(path):
            return
        text = commands_run(path)
        msgs = human_messages(path)
        rows = pending()
        mpath = os.path.join(ROOT, "out/tmp", "verdict-stop-%s.txt" % (event.get("session_id") or "x"))
        marker = read_marker(open(mpath).read().strip() if os.path.exists(mpath) else "")
        reason = decide(event, text, msgs, rows, marker)
        if not reason:
            return
        os.makedirs(os.path.dirname(mpath), exist_ok=True)
        asked = sorted(set(marker["asked"]) | {j.get("id") for j in rows})
        open(mpath, "w").write(json.dumps({"last": msgs[-1][0], "asked": asked}))
        print(json.dumps({"decision": "block", "reason": reason}))
    except Exception:
        return


if __name__ == "__main__":
    main()
