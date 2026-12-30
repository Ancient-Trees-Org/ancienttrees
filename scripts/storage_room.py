#!/usr/bin/env python3
"""How full is Supabase's file storage? Red from 70% of what the plan includes.

Hidde, 2026-12-30 ("Bouw de waarschuwing"): since 2026-12-28 every photograph
sent also goes up in a 3,000 pixel copy, about 4 GB a month, and nothing said
when the room runs out. Past the plan's 100 GB
every GB costs money or, with Supabase's spend cap on, uploads can stop.

The daily digest measures (data-digest.yml, --record) into
data/storage-room.json; health.py and the digest's "Open for you" call
assess(). Every bucket the project has is counted, so a new one is never
missed. Only listings are read, no file is downloaded. A listing that fails
stops the measurement: half a count would read as plenty of room.

Not measured: traffic (egress), which the service key cannot read.

    python3 scripts/storage_room.py            # measure now and print
    python3 scripts/storage_room.py --record   # and write the file
"""
import datetime
import json
import os
import sys
import time
import urllib.request
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inbox  # noqa: E402  (the key and the project's address)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "data", "storage-room.json")
PLAN_GB = 100     # Supabase Pro, storage included (supabase.com/pricing)
WARN_AT = 0.70    # Hidde's plan of 2026-12-23
STALE_DAYS = 3    # the digest measures daily; one lost morning is not a fault
PAGE = 1000
WORKERS = 8


def _today():
    return datetime.datetime.now(datetime.timezone.utc).date()


def _call(path, key, body=None):
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                inbox.SUPA + path, data=json.dumps(body).encode() if body else None,
                headers={"apikey": key, "Authorization": "Bearer " + key,
                         "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2 * (attempt + 1))


def folder(call, bucket, prefix):
    """(files, bytes, subfolders) directly under prefix. A folder has id null."""
    files = size = offset = 0
    subs = []
    while True:
        rows = call("/storage/v1/object/list/" + bucket,
                    {"prefix": prefix, "limit": PAGE, "offset": offset,
                     "sortBy": {"column": "name", "order": "asc"}})
        for r in rows:
            if r.get("id") is None:
                subs.append((prefix + "/" + r["name"]).lstrip("/"))
            else:
                files += 1
                size += int((r.get("metadata") or {}).get("size") or 0)
        if len(rows) < PAGE:
            return files, size, subs
        offset += PAGE


def measure(call):
    """{bucket: {"files": n, "bytes": n}} for every bucket there is."""
    out = {b["name"]: {"files": 0, "bytes": 0} for b in call("/storage/v1/bucket")}
    with ThreadPoolExecutor(WORKERS) as pool:
        busy = {pool.submit(folder, call, b, ""): b for b in out}
        while busy:
            done, _ = wait(busy, return_when=FIRST_COMPLETED)
            for f in done:
                b = busy.pop(f)
                files, size, subs = f.result()
                out[b]["files"] += files
                out[b]["bytes"] += size
                busy.update({pool.submit(folder, call, b, s): b for s in subs})
    return out


def load(path=PATH):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def assess(state=None, today=None):
    """(ok, sentence). ok is None when there is no measurement yet."""
    state = load() if state is None else state
    today = today or _today()
    if not state.get("buckets"):
        return None, "never measured"
    gb = sum(b["bytes"] for b in state["buckets"].values()) / 1e9
    share = gb / PLAN_GB
    says = "%.1f of %d GB (%.0f%%)" % (gb, PLAN_GB, share * 100)
    if share >= WARN_AT:
        name, big = max(state["buckets"].items(), key=lambda kv: kv[1]["bytes"])
        return False, ("Supabase's file storage holds %s; past %d GB it costs extra, or uploads "
                       "stop when the spend cap is on. Most is in %s (%.1f GB). The large copies stop with large_photos in "
                       "data/app-switches.json." % (says, PLAN_GB, name, big["bytes"] / 1e9))
    age = (today - datetime.date.fromisoformat(state["day"])).days
    if age > STALE_DAYS:
        return False, ("File storage was last measured %d days ago (data-digest.yml, step "
                       "\"Measure the file storage\")." % age)
    return True, "%s, measured %s" % (says, state["day"])


def main():
    key = inbox.load_key()
    if not key:
        print("no SUPABASE_SERVICE_KEY")
        return 2
    state = {"day": _today().isoformat(),
             "buckets": measure(lambda path, body=None: _call(path, key, body))}
    for name, b in sorted(state["buckets"].items()):
        print("%-18s %6d files %8.2f GB" % (name, b["files"], b["bytes"] / 1e9))
    if "--record" in sys.argv:
        with open(PATH, "w", encoding="utf-8") as fh:
            json.dump(state, fh, indent=2, sort_keys=True)
            fh.write("\n")
    ok, line = assess(state)
    print(("ok   " if ok else "RED  ") + line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
