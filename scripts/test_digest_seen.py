#!/usr/bin/env python3
"""Only what was on Hidde's screen counts as seen.

2026-12-08: the 02:30 build was marked seen at 09:01 and the page opened on two
trees, "waarom staan die 2 bomen er en de rest niet?". 2026-12-15: 36 reader
photographs were marked seen that no page had ever loaded. So a
page nobody opened marks nothing, whoever built it; an opened page marks what
stood on that page and not what a later build added; and the photographs wait
for the photo page itself. Also: Waiting for you leaves out "none" and work
meant for a session.

    python3 scripts/test_digest_seen.py
"""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import show_digest  # noqa: E402
import daily_digest  # noqa: E402
import looked  # noqa: E402
import sighting_changes  # noqa: E402

A, B = "a" * 8 + "-0000-4000-8000-" + "0" * 12, "b" * 8 + "-0000-4000-8000-" + "0" * 12


def main():
    tmp = tempfile.mkdtemp()
    show_digest.SEEN_AT = os.path.join(tmp, "seen.json")
    show_digest.OUT = tmp
    looked.LOG = os.path.join(tmp, "server.log")
    looked.PAGES = os.path.join(tmp, "pages")
    sighting_changes.FILE = os.path.join(tmp, "shown.json")
    # reader_photos itself needs the database key; here only what it is told.
    marked = []
    sys.modules["reader_photos"] = type("R", (), {"mark": staticmethod(marked.extend)})

    def log(line):
        with open(looked.LOG, "a") as fh:
            fh.write('127.0.0.1 - - [15/Dec/2026 08:55:34] "GET %s HTTP/1.1" 404 -\n' % line)

    start = "2026-12-07T06:00:00"
    json.dump({"seen_at": start}, open(show_digest.SEEN_AT, "w"))
    looked.write_page("2026-12-08T01:40:48", {A: "one"}, [A], kept=True)   # the night build
    looked.write_page("2026-12-08T08:00:00", {A: "two", B: "new"}, [A, B])  # built for him

    # No log at all, then a page fetched but never 20 seconds on screen.
    show_digest.mark_seen(auto=True)
    log("/digest.html")
    log("/digest.html?check")
    show_digest.mark_seen(auto=True)
    assert show_digest.last_seen() == start, show_digest.last_seen()
    assert sighting_changes.load() == {} and marked == []

    # He opened the night build: what the later build added stays new.
    log("/looked?page=20261208014048")
    show_digest.mark_seen(auto=True)
    assert show_digest.last_seen() == "2026-12-08T01:40:48"
    assert sighting_changes.load() == {A: "one"}, sighting_changes.load()
    assert marked == [], "the digest page never marks photographs by itself"

    # Then the later one.
    log("/looked?page=20261208080000")
    show_digest.mark_seen(auto=True)
    assert sighting_changes.load() == {A: "two", B: "new"}
    show_digest.mark_seen(auto=True)  # and nothing moves back on a second run
    assert show_digest.last_seen() == "2026-12-08T08:00:00"

    # "Ik heb het gezien": his word is enough, photographs included, and it
    # means the page built for him, not a later night build.
    looked.write_page("2026-12-09T08:00:00", {}, [A, B])
    looked.write_page("2026-12-10T01:40:00", {}, ["night only"], kept=True)
    show_digest.mark_seen()
    assert show_digest.last_seen() == "2026-12-09T08:00:00"
    assert marked == [A, B], marked

    log("/looked?photo=" + A)
    assert looked.seen_photos() == {A}
    # Both pages carry the report, and the number survives the page's % format.
    assert "/looked?page=20261208014048" in looked.PAGE_JS % looked.number("2026-12-08T01:40:48")
    # A page a session left open behind a closed pane reports nothing: both
    # wait for a real hand, and for a page not opened with ?check.
    for js in (looked.PAGE_JS, looked.PHOTO_JS):
        assert "isTrusted" in js and "hand(function" in js and "check" in js
    here = os.path.dirname(os.path.abspath(__file__))
    for name, part in (("show_digest.py", "looked.PAGE_JS"), ("reader_photos.py", "looked.PHOTO_JS")):
        assert part in open(os.path.join(here, name), encoding="utf-8").read(), name

    # A "could not tell which tree" we settled is no open question.
    why = "report: could not tell which tree"
    unsure = [{"tree": t, "why": why, "created_at": "2026-12-24"} for t in ("NEW", "AGAIN", "OPEN")]
    kept, new = daily_digest.settle_unsure(unsure + [{"why": "wrong age"}],
                                           {"again": {"status": "duplicate"}, "open": {"status": "lead"}}, {"new"})
    assert [r.get("tree") for r in kept] == ["OPEN", None] and new == ["2026-12-24"], (kept, new)

    # A version people already run is not waiting for him.
    aab, ipa = "drag `ancient-trees-0.1.1-19.aab` into it, then 20%.", "archiving and uploading 1.1.1. Nothing was uploaded."
    gone = daily_digest.already_released
    assert not gone(aab, {"android": 17, "ios": (1, 0, 9)}) and not gone(ipa, {"android": 17, "ios": (1, 0, 9)})
    assert gone(aab, {"android": 19}) and gone(ipa, {"ios": (1, 1, 1)}) and not gone(aab, {}) and not gone(ipa, {})

    # The filter for Waiting for you.
    for line in ("none.", "a Mac session should reproduce those two walks",
                 "both need a dispatch from a session with workflow rights",
                 "this is the third Demo upload today, so one of our app tests still uploads for real",
                 "An Android test sends photographs, trees and notes to production.",
                 "paste supabase/visitors-skip-signs.sql.** (done 2026-12-28)"):
        assert daily_digest.NOT_FOR_HIDDE.search(line), line
    for line in ("Kenny will propose a day and time for the call.",
                 "once this run is green, build 49 can be archived.",
                 "archiving and uploading 1.1.1. Nothing was uploaded."):
        assert not daily_digest.NOT_FOR_HIDDE.search(line), line
    # A form tree the judge settled never reads "open" (2027-01-01).
    said = show_digest.tip_verdicts([{"id": "tip:1", "verdict": "publish"}, {"id": "lead:tip-2", "verdict": "lead"},
                                     {"id": "tip:1", "verdict": "hold"}, {"id": "sight:3", "verdict": "publish"}])
    assert said == {"1": "on the page", "2": "kept as a lead"}, said
    print("test_digest_seen ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
