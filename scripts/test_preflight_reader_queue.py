"""A reader's input waiting for its first look is a queue, not a deploy failure.

2026-12-03: the scheduled deploys of 12-02 and 12-03 failed because the knock
had filed a new reader lead and put reader photographs live first, and the
reader judge had not looked yet. Inside READER_QUEUE_GRACE_DAYS both checks
print a NOTE; past it, or once judged and still unexplained, they FAIL.

Run: python3 scripts/test_preflight_reader_queue.py
"""
import datetime
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ours  # noqa: E402
import preflight  # noqa: E402

TODAY = datetime.datetime.now(datetime.timezone.utc).date()
OLD = (TODAY - datetime.timedelta(days=preflight.READER_QUEUE_GRACE_DAYS + 1)).isoformat()
NEW = TODAY.isoformat()


def write(path, doc):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh)


def lead(sid, seen, judged=None):
    r = {"sighting_id": sid, "name": sid, "status": "lead", "seen": seen,
         "photo": "p_x/%s.jpg" % sid, "latitude": 1.0, "longitude": 2.0}
    if judged:
        r["judged"] = judged
    return r


def strip_photo(sid, live_first_on=None):
    p = {"url": "x", "source": "contributor", "sighting_id": sid}
    if live_first_on:
        p["live_first_on"] = live_first_on
    return p


def fails(lines):
    return [l for l in lines if not l.startswith("NOTE ")]


def notes(lines):
    return [l for l in lines if l.startswith("NOTE ")]


def main():
    here = os.getcwd()
    ours.is_ours = lambda uid: False
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            write("data/leads/_sightings.json", {"leads": [
                lead("fresh", NEW),                  # just arrived: NOTE
                lead("stale", OLD),                  # never judged, past grace: FAIL
                lead("judged-no-reason", NEW, NEW),  # judged, no hold: FAIL
            ]})
            out = preflight.check_a_reader_lead_names_a_closed_reason()
            assert len(notes(out)) == 1 and "fresh" in notes(out)[0], out
            assert len(fails(out)) == 2, out

            write("data/judgements.json", {"judgements": [
                {"id": "sight:judged", "verdict": "publish"}]})
            write("data/cities/x.json", {"city": "X", "trees": [{"id": "x_001", "photos": [
                strip_photo("live-new", NEW),    # live first today: NOTE
                strip_photo("live-old", OLD),    # live first, past grace: FAIL
                strip_photo("no-stamp"),         # not live first: FAIL as before
                strip_photo("judged", NEW),      # has a verdict: nothing
            ]}]})
            out = preflight.check_every_submission_got_a_verdict()
            assert len(notes(out)) == 1 and "live-new" in notes(out)[0], out
            assert len(fails(out)) == 2, out
            assert not any("sighting judged" in l for l in out), out
        finally:
            os.chdir(here)
    print("ok: a reader's waiting input is a NOTE inside the grace, a FAIL past it")


if __name__ == "__main__":
    main()
