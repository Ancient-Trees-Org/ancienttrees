#!/usr/bin/env python3
"""What can somebody who is not us read? Asked every week, from outside.

Hidde, 2026-12-29: "hoe voorkomen we dit in de toekomst?", "Ja, bouw ze". Every
other check reads what we meant to publish. This one knocks on the doors:

  database   every table with the website's public key and no session
  storage    can a stranger list a bucket; is a private one still private
  photos     a sample of the public ones carries no GPS position
  logs       the newest runs of every workflow carry no person's address
  artifacts  the newest of each kind carry none either; the backup is encrypted
  feed       the live pin file names nobody

It reads and changes nothing, and prints counts and doors, never what it found
(on GitHub its own log is public too). `--where` on the Mac adds run numbers.
outsider.yml runs it on Mondays; health.py is red when it fails. One more door,
`pulls` (no pull request holds a private file), is asked by name on the Mac.

    python3 scripts/outsider.py [--where] [database storage photos ...]
"""
import collections
import datetime
import io
import json
import os
import random
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import log_safe  # noqa: E402
import people  # noqa: E402
import publiccheck  # noqa: E402

# What a stranger may read, on purpose: table -> the rule every row must meet.
OPEN_TABLES = {"ambassadors": lambda r: r.get("public") is True}
PRIVATE_BUCKETS = {"sightings", "sightings-large"}
PRIVATE_FILES = ("data/outreach-sent.json", "drafts/OUTREACH.md", "data/research/outreach-contacts.json")
RUNS_EACH = 12
WHERE = "--where" in sys.argv and os.environ.get("GITHUB_ACTIONS") != "true"


class Plain(urllib.request.HTTPRedirectHandler):
    """Follow a redirect without carrying our key along to another host."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return urllib.request.Request(newurl)


OPENER = urllib.request.build_opener(Plain)


def ask(url, headers=None, body=None, limit=None):
    """(status, bytes). An error page is an answer; no answer at all raises."""
    req = urllib.request.Request(url, headers={"User-Agent": "outsider-check/1.0", **(headers or {})},
                                 data=json.dumps(body).encode() if body is not None else None)
    try:
        with OPENER.open(req, timeout=60) as r:
            return r.status, r.read(limit) if limit else r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""


def public_key():
    with open(os.path.join(ROOT, "scripts", "sqlcheck.py"), encoding="utf-8") as fh:
        return re.search(r"sb_publishable_[\w-]+", fh.read()).group(0)


def supa(path, stranger=True, body=None):
    if stranger:
        h = {"apikey": public_key()}
    else:
        k = people.service_key()
        h = {"apikey": k, "Authorization": "Bearer " + k}
    return ask(people.BASE + path, {**h, "Content-Type": "application/json"}, body)


def persons(text):
    """The people's addresses in a text, ours and made-up ones left out."""
    return {a.lower() for a in log_safe.EMAIL.findall(text)
            if not a.lower().endswith(log_safe.OPEN) and a.lower() not in log_safe.OPEN_WHOLE
            and not publiccheck.EXAMPLE.search(a)}


def github(path, raw=False):
    tok = os.environ.get("GH_TOKEN") or subprocess.run(
        ["gh", "auth", "token"], capture_output=True, text=True).stdout.strip()
    repo = os.environ.get("GITHUB_REPOSITORY") or "Ancient-Trees-Org/ancienttrees"
    code, b = ask("https://api.github.com/repos/%s/%s" % (repo, path),
                  {"Authorization": "Bearer " + tok,
                   "Accept": "application/vnd.github." + ("raw" if raw else "json")})
    if code in (401, 403, 429):
        raise RuntimeError("GitHub answered %d" % code)
    return code, b


