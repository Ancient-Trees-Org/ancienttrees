#!/usr/bin/env python3
"""A photograph two trees share keeps its vendored copy when one of them
takes a reader's photograph (2026-11-28, sar_002 and S'Ozzastru)."""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sightings_publish as sp  # noqa: E402

URL = "https://upload.wikimedia.org/wikipedia/commons/c/c0/L%27olivastro.JPG"


def run():
    with tempfile.TemporaryDirectory() as d:
        with open(os.path.join(d, "a.json"), "w") as fh:
            json.dump({"trees": [{"id": "x_001", "photo": {"url": URL}}]}, fh)
        assert sp.url_still_used(URL, d), "a tree that shows it keeps it"
        assert not sp.url_still_used(URL + "x", d), "nobody shows this one"
    print("test_drop_vendored_shared: ok")


if __name__ == "__main__":
    run()
