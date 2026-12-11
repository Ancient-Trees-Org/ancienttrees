#!/usr/bin/env python3
"""The Mac's night shift: which parts are done, the evening list, the morning page.

Hidde, 2026-12-07 ("Ja, bouw het"): "during the night the daily digest is
already run, so when I ask for it in the morning it's ready", heavy tests
asked for in the evening and finished by morning, and the inbox read with a
draft for every open mail, "instead of me asking every day". And: "als hij dan
faalt, ben ik gelijk de lul. Dus heb je misschien een soort van reserve-run
nodig."

So the night is several small scheduled tasks on the Mac (Claude app,
~/.claude/scheduled-tasks/nacht-*), never one big one, each leaving a marker:

    02:30  nacht-ochtendpakket   digest page, readers to inspect, inbox + drafts
    03:00  nacht-qa              Mac-only tests (iOS red in CI) and the evening list
    05:30  nacht-bewaker         reruns whatever has no ok marker, once
    07:00  nacht-ochtendpagina   builds the morning page, notifies him

and the session start (scripts/brief.py) says so when the morning package is
missing after 07:00, so the last reserve is a session that runs it at once.

    python3 scripts/night_shift.py --mark ochtendpakket ok "12 mails, 5 drafts"
    python3 scripts/night_shift.py --mark qa fail "simulator would not boot"
    python3 scripts/night_shift.py --status      # exit 1 when a part is not ok
    python3 scripts/night_shift.py --todo        # parts the watcher should (re)run
    python3 scripts/night_shift.py --add "releasekeuring iOS"   # the evening list
    python3 scripts/night_shift.py --queue       # open items, numbered
    python3 scripts/night_shift.py --done 1 "green, report in out/release-check/..."
    python3 scripts/night_shift.py --morning     # build the morning page

Everything lives in out/night/ (never committed: the mail part quotes people).
A night belongs to the morning after it: anything from 12:00 on counts for the
next day's page. The page is served by `preview_start {name: "morning"}` at
http://127.0.0.1:8827/night/<date>/morning.html, next to /digest/ and /inspect/.
"""
import argparse
import datetime
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NIGHT = os.path.join(ROOT, "out", "night")
QUEUE = os.path.join(NIGHT, "queue.json")
PARTS = ["ochtendpakket", "qa", "pers"]  # what the watcher checks, in order (pers: the press machine, 2026-12-11)
TRIES = 2                                # the first run plus one from the watcher
URL = "http://127.0.0.1:8827/night/%s/morning.html"


def night_date(now=None):
    """The morning this night belongs to: from noon on, it is tomorrow's."""
    now = now or datetime.datetime.now()
    day = now.date()
    if now.hour >= 12:
        day += datetime.timedelta(days=1)
    return day.isoformat()


def folder(day=None):
    path = os.path.join(NIGHT, day or night_date())
    os.makedirs(path, exist_ok=True)
    return path


def read_json(path, default):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def marker(part, day=None):
    return read_json(os.path.join(folder(day), part + ".json"), None)


def mark(part, status, note, day=None):
    path = os.path.join(folder(day), part + ".json")
    old = read_json(path, {}) or {}
    tries = old.get("tries") or 0
    if status == "running" or old.get("status") != "running":
        tries += 1   # a try starts with "running", or with the result when nothing said running
    if status == "running":
        note = note or "started"
    write_json(path, {"part": part, "status": status, "note": note, "tries": tries,
                      "at": datetime.datetime.now().isoformat(timespec="minutes")})
    return tries


def status_lines(day=None):
    lines, bad = [], 0
    for part in PARTS:
        m = marker(part, day)
        if not m:
            lines.append("%-14s missing" % part)
            bad += 1
        else:
            if m.get("status") != "ok":
                bad += 1
            lines.append("%-14s %s at %s (try %s): %s" % (
                part, m.get("status"), m.get("at", "?")[11:], m.get("tries"), m.get("note", "")))
    return lines, bad


def todo(day=None):
    """Parts without an ok marker that still have a try left. A part marked
    running is left alone: a release check legitimately runs until 06:45, and
    a second copy beside it would fight over the one simulator."""
    out = []
    for part in PARTS:
        m = marker(part, day)
        if m and m.get("status") == "running":
            continue
        if not m or (m.get("status") != "ok" and (m.get("tries") or 0) < TRIES):
            out.append(part)
    return out


def load_queue():
    return read_json(QUEUE, {"items": []})


def add(text):
    q = load_queue()
    q["items"].append({"text": text, "added": datetime.datetime.now().isoformat(timespec="minutes"),
                       "status": "open"})
    write_json(QUEUE, q)


def open_items(q=None):
    q = q or load_queue()
    return [(i + 1, it) for i, it in enumerate(q["items"]) if it.get("status") == "open"]


def done(n, result, status="done"):
    q = load_queue()
    item = q["items"][n - 1]
    item.update({"status": status, "result": result, "night": night_date(),
                 "finished": datetime.datetime.now().isoformat(timespec="minutes")})
    write_json(QUEUE, q)


