#!/usr/bin/env python3
"""publiccheck.py refuses a person and lets the rest through, on made-up lines
and on a real commit in a throwaway repository. No network."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publiccheck as p  # noqa: E402

UID = "3f1c2b4a-9d8e-4c7b-a6f5-0e1d2c3b4a59"


# In a push hook git points every command at our own repository. The throwaway
# one must not inherit that (2026-12-29).
for k in [k for k in os.environ if k.startswith("GIT_")]:
    del os.environ[k]


def main():
    bad = [("LOG.md", "answered jan@boomclub.nl today"), ("scripts/x.py", "TO = 'jan@" + "gmail.com'"),
           ("data/leads/a.json", '"from": "jan@' + 'gmail.com"'), ("data/leads/a.json", '"from": "info@known.org"'),
           ("data/x.json", '"user_id": "%s"' % UID), ("scripts/x.py", "uid = '%s'" % UID),
           ("the message of commit abc", "reply to jan@boomclub.nl")]
    for path, line in bad:
        assert p.faults(path, line, {"info@known.org"}), (path, line)
        assert "jan" not in str(p.faults(path, line)), "the refusal repeats the address"
    good = [("LOG.md", "info@ancienttrees.app"), ("scripts/test_x.py", "a@example.org b@x.org"),
            ("data/registers/a.json", '"contact": "trees@townhall.gov.uk"'), ("site/a.astro", "logo@2x.png"),
            ("data/leads/a.json", '"sighting_id": "%s"' % UID), ("site/a.ts", "jij@voorbeeld.nl"),
            ("the message of commit abc", "Co-Authored-By: Claude <noreply@anthropic.com>")]
    for path, line in good:
        assert not p.faults(path, line), (path, line, p.faults(path, line))

    with tempfile.TemporaryDirectory() as d:
        def git(*a):
            return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *a],
                                  cwd=d, capture_output=True, text=True, check=True).stdout.strip()
        git("init", "-q")
        Path(d, "a.md").write_text("old line jan@boomclub.nl\n")
        git("add", "-A")
        git("commit", "-qm", "one")
        base = git("rev-parse", "HEAD")
        Path(d, "a.md").write_text("old line jan@boomclub.nl\nnew line\n")
        git("commit", "-qam", "thanks to piet@boomclub.nl")
        was, p.ROOT = p.ROOT, Path(d)
        try:
            assert not [1 for f, l in p.added(base, "HEAD") if p.faults(f, l)], "an old line is not this push's"
            assert [1 for f, l in p.messages(base, "HEAD") if p.faults(f, l)], "the commit message is read"
            Path(d, "b.txt").write_text("piet@boomclub.nl\n")
            git("add", "-A")
            git("commit", "-qm", "two")
            assert [f for f, l in p.added(base, "HEAD") if p.faults(f, l)] == ["b.txt"]
        finally:
            p.ROOT = was
    print("test_publiccheck: ok")


if __name__ == "__main__":
    main()
