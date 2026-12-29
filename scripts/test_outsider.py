#!/usr/bin/env python3
"""outsider.py goes red on each open door and on a door it could not try.
Made-up answers, no network."""
import contextlib
import io
import json
import os
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outsider as o  # noqa: E402


def zipped(**files):
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        for n, t in files.items():
            z.writestr(n, t)
    return b.getvalue()


def main():
    tables = {"/t%d" % i: {} for i in range(25)}
    tables["/ambassadors"] = {}
    rows = {}

    def supa(path, stranger=True, body=None):
        if path == "/rest/v1/":
            return 200, json.dumps({"paths": tables}).encode()
        if path == "/storage/v1/bucket":
            return 200, json.dumps([{"name": "sightings", "public": rows.get("open", False)},
                                    {"name": "sightings-large", "public": False}]).encode()
        if path.startswith("/storage"):
            return 200, json.dumps(rows.get("list", [])).encode()
        return 200, json.dumps(rows.get(path.split("/")[3].split("?")[0], [])).encode()
    o.supa = supa
    rows["ambassadors"] = [{"public": True}]
    assert o.database()[0] == [] and o.storage()[0] == []
    rows["t3"] = [{"x": 1}]
    rows["ambassadors"] = [{"public": False}]
    assert len(o.database()[0]) == 2
    rows["open"], rows["list"] = True, [{"name": "a"}]
    assert len(o.storage()[0]) == 3

    assert o._in_zip(zipped(a="SENT jan@boomclub.nl")) == 1
    assert o._in_zip(zipped(a="info@ancienttrees.app x-access-token@github.com b\0jan@boomclub.nl")) == 0

    o.github = lambda path, raw=False: (200, json.dumps(
        [{"ref": "refs/pull/99/head", "object": {"sha": "s"}}]).encode()) if "matching" in path else (200, b"{}")
    assert len(o.pulls()[0]) == 1

    def broken():
        raise RuntimeError("no answer")
    said = io.StringIO()
    o.DOORS, sys.argv = [broken], ["outsider.py"]
    with contextlib.redirect_stdout(said):
        assert o.main() == 1, "a door that could not be tried is not closed"
    assert "not checked" in said.getvalue()
    print("test_outsider: ok")


if __name__ == "__main__":
    main()
