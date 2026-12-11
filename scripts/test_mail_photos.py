"""mail_photos.py: a mailed photo without an outcome turns late; a recorded one does not.

The Union Ridge case of 2026-12-11: IMG_1287 sat in out/mail-photos with no
decision for a day. Run: python3 scripts/test_mail_photos.py"""
import json
import os
import pathlib
import sys
import tempfile
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import mail_photos as mp

JPEG = b"\xff\xd8\xff\xe0" + b"x" * 100


def setup():
    d = pathlib.Path(tempfile.mkdtemp())
    folder = d / "mail-photos" / "sender"
    folder.mkdir(parents=True)
    photo = folder / "20261210-IMG_1287.jpeg"
    photo.write_bytes(JPEG)
    old = time.time() - 30 * 3600
    os.utime(photo, (old, old))
    return d, d / "mail-photos", photo, d / "ledger.json"


def test_unrecorded_photo_is_late():
    d, folder, photo, ledger = setup()
    late = mp.late(folder, ledger)
    assert len(late) == 1 and "no outcome" in late[0], late


def test_fresh_photo_is_not_late_yet():
    d, folder, photo, ledger = setup()
    os.utime(photo, None)
    assert mp.late(folder, ledger) == []
    assert len(mp.open_items(folder, ledger)) == 1


def test_recorded_photo_is_not_late():
    d, folder, photo, ledger = setup()
    mp.set_outcome(str(photo), "live", "chicago/chi_003", ledger, folder)
    assert mp.late(folder, ledger) == []


def test_duplicate_copy_shares_the_row():
    d, folder, photo, ledger = setup()
    (photo.parent / "copy-2.jpeg").write_bytes(JPEG)
    mp.set_outcome(str(photo), "declined", "art print", ledger, folder)
    assert mp.late(folder, ledger) == []


def test_stale_waiting_comes_back():
    d, folder, photo, ledger = setup()
    mp.set_outcome(str(photo), "waiting", "asked which trunk", ledger, folder, today="2026-11-01")
    late = mp.late(folder, ledger)
    assert len(late) == 1 and "waiting" in late[0], late


def test_link_without_outcome_is_late():
    d, folder, photo, ledger = setup()
    mp.set_outcome(str(photo), "live", "chicago/chi_003", ledger, folder)
    (folder / "_links.jsonl").write_text(json.dumps(
        {"url": "https://drive.google.com/file/d/abc/view", "seen": "2026-12-01T10:00:00", "folder": "sender"}) + "\n")
    late = mp.late(folder, ledger)
    assert len(late) == 1 and "drive.google.com" in late[0], late
    mp.set_outcome("https://drive.google.com/file/d/abc/view", "waiting", "sign-in; asked to attach", ledger, folder)
    assert mp.late(folder, ledger) == []


def test_sign_in_page_is_named():
    assert mp.kind_of(b"<!DOCTYPE html><html><title>Google Drive: Sign-in") == "locked-link-page"


def test_live_needs_a_tree():
    d, folder, photo, ledger = setup()
    try:
        mp.set_outcome(str(photo), "live", "somewhere", ledger, folder)
    except SystemExit:
        return
    raise AssertionError("live without city/id was accepted")


if __name__ == "__main__":
    n = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            n += 1
    print(f"ok, {n} tests")
