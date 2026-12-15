#!/usr/bin/env python3
"""The day table's Google and Bing clicks are the ones in the digest's own
search tables, and a day not reported yet is never a zero (2026-12-15).

    python3 scripts/test_search_clicks.py
"""
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daily_digest as dd  # noqa: E402

DAYS = ["2026-12-%02d" % d for d in range(8, 15)]
TEXT = """**Search**

Google, the last 10 days it will give us (2-3 days behind):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-05 | 99 | 50 | 1.0% | 9.0 |
| 12-12 | 4 | 39 | 10.3% | 32.2 |
| 12-13 *partial* | 6 | 32 | 18.8% | 16.6 |
| **window** | **109** | **121** | **8.4%** | |
- Top queries (10d): ancient trees (i37, p8)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-11 | 219 | 17 | 7.8% |
| 12-12 | 173 | 6 | 3.5% |
| 12-13 | - | - | 0.0% |
| **7 days** | **1210** | **48** | **4.0%** |

| 12-10 | 5 | 5 | another table |
"""


def main():
    got = dd.search_clicks(DAYS, TEXT)
    assert got["Google clicks"] == ({"2026-12-12": 4, "2026-12-13": 6}, {"2026-12-14"}), got
    assert got["Bing clicks"] == ({"2026-12-11": 17, "2026-12-12": 6}, {"2026-12-13", "2026-12-14"}), got
    assert dd.search_clicks(DAYS, "Search Console: fetch failed today") == {}
    # The newest real entry gives both rows, also on a Tuesday with a weekly
    # analysis above it (2026-12-15: that read as no clicks at all).
    text = open(os.path.join(dd.ROOT, "DATA.md"), encoding="utf-8").read()
    last = datetime.date.fromisoformat(re.search(r"^## (\S+) \(previous UTC day\)$", text, re.M).group(1))
    real = dd.search_clicks([(last - datetime.timedelta(days=i)).isoformat() for i in range(6, -1, -1)])
    for name, label in (("Google clicks", "Google, the last 10 days"), ("Bing clicks", "| Day | Impressions | Clicks")):
        assert label not in text[:text.find("\n## ", text.find(last.isoformat() + " (prev") + 5)] or name in real, (name, real)
    arriving = dict(dd.DAY_GROUPS)["Arriving"]
    assert arriving[:3] == ("Visitors", "Google clicks", "Bing clicks")
    print("test_search_clicks ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