def md_to_html(text):
    """Headings, lists, links and paragraphs; everything else escaped as typed."""
    out, para = [], []

    def flush():
        if para:
            out.append("<p>%s</p>" % "<br>".join(para))
            para.clear()

    def inline(s):
        s = html.escape(s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
        s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
        return s

    for line in text.splitlines():
        h = re.match(r"^(#{1,4})\s+(.*)", line)
        if h:
            flush()
            n = min(len(h.group(1)) + 1, 4)
            out.append("<h%d>%s</h%d>" % (n, inline(h.group(2)), n))
        elif line.strip().startswith("> "):
            flush()
            out.append("<blockquote>%s</blockquote>" % inline(line.strip()[2:]))
        elif re.match(r"^\s*[-*] ", line):
            flush()
            out.append("<li>%s</li>" % inline(re.sub(r"^\s*[-*] ", "", line)))
        elif not line.strip():
            flush()
        else:
            para.append(inline(line))
    flush()
    return "\n".join(out)


def section_file(day, name):
    path = os.path.join(folder(day), name)
    if os.path.exists(path):
        with open(path) as f:
            return f.read()
    return None


def morning(day=None):
    day = day or night_date()
    lines, bad = status_lines(day)
    parts = ['<!doctype html><meta charset="utf-8"><title>Ochtend %s</title>' % day,
             "<style>body{font:16px/1.5 -apple-system,system-ui,sans-serif;max-width:760px;"
             "margin:32px auto;padding:0 16px;color:#1d2a20}h1{font-size:26px}h2{margin-top:36px;"
             "border-top:1px solid #d9dfd6;padding-top:20px}blockquote{margin:8px 0;padding:8px 12px;"
             "background:#f3f5f0;border-left:3px solid #8aa37b}.bad{background:#fdecea;padding:12px 16px;"
             "border-radius:8px}.ok{color:#4f6b45}li{margin:4px 0}</style>",
             "<h1>Ochtend %s</h1>" % day]
    if bad:
        parts.append('<div class="bad"><b>Niet alles is gelukt vannacht.</b><br>%s</div>'
                     % "<br>".join(html.escape(l) for l in lines))
    else:
        parts.append('<p class="ok">Alles van vannacht is klaar.</p>')
    parts.append('<p><a href="/digest/index.html">Digest</a> &middot; '
                 '<a href="/inspect/index.html">Bomen van lezers om te bekijken</a></p>')
    for title, name in [("Wat jou nodig heeft", "needs-you.md"), ("Mail", "mail.md"),
                        ("Tests", "qa.md")]:
        body = section_file(day, name)
        parts.append("<h2>%s</h2>" % title)
        parts.append(md_to_html(body) if body else "<p>Niets geschreven.</p>")
    q = load_queue()
    finished = [it for it in q["items"] if it.get("night") == day]
    still = open_items(q)
    if finished or still:
        parts.append("<h2>Nachtlijst</h2>")
        for it in finished:
            parts.append("<li><b>%s</b> (%s): %s</li>" % (html.escape(it["text"]), it["status"],
                                                          html.escape(it.get("result", ""))))
        for n, it in still:
            parts.append("<li><b>%s</b>: nog open</li>" % html.escape(it["text"]))
    path = os.path.join(folder(day), "morning.html")
    with open(path, "w") as f:
        f.write("\n".join(parts) + "\n")
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mark", nargs=3, metavar=("PART", "STATUS", "NOTE"))
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--todo", action="store_true")
    ap.add_argument("--add")
    ap.add_argument("--queue", action="store_true")
    ap.add_argument("--done", nargs=2, metavar=("N", "RESULT"))
    ap.add_argument("--failed", nargs=2, metavar=("N", "WHY"))
    ap.add_argument("--morning", action="store_true")
    ap.add_argument("--day", help="YYYY-MM-DD, default the coming morning")
    a = ap.parse_args()

    if a.mark:
        part, status, note = a.mark
        if part not in PARTS:
            sys.exit("unknown part %r; parts: %s" % (part, ", ".join(PARTS)))
        if status not in ("ok", "fail", "running"):
            sys.exit("status is running, ok or fail")
        print("%s %s (try %d)" % (part, status, mark(part, status, note, a.day)))
    elif a.status:
        lines, bad = status_lines(a.day)
        print("night of %s" % (a.day or night_date()))
        print("\n".join(lines))
        sys.exit(1 if bad else 0)
    elif a.todo:
        print("\n".join(todo(a.day)) or "nothing to rerun")
    elif a.add:
        add(a.add)
        print("on the night list: %s" % a.add)
    elif a.queue:
        items = open_items()
        print("\n".join("%d. %s (added %s)" % (n, it["text"], it["added"]) for n, it in items)
              or "the night list is empty")
    elif a.done:
        done(int(a.done[0]), a.done[1])
    elif a.failed:
        done(int(a.failed[0]), a.failed[1], status="failed")
    elif a.morning:
        path = morning(a.day)
        print(path)
        print(URL % (a.day or night_date()))
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
