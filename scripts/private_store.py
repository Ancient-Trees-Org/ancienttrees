#!/usr/bin/env python3
"""The files that hold people's addresses, kept in Supabase instead of the
public repository.

Hidde, 2026-10-06: the GitHub repository is public, and data/outreach-*.json,
drafts/OUTREACH.md and drafts/batches/ carried 600+ email addresses of people
we wrote to, their replies and the waitlist. His answer: "What about
supabase", then "Yes". So those files stay exactly where every script already
reads them, git stops tracking them (.gitignore, MOVED below), and this script
moves them between disk and the private_files table (supabase/private-files.sql:
RLS on, no policy, service key only). No script had to learn a new path.

    python3 scripts/private_store.py pull    # Supabase -> disk
    python3 scripts/private_store.py push    # disk -> Supabase, merging
    python3 scripts/private_store.py sync    # both: push merged, then pull
    python3 scripts/private_store.py status  # what differs, both ways
    python3 scripts/private_store.py migrate # one-off: upload, untrack, gitignore

PULL FAILS LOUDLY, and it has to: the send scripts check data/outreach-sent.json before mailing anybody, so an empty pull would make every
address look new. A run that cannot pull must not send.

PUSH MERGES rather than overwrites when both sides changed a JSON file that
holds lists (outreach-sent.json above all): the night run and a session on the
Mac both append to it, and last-write-wins would lose a send and re-mail
somebody. Lists are unioned, keeping order, by their full JSON value.

The key comes from SUPABASE_SERVICE_KEY, or else ~/.ancienttrees-supabase.env.

LIGHT ON EGRESS (2026-11-13, Supabase mailed that the free plan's 5 GB a month
was passed; Hidde: "fix maar"). The table is 6.4 MB of JSON, and the night run
read it whole four times a knock (two pulls, two pushes that each read the
remote first), about 160 MB a day, half of all our egress. Now every request
asks for gzip (1.2 MB on the wire instead of 5.8), a pull leaves a snapshot of
what it fetched (out/private-store-pulled.json, hashes only), and a push reads
back only the files that changed on disk since that snapshot, so a push after
a run that mailed nobody reads nothing. Without a snapshot it reads all, as before.
"""
import glob
import gzip
import hashlib
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import send_log  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUPA = "https://caimvxiyrtifilimlkqw.supabase.co"
ENV_FILE = os.path.expanduser("~/.ancienttrees-supabase.env")

# What leaves the repository: every file that carries an address of a person
# we mailed. Paths are relative to ROOT and are the table's keys as they are.
MOVED = [
    "data/outreach-*.json",
    "data/ambassador-prospects.json",
    "data/research/outreach-contacts.json",
    "drafts/OUTREACH.md",
    "drafts/ambassador-prospects.md",
    "drafts/batches/*.json",
    "drafts/batch-*-preview.md",
    "drafts/linkedin-log.json",
    "drafts/batch-licence-asks.md",
    "drafts/backlinks-parks.md",
    "drafts/bomenstichting-permission.md",
    "drafts/catalonia-permission.md",
    "drafts/coimbra-jardim-botanico.md",
    "drafts/mail-paulo-link.md",
    "drafts/permission-us-registers.md",
    "drafts/reply-clara-visser-link.md",
    "drafts/woodland-trust-permission.md",
    "drafts/woodland-trust-reply.md",
    "drafts/app-review-2.1-reply.md",
    "drafts/app-review-notes-field.txt",
    # 2026-11-03: dated mail drafts that carried an address, caught by qa when
    # Hidde said "push alle uncommited stuff"
    "drafts/lisbon-ten-mails.md",
    "drafts/lisbon-ten.md",
    "drafts/mail-pamplona-belasko-2026-10-29.md",
    "drafts/northern-woodlands-2026-10-28.md",
    "drafts/reply-fred-van-holland-2026-10-27.md",
    "drafts/reply-james-kearney-2026-10-2*.md",
    "drafts/reply-jerry-bull-2026-1*.md",
    "drafts/reply-john-beetham-2026-10-24.md",
    "drafts/reply-john-beetham-2026-10-25.md",
    "drafts/reply-laura-parrack-2026-10-27.md",
    "drafts/reply-luisa-carta-2026-10-25.md",
    "drafts/reply-michael-roe-cammo-2026-11-0*.md",
    "drafts/reply-miguel-portugal-icnf-2026-10-27.md",
    "drafts/reply-mikel-belasko-2026-10-29.md",
    "drafts/reply-paulo-calvos-2026-10-2*.md",
    "drafts/reply-pere-vives-amicsjbb-2026-11-01.md",
    "drafts/reply-pere-vives-photos-2026-11-02.md",
    "drafts/reply-sjaan-openbomenkaart-2026-10-31.md",
    "drafts/reply-tatiana-verona-ferrara-2026-11-03.md",
    "drafts/reply-veronika-willhalm-*2026-11-0*.md",
    # 2026-11-26: the Varese ambassador reply carried her address (qa, at a push)
    "drafts/reply-andrea-varese-ambassador-2026-11-26.md",
]


