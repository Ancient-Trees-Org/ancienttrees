"""An ambassador invitation already in the send log is never sent again.

2026-12-17: two readers (Rome, Emmen) got "Your <place> trees" a second time,
because the "invited" rows of the first send never reached main and
invite_scan read only those. It now reads the send log too.
Run: python3 scripts/test_invite_once.py
"""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ambassador  # noqa: E402


def main():
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "sent.json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump({"sent": [
                {"date": "2026-12-08", "to": "Reader@Example.org", "outlet": "ambassador invitation",
                 "subject": "Your Rome trees", "batch": "ambassador-invite"},
                {"date": "2026-12-08", "to": "other@example.org", "outlet": "reader (app)",
                 "subject": "Your Paris trees"},
            ]}, fh)
        assert ambassador._invited_before(path, "reader@example.org ", "Your Rome trees")
        assert not ambassador._invited_before(path, "reader@example.org", "Your Paris trees")
        assert not ambassador._invited_before(path, "other@example.org", "Your Paris trees")
        assert not ambassador._invited_before(os.path.join(d, "missing.json"), "a@b.c", "Your Rome trees")
    print("ok: an invitation in the send log is not sent again")


if __name__ == "__main__":
    main()