def database():
    """The list of tables comes with our key, so a new table is asked too."""
    code, b = supa("/rest/v1/", stranger=False)
    tables = sorted(p[1:] for p in json.loads(b)["paths"] if p != "/" and not p.startswith("/rpc/"))
    if code != 200 or len(tables) < 20:
        raise RuntimeError("the list of tables did not come")

    def one(t):
        code, b = supa("/rest/v1/%s?select=*&limit=1000" % t)
        if code >= 500:
            raise RuntimeError("%s answered %d" % (t, code))
        rows = json.loads(b) if code in (200, 206) else []
        bad = [r for r in rows if not OPEN_TABLES.get(t, lambda r: False)(r)]
        return "a stranger reads %d row(s) of the table %s" % (len(bad), t) if bad else None
    with ThreadPoolExecutor(6) as ex:
        return [x for x in ex.map(one, tables) if x], "%d tables" % len(tables)


def storage():
    out = []
    buckets = json.loads(supa("/storage/v1/bucket", stranger=False)[1])
    for b in buckets:
        if b["name"] in PRIVATE_BUCKETS and b["public"]:
            out.append("the bucket %s is public" % b["name"])
        code, got = supa("/storage/v1/object/list/" + b["name"], body={"prefix": "", "limit": 5})
        if code == 200 and json.loads(got):
            out.append("a stranger lists the files of the bucket %s" % b["name"])
    missing = PRIVATE_BUCKETS - {b["name"] for b in buckets}
    if missing:
        out.append("bucket not found, so not checked: " + ", ".join(sorted(missing)))
    return out, "%d buckets" % len(buckets)


def _files(bucket, prefix="", deep=0):
    out = []
    for o in json.loads(supa("/storage/v1/object/list/" + bucket, stranger=False,
                             body={"prefix": prefix, "limit": 1000,
                                   "sortBy": {"column": "created_at", "order": "desc"}})[1]):
        if o.get("id"):
            out.append(prefix + o["name"])
        elif deep < 2 and len(out) < 300:
            out += _files(bucket, prefix + o["name"] + "/", deep + 1)
    return out


def photos(each=30):
    from PIL import Image

    def gps(a):
        bucket, name = a
        code, b = supa("/storage/v1/object/public/%s/%s" % (bucket, urllib.parse.quote(name)))
        try:
            return code == 200, bool(Image.open(io.BytesIO(b)).getexif().get_ifd(0x8825).get(2))
        except Exception:
            return False, False
    out, seen = [], 0
    for b in json.loads(supa("/storage/v1/bucket", stranger=False)[1]):
        if not b["public"]:
            continue
        names = [n for n in _files(b["name"]) if n.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".heic"))]
        with ThreadPoolExecutor(10) as ex:
            got = list(ex.map(gps, [(b["name"], n) for n in random.sample(names, min(each, len(names)))]))
        seen += sum(read for read, _ in got)
        n = sum(g for _, g in got)
        if n:
            out.append("%d of %d photographs in the bucket %s say where they were taken" % (n, len(got), b["name"]))
    if not seen:
        raise RuntimeError("no photograph could be read")
    return out, "%d photographs" % seen


def _in_zip(b, whole_files=True):
    """How many people's addresses the text files of a zip carry."""
    found, z = set(), zipfile.ZipFile(io.BytesIO(b))
    for n in z.namelist():
        if n.lower().endswith(publiccheck.BINARY + (".apk", ".aab", ".gz", ".gpg", ".zip", ".tar")):
            continue
        if not whole_files and "/" in n:
            continue  # a log zip repeats every job per step
        text = z.read(n)
        if b"\0" in text[:4096] or text.count(b"\0"):
            continue  # not a text file: its bytes only look like an address
        found |= persons(text.decode("utf-8", "replace"))
    return len(found)


