"""Tests for read_all() in scripts/sightings_inbox.py with a fake PostgREST
that, like Supabase, hands out at most 1,000 rows per request and says nothing
when it stops (2026-11-30: 16 readers' trees fell off the end of the intake).
python3 scripts/test_read_all.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sightings_inbox as si

fails = []


def expect(name, got, want):
    ok = got == want
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f": got {got!r}, want {want!r}"))
    if not ok:
        fails.append(name)


def fake_table(n):
    rows = [{"id": "%05d" % i} for i in range(n)]
    calls = []

    def supa(path):
        calls.append(path)
        lim = re.search(r"limit=(\d+)", path)
        off = re.search(r"offset=(\d+)", path)
        start = int(off.group(1)) if off else 0
        size = min(int(lim.group(1)) if lim else 1000, 1000)  # the server's cap
        return rows[start:start + size]
    return supa, calls


for n, want_calls in ((0, 1), (999, 1), (1000, 2), (1029, 2), (2500, 3)):
    supa, calls = fake_table(n)
    si.supa = supa
    got = si.read_all("/rest/v1/sightings?select=id&order=updated_at.asc,id.asc")
    expect("%d rows all read" % n, len(got), n)
    expect("%d rows no doubles" % n, len({r["id"] for r in got}), n)
    expect("%d rows in %d request(s)" % (n, want_calls), len(calls), want_calls)

supa, calls = fake_table(5)
si.supa = supa
si.read_all("/rest/v1/sightings")
expect("a path without ? gets one", calls[0].startswith("/rest/v1/sightings?limit="), True)

if fails:
    print("%d failed" % len(fails))
    sys.exit(1)
print("all passed")
