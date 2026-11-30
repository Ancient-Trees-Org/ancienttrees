"""Tests for scripts/supa_page.py with a fake PostgREST that, like Supabase,
hands out at most 1,000 rows per request and says nothing when it stops
(2026-11-30: 16 readers' trees fell off the end of the reader intake).
python3 scripts/test_read_all.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import supa_page
import sightings_inbox as si

fails = []


def expect(name, got, want):
    ok = got == want
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f": got {got!r}, want {want!r}"))
    if not ok:
        fails.append(name)


def fake_server(n):
    rows = [{"id": "%05d" % i} for i in range(n)]
    calls = []

    def get(path):
        calls.append(path)
        lim = re.search(r"limit=(\d+)", path)
        off = re.search(r"offset=(\d+)", path)
        start = int(off.group(1)) if off else 0
        size = min(int(lim.group(1)) if lim else 1000, 1000)  # the server's silent cap
        return rows[start:start + size]
    return get, calls


# The shared reader.
for n, want_calls in ((0, 1), (999, 1), (1000, 2), (1029, 2), (2500, 3)):
    get, calls = fake_server(n)
    got = supa_page.read_all(get, "/rest/v1/sightings?select=id&order=updated_at.asc,id.asc")
    expect("%d rows all read" % n, len(got), n)
    expect("%d rows no doubles" % n, len({r["id"] for r in got}), n)
    expect("%d rows in %d request(s)" % (n, want_calls), len(calls), want_calls)

get, calls = fake_server(5)
supa_page.read_all(get, "/rest/v1/sightings")
expect("a path without ? gets one", calls[0].startswith("/rest/v1/sightings?limit="), True)

# What pages and what does not.
expect("a table GET pages", supa_page.wants_paging("/rest/v1/sightings?select=id"), True)
expect("a full URL pages", supa_page.wants_paging("https://x.supabase.co/rest/v1/sightings?select=id"), True)
expect("an rpc does not", supa_page.wants_paging("/rest/v1/rpc/feed"), False)
expect("a limited read does not", supa_page.wants_paging("/rest/v1/sightings?select=id&limit=1"), False)
expect("a POST does not", supa_page.wants_paging("/rest/v1/sightings", "POST"), False)
expect("a PATCH does not", supa_page.wants_paging("/rest/v1/sightings?id=eq.x", "PATCH"), False)
expect("storage does not", supa_page.wants_paging("/storage/v1/object/x.jpg"), False)

# The reader intake's own helper goes through it (the 2026-11-30 bug itself).
server, calls = fake_server(1029)


class FakeResponse:
    def __init__(self, rows):
        import json
        self.raw = json.dumps(rows).encode()

    def read(self):
        return self.raw

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def fake_urlopen(req, timeout=None):
    return FakeResponse(server(req.full_url.split("supabase.co", 1)[-1]))


si.urllib.request.urlopen = fake_urlopen
si.KEY = "test"
si.SUPA = "https://x.supabase.co"
got = si.read_all("/rest/v1/sightings?select=id&shared=eq.true&order=updated_at.asc,id.asc")
expect("reader intake reads all 1029", len(got), 1029)

if fails:
    print("%d failed" % len(fails))
    sys.exit(1)
print("all passed")
