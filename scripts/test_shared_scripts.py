#!/usr/bin/env python3
"""shared_scripts.py: which scripts become files, and which must stay."""
import datetime
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shared_scripts as S  # noqa: E402

BIG = lambda tag: "/*%s*/" % tag + "x();" * 500  # noqa: E731
MARKS = ('<script data-at-page="%s-start">a</script>', '<script data-at-page="%s-end">b</script>')


def page(split):
    return ("<html><head><script>" + BIG("head") + "</script></head><body>"
            "<!-- <script>" + BIG("comment") + "</script> -->"
            + MARKS[0] % "main" + '<div class="%s"><script>' % ("split wide" if split else "splitter")
            + BIG("main") + "</script></div>" + MARKS[1] % "main"
            + MARKS[0] % "scripts" + "<script>" + BIG("page") + "</script>" + MARKS[1] % "scripts"
            + '<script type="application/json">' + BIG("json") + "</script>"
            "<script>short()</script><script>" + BIG("base") + "</script></body></html>")


def tags(html):
    return [t[2:t.index("*/")] for _, _, t in S.movable(html)]


def test_a_map_page_keeps_what_soft_nav_runs_again():
    assert tags(page(True)) == ["base"]


def test_any_other_page_shares_its_own_scripts_too():
    assert tags(page(False)) == ["main", "page", "base"]


def test_the_page_is_the_same_once_the_files_are_put_back():
    with tempfile.TemporaryDirectory() as d:
        for i in range(S.MIN_PAGES):
            S_write(d, "p%d.html" % i, page(i % 2 == 0))
        S.run(d, None, jobs=1)
        for i in range(S.MIN_PAGES):
            html = S.read(os.path.join(d, "p%d.html" % i))
            assert "/js/" in html
            for f in os.listdir(os.path.join(d, "js")):
                html = html.replace('<script src="/js/%s">' % f, "<script>" + S.read(os.path.join(d, "js", f)))
            assert html == page(i % 2 == 0)


def test_earlier_files_stay_a_month_and_a_damaged_one_stops_the_build():
    today, text = datetime.date(2026, 12, 23), "old();"
    n, gone = S.name(text), S.name("gone();")
    served = {"manifest": json.dumps({n: "2026-12-01", gone: "2026-10-01"}).encode(), n: text.encode()}
    real, S.fetch = S.fetch, lambda url: served["manifest" if "manifest" in url else url.rsplit("/", 1)[1]]
    try:
        with tempfile.TemporaryDirectory() as d:
            m = {}
            assert S.keep_old(d, "x", today, m) == 1 and m == {n: "2026-12-01"} and os.listdir(d) == [n]
            served[n] = b"<html>404</html>"
            try:
                S.keep_old(d, "x", today, {})
            except RuntimeError:
                return
            raise AssertionError("a damaged file was shipped")
    finally:
        S.fetch = real


def S_write(d, f, html):
    with open(os.path.join(d, f), "w", encoding="utf-8", newline="") as fh:
        fh.write(html)


if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f()
            print("ok", k)
