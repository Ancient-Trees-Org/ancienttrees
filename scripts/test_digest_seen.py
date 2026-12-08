#!/usr/bin/env python3
"""A page built with --keep (the Mac's 02:30 morning package) is never counted
as seen when the next page is built; only a page built for Hidde is.

2026-12-08: the 02:30 build was marked seen at 09:01 and the page opened on two
trees, "waarom staan die 2 bomen er en de rest niet?". Also: Waiting for you
leaves out "none" and work meant for a session.

    python3 scripts/test_digest_seen.py
"""
import datetime
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import show_digest  # noqa: E402
import daily_digest  # noqa: E402


def main():
    tmp = tempfile.mkdtemp()
    show_digest.SEEN_AT = os.path.join(tmp, "seen.json")
    show_digest.BUILT = os.path.join(tmp, "built.json")
    show_digest.OUT = tmp
    json.dump({"seen_at": "2026-12-07T06:00:00"}, open(show_digest.SEEN_AT, "w"))

    # The night build: built_at moves, shown_at stays empty.
    json.dump({"built_at": "2026-12-08T01:40:48", "shown_at": None}, open(show_digest.BUILT, "w"))
    show_digest.mark_seen(auto=True)
    assert show_digest.last_seen() == "2026-12-07T06:00:00", show_digest.last_seen()

    # The filter for Waiting for you.
    for line in ("none.", "a Mac session should reproduce those two walks",
                 "both need a dispatch from a session with workflow rights"):
        assert daily_digest.NOT_FOR_HIDDE.search(line), line
    for line in ("Kenny will propose a day and time for the call.",
                 "once this run is green, build 49 can be archived."):
        assert not daily_digest.NOT_FOR_HIDDE.search(line), line
    print("test_digest_seen ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