def key():
    # The Mac's own key file wins over the environment: ~/.ancienttrees-mail.env
    # also exports a SUPABASE_SERVICE_KEY, an older one that Supabase refuses
    # (401, found 2026-10-07), and sourcing it before a send shadowed this one.
    k = None
    if os.path.exists(ENV_FILE):
        for line in open(ENV_FILE):
            if line.strip().startswith(("SUPABASE_SERVICE_KEY=", "export SUPABASE_SERVICE_KEY=")):
                k = line.split("=", 1)[1].strip().strip('"').strip("'")
    k = k or os.environ.get("SUPABASE_SERVICE_KEY")
    if not k:
        sys.exit("private_store: no SUPABASE_SERVICE_KEY; nothing pulled, and nothing may be sent")
    return k


def req(path, method="GET", body=None, prefer=None):
    import supa_page  # a table read pages past Supabase's 1,000 cap (2026-11-30)
    if supa_page.wants_paging(path, method):
        return supa_page.read_all(lambda p: req(p, method, body, prefer), path)
    k = key()
    h = {"apikey": k, "Authorization": "Bearer " + k, "Content-Type": "application/json",
         "Accept-Encoding": "gzip"}
    if prefer:
        h["Prefer"] = prefer
    r = urllib.request.Request(SUPA + path, method=method, headers=h,
                               data=json.dumps(body).encode() if body is not None else None)
    for wait in (2, 6, None):
        try:
            with urllib.request.urlopen(r, timeout=60) as resp:
                raw = resp.read()
                if resp.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)
            break
        except urllib.error.HTTPError as e:
            # Only a read is tried again, and only when the server itself failed.
            if wait is None or method != "GET" or e.code < 500:
                raise
            time.sleep(wait)
    return json.loads(raw) if raw else None


def remote(paths=None):
    """Every file in the table, or only `paths` (those that exist there)."""
    out = {}
    if paths is not None:
        paths = sorted(paths)
        for i in range(0, len(paths), 40):
            chunk = ",".join('"%s"' % p.replace('"', '\\"') for p in paths[i:i + 40])
            q = urllib.parse.quote("in.(" + chunk + ")", safe="")
            for r in req(f"/rest/v1/private_files?select=path,content&path={q}") or []:
                out[r["path"]] = r["content"]
        return out
    # 40 files a request: 200 at once was 17 MB, and Supabase answered it with a
    # 500 now and then once the press lists came in (2026-12-25).
    start = 0
    while True:
        rows = req(f"/rest/v1/private_files?select=path,content&order=path&offset={start}&limit={PAGE}") or []
        for r in rows:
            out[r["path"]] = r["content"]
        if len(rows) < PAGE:
            return out
        start += PAGE


PAGE = 40


def snapshot_path(root):
    """What THIS folder pulled last, never another folder's.

    2026-12-28: the morning round's worktree has `out` as a symlink to the main
    folder's, so its pull wrote the main folder's snapshot. The main folder then
    took its own older press lists for edits made since the pull and pushed them
    over 98 repaired ones. A folder with a borrowed `out` keeps its own file."""
    out = os.path.join(root, "out")
    if os.path.islink(out):
        return os.path.join(root, "_scratch_private-store-pulled.json")
    return os.path.join(out, "private-store-pulled.json")


SNAPSHOT = snapshot_path(ROOT)


