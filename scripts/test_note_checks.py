#!/usr/bin/env python3
"""Tests for scripts/note_checks.py: which readers' notes start an investigation.

    python3 scripts/test_note_checks.py
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import note_checks as nc  # noqa: E402

FAILS = []


def expect(body, want, species=""):
    got = nc.kinds(body, species)
    ok = set(want) <= set(got) if want else not got
    if not ok:
        FAILS.append("%r -> %s, wanted %s" % (body, got, want or "nothing"))


# Doubts, phrased the way readers wrote them (our own wording).
expect("I'm not sure if I found the right tree, and if so it is nothing to write home about.",
       ["wrong_tree", "not_special"])
expect("Not sure I even found the right tree.", ["wrong_tree"])
expect("No sure if this is the tree, the park had several signs.", ["wrong_tree"])
expect("An almost identical tree stands by the bandstand.", ["wrong_tree"])
expect("This tree isn't where it's shown on the map!", ["wrong_place"])
expect("Also shown in the wrong place, it is by the house.", ["wrong_place"])
expect("The Forum gives its OS reference as ST 5636 7855.", ["wrong_place"])
expect("It is actually located in the playground nearby.", ["wrong_place"])
expect("I visited in 2022 when she was still holding on but sadly no more.", ["dead"])
expect("The tree was cut down last spring.", ["dead"])
expect("De boom is gekapt.", ["dead"])
expect("Is it a Peruvian or a Brazilian peppercorn tree?", ["species"])
expect("This is a cedar of Lebanon, planted in 1859", ["species"], species="Pedunculate Oak (Quercus robur)")
expect("The girth is recorded as 4.1 m but that appears an over-estimate.", ["fact"])
expect("Trunk diameter no more than 2 m.", ["fact"])
expect("Fine tree, nothing too impressive.", ["not_special"])
expect("The trees are nice and central but they aren't amazing.", ["not_special"])
expect("It is not in itself a remarkable tree though beautiful.", ["not_special"])
expect("Didn't seem worth looking for to me.", ["not_special"])
expect("Niet zo bijzonder eigenlijk.", ["not_special"])

# Praise, directions and facts that doubt nothing.
expect("Beautiful tree.", [])
expect("Totally amazing and worth the trip!!", [])
expect("It is a magnificent tree on the ridge trail.", [])
expect("Kids play under it. It offers a lot of shade in summer.", [])
expect("This is a Ficus species, probably Ficus concinna.", [], species="Balete (Ficus sp.)")
expect("It's really near to the Christmas market", [])
expect("Je kunt er via de weg naartoe lopen.", [])
expect("Peak yellow mid-end of November", [])

# Facts a reader gives (2026-12-08): they go in the fields, as theirs.
expect("Utah State Champion Hackberry", ["given"])
expect("I measured the girth at 4.2 meters.", ["given"])
expect("The tag on the tree says \"planted 1939\", so it's nearly 90.", ["given"])
expect("Trunk circumference are 265, 225, 209 cm (2026)", ["given"])
expect("age: 250 years girth: 4 mtrs", ["given"])
expect("Approximately 14 meters tall and 18 meters wide", ["given"])
expect("Albero con una circonferenza di 480 cm e un'età stimata di 150 anni.", ["given"])
expect("Love this tree so much!!", [])

# Scan: a doubting note opens a check once, a changed note opens it again,
# a quiet note opens nothing.
trees = {"t1": ("The Oak", "x", "Oak (Quercus robur)"), "t2": ("The Elm", "x", "Elm (Ulmus)")}
doc = {"checks": {}}
rows = [("a|t1", {"tree_id": "t1", "body": "Wrong tree, the big one is by the gate.", "updated_at": "2026-11-28T10:00:00"}),
        ("b|t2", {"tree_id": "t2", "body": "Lovely.", "updated_at": "2026-11-28T10:00:00"})]
added = nc.scan(rows, trees, doc, today="2026-11-28T11:00:00")
if added != ["a|t1"]:
    FAILS.append("scan added %s" % added)
if nc.scan(rows, trees, doc, today="2026-11-28T12:00:00"):
    FAILS.append("scan opened the same note twice")
now = datetime.datetime(2026, 11, 29, 12, tzinfo=datetime.timezone.utc)
if [k for k, _ in nc.late(24, doc, now)] != ["a|t1"]:
    FAILS.append("a check open 25 hours is not late")
nc.close("t1", "fixed", "pin moved to the gate", doc)
if nc.open_checks(doc):
    FAILS.append("close left the check open")
rows[0][1]["updated_at"] = "2026-11-29T09:00:00"
if nc.scan(rows, trees, doc, today="2026-11-29T10:00:00") != ["a|t1"]:
    FAILS.append("an edited note was not checked again")

if FAILS:
    print("test_note_checks: %d failure(s)" % len(FAILS))
    for f in FAILS:
        print("  " + f)
    sys.exit(1)
print("test_note_checks: ok")
