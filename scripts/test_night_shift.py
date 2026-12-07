#!/usr/bin/env python3
"""night_shift.py: a night belongs to the morning after it, the watcher reruns a
failed part once and never twice, and the morning page leads with what failed."""
import datetime
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import night_shift as ns  # noqa: E402


def main():
    tmp = tempfile.mkdtemp()
    ns.NIGHT = tmp
    ns.QUEUE = os.path.join(tmp, "queue.json")
    day = "2026-12-08"

    late = datetime.datetime(2026, 12, 7, 23, 30)
    early = datetime.datetime(2026, 12, 8, 3, 0)
    assert ns.night_date(late) == day, ns.night_date(late)
    assert ns.night_date(early) == day, ns.night_date(early)

    assert ns.todo(day) == ["ochtendpakket", "qa"]
    ns.mark("ochtendpakket", "ok", "5 drafts", day)
    ns.mark("qa", "running", "", day)
    assert ns.todo(day) == [], "a running part is never started twice"
    ns.mark("qa", "fail", "simulator hung", day)
    assert ns.marker("qa", day)["tries"] == 1, "running then fail is one try"
    assert ns.todo(day) == ["qa"], ns.todo(day)
    ns.mark("qa", "running", "", day)
    ns.mark("qa", "fail", "hung again", day)
    assert ns.todo(day) == [], "a part that failed twice is reported, not rerun forever"
    lines, bad = ns.status_lines(day)
    assert bad == 1 and "hung again" in lines[1]

    ns.add("releasekeuring iOS")
    ns.add("appsweep")
    assert [n for n, _ in ns.open_items()] == [1, 2]
    ns.done(1, "green")
    assert [n for n, _ in ns.open_items()] == [2]

    with open(os.path.join(ns.folder(day), "mail.md"), "w") as f:
        f.write("## Anna <script>\n> her words\n- a **draft**\n")
    page = open(ns.morning(day)).read()
    assert page.index("Niet alles is gelukt") < page.index("<h2>Mail</h2>")
    assert "&lt;script&gt;" in page and "<script>" not in page
    assert "<blockquote>her words</blockquote>" in page and "<b>draft</b>" in page
    print("test_night_shift: ok")


if __name__ == "__main__":
    main()