def _hash(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


def _snapshot():
    try:
        return json.load(open(SNAPSHOT))
    except (OSError, ValueError):
        return None


def _save_snapshot(snap):
    os.makedirs(os.path.dirname(SNAPSHOT), exist_ok=True)
    with open(SNAPSHOT, "w") as fh:
        json.dump(snap, fh)


def local():
    out = {}
    for pat in MOVED:
        for p in glob.glob(os.path.join(ROOT, pat)):
            if os.path.isfile(p):
                out[os.path.relpath(p, ROOT).replace(os.sep, "/")] = open(p, encoding="utf-8").read()
    return out


def _union(a, b):
    """b merged into a: lists unioned in order, dicts merged key by key."""
    if isinstance(a, list) and isinstance(b, list):
        seen = {json.dumps(x, sort_keys=True) for x in a}
        return a + [x for x in b if json.dumps(x, sort_keys=True) not in seen]
    if isinstance(a, dict) and isinstance(b, dict):
        out = dict(b)
        for k, v in a.items():
            out[k] = _union(v, b[k]) if k in b else v
        return out
    return a


def _merge_batch(mine, theirs):
    """A draft batch is EDITED, not appended to, so the local copy wins
    outright. 2026-10-09, twice in one afternoon: first the list union
    re-added an edited reply's old wording beside the new one, then a
    merge-by-address re-added a mail that had been MOVED to another batch,
    and that mail went out a second time. Removing a mail from a batch has
    to stick, and only replacing the whole file does that."""
    return mine


def merged(path, mine, theirs):
    if mine == theirs or theirs is None:
        return mine
    if path.endswith(".json"):
        try:
            a, b = json.loads(mine), json.loads(theirs)
            # The Android tester list is EDITED too (a row's status moves
            # asked > yes > invited): the union kept every old row beside the
            # new one, so Kate and Lisa were counted two and three times
            # (2026-11-20). Local wins, as for a batch.
            edited = path.startswith("drafts/batches/") or path == "data/outreach-android-testers.json"
            if edited and isinstance(a, dict) and isinstance(b, dict):
                return json.dumps(_merge_batch(a, b), indent=1, ensure_ascii=False) + "\n"
            # Makers are edited too, and the night run adds new ones: a name is one row, the local one wins.
            if path == "data/outreach-creators.json":
                here = {p.get("name") for p in a["people"]}
                a["people"] += [p for p in b["people"] if p.get("name") not in here]
                return json.dumps(a, indent=1, ensure_ascii=False) + "\n"
            return json.dumps(_union(a, b), indent=1, ensure_ascii=False) + "\n"
        except (ValueError, KeyError, TypeError):
            pass
    return mine


# TWO AT ONCE (2027-01-02, two sessions mailing in the main folder in the same
# second). `_alone` lets one pull or push run at a time in this folder: a slow
# pull would otherwise put back the files from before somebody else's push.
# `_writing` is the send log's own lock (scripts/send_log.py), held only while
# files are read again and written, never while Supabase is asked: a mail that
# just went is logged at once.
def _alone():
    return send_log.folder_lock(ROOT)


def _writing():
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    return send_log.folder_lock(os.path.join(ROOT, "data"))


def _write(path, text):
    """The JSON in data/ goes in place whole, because the senders read it
    without a lock. Drafts are written over: sent_drafts.py dates a draft by
    the moment its file was made."""
    dest = os.path.join(ROOT, path)
    if path.startswith("data/"):
        send_log.put(dest, text)
    else:
        with open(dest, "w", encoding="utf-8") as fh:
            fh.write(text)


def pull():
    with _alone():
        _pull()


def _pull():
    before = {p: _hash(c) for p, c in local().items()}
    r = remote()
    if not r:
        sys.exit("private_store: the table is empty or unreachable; refusing to continue (no send may run)")
    # A PULL NEVER THROWS AWAY A LOCAL CHANGE THAT WAS NOT PUSHED (2026-11-15:
    # a reply was mailed, the log line was written here, then a pull before the
    # push overwrote it, and the one-mail-a-day guard no longer knew that
    # reader had been mailed). A file changed on disk since the last pull is
    # merged with the remote, the way push merges, and the next push sends it.
    # In a folder that never pulled, "changed" is: since this pull began.
    snap = _snapshot() or before
    kept = 0
    with _writing():
        for path, content in r.items():
            dest = os.path.join(ROOT, path)
            if os.path.exists(dest):
                with open(dest, encoding="utf-8") as fh:
                    here = fh.read()
                if here != content and snap.get(path) is not None and _hash(here) != snap.get(path):
                    content = merged(path, here, content)
                    kept += 1
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            _write(path, content)
    if kept:
        print(f"private_store: kept {kept} local change(s) not pushed yet, merged; push them")
    _save_snapshot({p: _hash(c) for p, c in r.items()})
    print(f"private_store: pulled {len(r)} file(s)")


def push(only=None):
    """Push what changed here. `only` limits it to those paths: a send pushes
    the send log right after the mail (scripts/sent_once.py, 2026-12-06)."""
    with _alone():
        _push(only)


def _push(only):
    mine, snap = local(), _snapshot()
    if only is not None:
        mine = {p: c for p, c in mine.items() if p in set(only)}
    if snap is None and only is not None:
        theirs = remote(mine.keys()) if mine else {}
    elif snap is None:
        theirs = remote()
    else:
        # Only what changed on disk since the last pull can need writing.
        mine = {p: c for p, c in mine.items() if snap.get(p) != _hash(c)}
        theirs = remote(mine.keys()) if mine else {}
    rows, on_disk, old = [], {}, 0
    for path, content in mine.items():
        body = merged(path, content, theirs.get(path))
        # A folder that never pulled cannot know that its copy is the newer
        # one: a batch or a preview is replaced whole, so there the store keeps
        # its own (2026-12-28). The logs are merged line by line and still go.
        whole = path.startswith("drafts/batches/") or path.endswith(".md")
        if snap is None and only is None and whole and theirs.get(path) not in (None, content):
            old += 1
            continue
        on_disk[path] = content
        if body != theirs.get(path):
            rows.append({"path": path, "content": body})
            if body != content:
                # Written while Supabase answered: that stays, and because the
                # snapshot holds `body`, the next push sends it.
                with _writing():
                    with open(os.path.join(ROOT, path), encoding="utf-8") as fh:
                        now = fh.read()
                    _write(path, body if now == content else merged(path, now, body))
                on_disk[path] = body
    for i in range(0, len(rows), 50):
        req("/rest/v1/private_files?on_conflict=path", "POST",
            rows[i:i + 50],
            prefer="resolution=merge-duplicates,return=minimal")
    if snap is not None and on_disk:
        snap.update({p: _hash(c) for p, c in on_disk.items()})
        _save_snapshot(snap)
    if old:
        print(f"private_store: left {old} file(s) as they are in Supabase; nothing was pulled in this folder yet")
    print(f"private_store: pushed {len(rows)} changed file(s)")


def replace(paths):
    """Write these files to the store as they are here, without the merge: the
    only way something REMOVED stays removed, since push() unions lists
    (2026-12-22: opt_out.py --undo came back with every push). Call it right
    after sync(), so nothing newer is overwritten."""
    with _alone():
        _replace(paths)


def _replace(paths):
    here = {p: open(os.path.join(ROOT, p), encoding="utf-8").read() for p in paths}
    req("/rest/v1/private_files?on_conflict=path", "POST",
        [{"path": p, "content": c} for p, c in here.items()],
        prefer="resolution=merge-duplicates,return=minimal")
    snap = _snapshot()
    if snap is not None:
        snap.update({p: _hash(c) for p, c in here.items()})
        _save_snapshot(snap)
    print(f"private_store: replaced {len(here)} file(s)")


def migrated():
    """True once the files have left the repository (their patterns are in
    .gitignore); before that, nothing needs syncing."""
    gi = os.path.join(ROOT, ".gitignore")
    return os.path.exists(gi) and "data/outreach-*.json" in open(gi).read().split("\n")


def sync():
    """Both ways: what changed here goes up (merged with what changed there),
    then everything comes down. Safe on the Mac and in a run alike."""
    if local():
        push()
    pull()


def status():
    mine, theirs = local(), remote()
    for p in sorted(set(mine) | set(theirs)):
        if mine.get(p) != theirs.get(p):
            where = "only here" if p not in theirs else "only in Supabase" if p not in mine else "differs"
            print(f"  {where:16s} {p}")


def migrate():
    """One-off: upload every file in MOVED, stop tracking it, and gitignore
    the patterns. Nothing is deleted from disk. Refuses to untrack anything
    until the upload has landed, because an untracked file that never reached
    the table would exist only on this Mac."""
    push()
    have = remote()
    missing = [p for p in local() if p not in have]
    if missing:
        sys.exit(f"private_store: {len(missing)} file(s) did not reach the table; nothing untracked: {missing[:5]}")
    tracked = set(subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split())
    gone = [p for p in local() if p in tracked]
    for i in range(0, len(gone), 100):
        subprocess.run(["git", "rm", "-q", "--cached", *gone[i:i + 100]], cwd=ROOT, check=True)
    gi = os.path.join(ROOT, ".gitignore")
    text = open(gi).read() if os.path.exists(gi) else ""
    add = [p for p in MOVED if p not in text.split("\n")]
    if add:
        with open(gi, "a") as fh:
            fh.write("\n# People's addresses live in Supabase (scripts/private_store.py, 2026-10-06)\n" + "\n".join(add) + "\n")
    print(f"private_store: {len(gone)} file(s) untracked; they stay on disk and in Supabase")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    {"pull": pull, "push": push, "sync": sync, "status": status, "migrate": migrate}.get(cmd, status)()
