"""press_markets.ranked picks the market the night press task sources next.

Hidde, 2026-12-11: prioritise markets with accounts and trees, and those not
looked at before; a market without trees waits (Canada); and no limit, so once
everything with trees was sourced, the machine goes deeper where people are.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import press_markets  # noqa: E402

DAY = "2027-03-20"


def m(mid, phones=0, pages=50, last=None, **kw):
    return dict({"id": mid, "name": mid, "kind": "country", "population_m": 5, "phones_30d": phones,
                 "web_30d": 0, "tree_pages": pages}, **({"last_sourced": last} if last else {}), **kw)


def ids(doc):
    return [x["id"] for x in press_markets.ranked(doc, DAY)[0]]


def test_never_sourced_beats_sourced_and_phones_order():
    doc = {"markets": [m("AA", 500, last="2026-11-01"), m("BB", 10), m("CC", 90)]}
    assert ids(doc)[:3] == ["CC", "BB", "AA"]


def test_trees_first():
    doc = {"markets": [m("CA", 300, pages=7), m("BE", 20)]}
    assert ids(doc) == ["BE"]


def test_recently_sourced_waits_then_goes_deeper():
    doc = {"markets": [m("SE", 90, last="2027-03-11")]}
    assert ids(doc) == []                       # 9 days: waits
    doc = {"markets": [m("SE", 90, last="2027-03-01")]}
    got = press_markets.ranked(doc, DAY)[0]
    assert [x["id"] for x in got] == ["SE"] and got[0].get("deeper")   # 19 days, nothing else: deeper


def test_sprint_until_5_january_goes_deeper_after_three_days():
    """2026-12-18: two nights in a row found nothing, every market waited out its 14 days."""
    def pick(mk, day):
        return [x["id"] for x in press_markets.ranked({"markets": [mk]}, day)[0]]
    assert pick(m("SE", 90, last="2026-12-15"), "2026-12-18") == ["SE"]
    assert pick(m("SE", 90, last="2026-12-16"), "2026-12-18") == []
    assert pick(m("HU", 14, pages=19), "2026-12-18") == ["HU"]
    assert pick(m("HU", 14, pages=9), "2026-12-18") == []
    dry = m("LU", 6, last="2026-12-14", history=[{"date": "2026-12-14", "batch": "x", "note": "dry: 2 new"}])
    assert pick(dry, "2026-12-18") == []
    assert pick(m("HU", 14, pages=19), "2027-01-05") == []
    assert pick(m("SE", 90, last="2027-01-01"), "2027-01-05") == []


def test_skip_and_out_of_focus():
    doc = {"markets": [m("IT", 999, skip="Hidde: maximum reached"), m("IL", 50), m("DK", 5)]}
    assert ids(doc) == ["DK"]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
