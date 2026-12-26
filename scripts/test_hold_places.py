#!/usr/bin/env python3
"""hold_places.py holds the place a gate names, and nothing on a fault in code.

    python3 scripts/test_hold_places.py

The lines are the ones that stopped deploys in December 2026.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hold_places as hp  # noqa: E402

CHANGED = {
    "akaroa": {"city": "Akaroa", "ids": {"akr_001", "akr_002"}},
    "bradford-on-avon": {"city": "Bradford on Avon", "ids": {"bfa_001"}},
    "copenhagen": {"city": "Copenhagen", "ids": {"cop_064"}},
    "fort-lauderdale": {"city": "Fort Lauderdale", "ids": {"ftl_018"}},
    "imer": {"city": "Imer", "ids": {"imr_001"}},
    "nice": {"city": "Nice", "ids": {"nce_001"}},
    "stuttgart": {"city": "Stuttgart", "ids": {"stu_001"}},
    "york": {"city": "York", "ids": {"yrk_001"}},
}
AKAROA = ("1 city hero photo(s) soft while a bigger one is available: Akaroa: hero The Giant "
          "Tōtara of Montgomery Park is 500px while a 768px photo sits in the same city")


class Feed(unittest.TestCase):
    """feedshape.py: a tree without translated titles goes live in English (hsn_001, 2026-12-26)."""

    def lost(self, field):
        import feedshape
        row = {"id": "a", "story": "x", "titles": {"nl": "De eik", "de": "Die Eiche"}}
        new = dict(row, id="b")
        if field == "titles.de":
            new["titles"] = {"nl": "De eik"}
        else:
            new.pop(field)
        return feedshape.compare("/api/trees.json", {"trees": [row, row]}, {"trees": [row, new]})

    def test_a_missing_title_stops_nothing(self):
        self.assertEqual(self.lost("titles"), [])
        self.assertEqual(self.lost("titles.de"), [])

    def test_a_missing_story_still_stops(self):
        self.assertTrue(self.lost("story"))

    def test_the_whole_field_gone_still_stops(self):
        import feedshape
        self.assertTrue(feedshape.compare("/api/trees.json", {"trees": [{"id": "a", "titles": {"nl": "x"}}]},
                                          {"trees": [{"id": "a"}]}))


class Named(unittest.TestCase):
    def holds(self, line, *slugs):
        self.assertEqual(hp.decide([line], CHANGED)[0], set(slugs), line)

    def test_the_lines_of_december(self):
        self.holds(AKAROA, "akaroa")
        self.holds('species "London Plane" carries 2 scientific names, hard rule 9 allows one: '
                   '"Platanus x acerifolia" in alkmaar and others; "Platanus x hispanica" in bradford-on-avon',
                   "bradford-on-avon")
        self.holds("FAIL imer: imr_001 has a pin the reader placed by hand", "imer")
        self.holds("copenhagen/black-walnut-of-vestre-kirkegard.html: explains our own publishing rule", "copenhagen")
        self.holds("copenhagen.html: explains our own publishing rule", "copenhagen")
        self.holds("1 species on the pt map are English, e.g. Parrotia persica (cop_064): show it through "
                   "site/src/lib/tree-lang.ts (treeNameIn, speciesIn)", "copenhagen")
        self.holds("ftl_018: its photograph has no measured width; run", "fort-lauderdale")
        self.holds("de/stuttgart     2 problem(s)", "stuttgart")

    def test_a_fault_in_code_holds_nothing(self):
        for line in ("deploy.yml no longer runs scripts/pagecheck.py before the upload",
                     "133 new indexable urls against a limit of 80",
                     "explore.html: a nice page in the new york style broke",
                     "lisbon.html: em dash in rendered text (hard rule 3)"):
            self.holds(line)

    def test_one_line_about_code_stops_the_rest_too(self):
        self.assertEqual(hp.decide([AKAROA, "sitemap.xml is missing"], CHANGED)[0], set())

    def test_new_york_is_not_york(self):
        self.holds("new-york/elm.html: em dash in rendered text")

    def test_many_places_at_once_is_a_script(self):
        many = {"p%d" % i: {"city": "P%d" % i, "ids": set()} for i in range(9)}
        self.assertEqual(hp.decide(["p%d.html: x" % i for i in range(9)], many)[0], set())


class Lines(unittest.TestCase):
    def test_every_gate_is_read(self):
        self.assertEqual(hp.fault_lines("qa", ["qa: fine", "QA FAILED: 1 problem(s) in 9 pages", "  - " + AKAROA]), [AKAROA])
        self.assertEqual(hp.fault_lines("preflight", ["NOTE a", "FAIL b", "preflight: 1 problems"]), ["FAIL b"])
        self.assertEqual(hp.fault_lines("i18n", ["de/graz    clean", "de/vienna    1 problem(s)", "    x"]),
                         ["de/vienna    1 problem(s)"])
        # Astro's own output, from the deploy of 2026-12-15 13:44 UTC.
        said = ["14:15:00 [build] Rearranging server assets...", "", " generating static routes ",
                'species "London Plane" carries 2 scientific names, hard rule 9 allows one: '
                '"Platanus x acerifolia" in alkmaar and others; "Platanus x hispanica" in bradford-on-avon',
                "  Location:", "    /site/node_modules/astro/dist/core/render/route-cache.js:64:16",
                "  Stack trace:", "    at checkSpeciesNames (species.mjs:95:27)"]
        got = hp.fault_lines("build", said)
        self.assertEqual(len(got), 1, got)
        self.assertEqual(hp.decide(got, CHANGED)[0], {"bradford-on-avon"})
        self.assertEqual(hp.fault_lines("build", ["14:15:00 [build] x", "sh: killed"]), [])


if __name__ == "__main__":
    unittest.main()
