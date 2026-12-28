#!/usr/bin/env python3
"""Is the weekly fresh-eyes review due?

Weekly since 2026-12-28 (Hidde, "Pas ze aan"): the daily one repeated findings
nobody had picked up. By due date, never by weekday, so a missed run waits hours
and not a week. Reads the newest plain "## YYYY-MM-DD" heading in REVIEW.md; the
code and compliance reviews carry a word after the date and count for themselves.

    python3 scripts/review_due.py      exit 0 when due, 1 when not
"""
import datetime
import pathlib
import re
import sys

DAYS = 7
REVIEW = pathlib.Path(__file__).resolve().parent.parent / "REVIEW.md"


def newest(text):
    days = re.findall(r"^## (\d{4}-\d{2}-\d{2})[ \t]*$", text, flags=re.M)
    return max((datetime.date.fromisoformat(d) for d in days), default=None)


def due(text, today):
    last = newest(text)
    return last is None or (today - last).days >= DAYS


def main():
    text = REVIEW.read_text(encoding="utf-8") if REVIEW.exists() else ""
    today = datetime.datetime.now(datetime.timezone.utc).date()
    yes = due(text, today)
    print(f"newest fresh-eyes review: {newest(text) or 'none'}; {'due' if yes else 'not due'} (every {DAYS} days)")
    return 0 if yes else 1


if __name__ == "__main__":
    sys.exit(main())
