#!/usr/bin/env python3
"""heavy_lock: one holder at a time, a stale lock is free, only the holder frees it."""
import datetime
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import heavy_lock as h  # noqa: E402


def main():
    with tempfile.TemporaryDirectory() as d:
        h.LOCK = pathlib.Path(d) / "heavy-lock.json"
        assert h.holder() is None
        assert h.take("release-check", 1)
        assert h.holder() == "release-check"
        assert not h.take("qa", 1), "a second job got the Mac while the release check held it"
        assert h.take("release-check", 1), "the holder could not extend its own lock"
        assert not h.free("qa") and h.holder() == "release-check", "another job freed the release check's lock"
        assert h.free("release-check") and h.holder() is None
        # A holder that died: its time passes and the lock is free again.
        past = (datetime.datetime.now() - datetime.timedelta(minutes=1)).isoformat(timespec="seconds")
        h.LOCK.write_text(json.dumps({"who": "qa", "until": past}))
        assert h.holder() is None and h.take("release-check", 1)
        # Waiting gives up at its time instead of hanging the night.
        h.free("release-check")
        assert h.take("qa", 1)
        assert not h.wait("release-check", 1, give_up=datetime.datetime.now(), every=0)
    print("heavy_lock: ok")


if __name__ == "__main__":
    main()
