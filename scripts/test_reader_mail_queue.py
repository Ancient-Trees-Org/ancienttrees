"""check_reader_mail_runs_in_one_queue: green on the workflows as they are,
red on the layout that mailed three readers twice on 2026-11-26.

    python3 scripts/test_reader_mail_queue.py
"""
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qa  # noqa: E402

QUEUED = """name: t
jobs:
  mail:
    runs-on: ubuntu-latest
    concurrency:
      group: reader-live-mail
    steps:
      - uses: actions/checkout@v4
        with:
          ref: main
      - run: |
          python3 scripts/bug_fixed_mail.py --send || true
"""

LOOSE = """name: t
concurrency:
  group: reader-live-mail
jobs:
  research:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          ref: main
      # bug_fixed_mail.py --send in a comment does not count
      - run: |
          python3 scripts/tree_approved.py --send
  other:
    runs-on: ubuntu-latest
    steps:
      - run: python3 scripts/sightings_publish.py --live-first --send
"""


def run(text):
    with tempfile.TemporaryDirectory() as d:
        Path(d, "t.yml").write_text(text, encoding="utf-8")
        return qa.check_reader_mail_runs_in_one_queue(d)


def main():
    live = qa.check_reader_mail_runs_in_one_queue()
    assert live == [], live
    assert run(QUEUED) == [], run(QUEUED)
    loose = run(LOOSE)
    # a workflow-level group is not the job's; --live-first only queues
    assert len(loose) == 1 and "job research" in loose[0], loose
    print("test_reader_mail_queue: ok")


if __name__ == "__main__":
    main()
