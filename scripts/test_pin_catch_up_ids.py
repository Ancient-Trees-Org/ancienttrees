"""A tip id never reaches the sightings query (2026-12-14).

catch_up_pins asked Supabase for the coordinates of every published
photograph on a rough pin, tips included. "tip-717" is not a uuid, Supabase
refused the whole request with 22P02, and no pin moved to a reader's GPS fix.

    python3 scripts/test_pin_catch_up_ids.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sightings_publish as sp  # noqa: E402


def main():
    ids = ["3580ef91-02e7-45a1-bd3d-c8b5673e1a72", "tip-717",
           "FDA250F8-3D69-4814-98FE-D2AA828E3AC9", "tip:42", ""]
    got = sp.sighting_row_ids(ids)
    want = ["3580ef91-02e7-45a1-bd3d-c8b5673e1a72", "FDA250F8-3D69-4814-98FE-D2AA828E3AC9"]
    assert got == want, got
    # Only tips: nothing to ask, and no request at all.
    os.environ["SUPABASE_SERVICE_KEY"] = "x"
    assert sp.supa_coordinates(["tip-717", "tip-749"]) == {}
    print("test_pin_catch_up_ids: ok")


if __name__ == "__main__":
    main()