def logs():
    since = (datetime.date.today() - datetime.timedelta(days=8)).isoformat()
    todo = []
    for w in json.loads(github("actions/workflows?per_page=100")[1])["workflows"]:
        q = "actions/workflows/%d/runs?status=completed&per_page=%d&created=%%3E%%3D%s" % (w["id"], RUNS_EACH * 3, since)
        runs = [r for r in json.loads(github(q)[1]).get("workflow_runs", [])
                if r["conclusion"] not in ("skipped", "cancelled")]
        # A run that started before the mask was on main (2026-12-29) is history.
        todo += [(w["name"], r["id"]) for r in runs if r["created_at"] > "2026-12-29T12:00"][:RUNS_EACH]

    def one(a):
        code, b = github("actions/runs/%d/logs" % a[1])
        return a, (_in_zip(b, False) if code == 200 else None)
    with ThreadPoolExecutor(8) as ex:
        got = list(ex.map(one, todo))
    if todo and all(n is None for _, n in got):
        raise RuntimeError("no log could be read")
    by = collections.defaultdict(list)
    for (name, rid), n in got:
        if n:
            by[name].append(rid)
    return ["%d log(s) of '%s' carry a person's address%s" % (len(v), k, " " + str(v) if WHERE else "")
            for k, v in by.items()], "%d logs" % sum(n is not None for _, n in got)


def artifacts():
    newest = {}
    for page in (1, 2):
        for a in json.loads(github("actions/artifacts?per_page=100&page=%d" % page)[1])["artifacts"]:
            kind = re.sub(r"[-_]?\d[\d-]*", "", a["name"])
            if not a["expired"] and kind != "github-pages":
                newest.setdefault(kind, a)
    out, read = [], 0
    for kind, a in newest.items():
        if "backup" in kind or a["size_in_bytes"] > 60_000_000:
            continue  # the backup is judged below, by what the workflow uploads
        code, b = github("actions/artifacts/%d/zip" % a["id"])
        if code != 200:
            continue
        read += 1
        n = _in_zip(b)
        if n:
            out.append("the artifact %s carries %d address(es)" % (kind, n))
    with open(os.path.join(ROOT, ".github", "workflows", "db-backup.yml"), encoding="utf-8") as fh:
        if not re.search(r"^\s+path: ancienttrees-\*\.tar\.gz\.gpg\s*$", fh.read(), re.M):
            out.append("db-backup.yml uploads something else than the encrypted file")
    return out, "%d artifacts" % read


def pulls():
    refs = json.loads(github("git/matching-refs/pull/")[1])
    heads = {(r["ref"].split("/")[2], r["object"]["sha"]) for r in refs}

    def one(h):
        return h[0], any(github("contents/%s?ref=%s" % (f, h[1]))[0] == 200 for f in PRIVATE_FILES)
    with ThreadPoolExecutor(8) as ex:
        bad = sorted({n for n, hit in ex.map(one, heads) if hit}, key=int)
    return (["%d pull request(s) still hold a private file%s; only GitHub's support can delete them"
             % (len(bad), " " + ", ".join(bad) if WHERE else "")] if bad else []), "%d pull requests" % len({h[0] for h in heads})


def feed():
    code, b = ask("https://ancienttrees.app/api/trees.json")
    if code != 200:
        raise RuntimeError("the pin file answered %d" % code)
    text = b.decode("utf-8")
    out = []
    n = sum(1 for a in persons(text) if publiccheck.PERSONAL.search(a) or a in publiccheck.mailed())
    if n:
        out.append("the live pin file carries %d personal address(es)" % n)
    n = len(re.findall(r"\bp_[0-9a-f]{24}\b|\"\w*user_id\"", text))
    if n:
        out.append("the live pin file names %d reader account(s)" % n)
    return out, "%d MB" % (len(b) // 1_000_000)


DOORS = [database, storage, photos, logs, artifacts, feed]
BY_NAME = [pulls]  # nothing new can land there; publiccheck and qa refuse the files


def main():
    want = [a for a in sys.argv[1:] if not a.startswith("--")]
    bad = 0
    for door in DOORS + (BY_NAME if want else []):
        if want and door.__name__ not in want:
            continue
        try:
            found, read = door()
        except Exception as e:  # noqa: BLE001  a door we could not try is not a closed one
            found, read = ["not checked (%s: %s)" % (type(e).__name__, str(e)[:120])], "nothing"
        print("%-10s %-4s read %s" % (door.__name__, "OPEN" if found else "ok", read))
        for f in found:
            print("  " + f)
        bad += len(found)
    print("outsider: " + ("%d thing(s) a stranger can read, or that could not be checked" % bad if bad else "nothing to see from outside"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
