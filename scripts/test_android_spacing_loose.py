"""A spacing reason keeps covering its gap when a species row's tree count grows
(android_spacing.loose; the job went red on 2026-11-25 when Oriental Plane went
from 70 to 75 trees)."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import android_spacing as a  # noqa: E402


class LooseTest(unittest.TestCase):
    def test_a_count_does_not_change_the_key(self):
        self.assertEqual(a.loose("Growing near you first -> Oriental Plane, Platanus orientalis, 70"),
                         a.loose("Growing near you first -> Oriental Plane, Platanus orientalis, 1,075"))

    def test_other_numbers_stay(self):
        self.assertEqual(a.loose("116-136 years right"), "116-136 years right")
        self.assertEqual(a.loose("tab-discover left"), "tab-discover left")

    def test_the_judge_uses_it(self):
        allowed = [{"what": "x -> Oak, Quercus robur, 70", "why": "header frame"}]
        self.assertIn(a.loose("x -> Oak, Quercus robur, 75"), {a.loose(r["what"]) for r in allowed})

    def test_a_lone_number_pairs_nothing(self):
        # 2026-12-17: a Trending rank "1" paired a heart count "1" across the screen.
        ios = {"id": "", "label": "1"}
        android = {"id": "", "text": "1", "desc": ""}
        self.assertEqual(a.keys_ios(ios), [])
        self.assertEqual(a.keys_android(android), [])
        self.assertTrue(a.keys_ios({"id": "", "label": "116-136 years"}))

    def test_a_word_on_a_visitors_photograph_pairs_only_one_on_a_photograph(self):
        # 2026-12-27: Trending's "London" paired the city tag on a new photograph.
        def i(id_, label, x, y, w, h):
            return {"t": "StaticText", "id": id_, "label": label, "x": x, "y": y, "w": w, "h": h, "s": "fixed"}

        def n(text, x, y, tile):
            return {"id": "", "text": text, "desc": "", "x": x, "y": y, "w": 53, "h": 18, "cls": "TextView",
                    "clk": False, "tile": tile, "s": "fixed"}
        row = i("", "London", 107, 540, 53, 18)
        tag = i("", "London", 24, 860, 40, 12)
        tile = i("visitor-tile", "", 16, 700, 120, 180)
        self.assertEqual(a.match([row], [n("London", 290, 69, True)]), [])
        got = a.match([row, tile, tag], [n("London", 107, 541, False), n("London", 24, 861, True)])
        self.assertEqual([(e["y"], m["y"]) for e, m in got], [(540, 541), (860, 861)])

    def test_the_dump_knows_what_stands_on_a_tile(self):
        xml = ('<hierarchy><node class="View" bounds="[0,0][402,874]"><node class="View" resource-id="visitor-tile" '
               'bounds="[16,100][136,280]"><node class="TextView" text="London" bounds="[24,250][64,262]"/></node>'
               '<node class="TextView" text="Trending" bounds="[24,300][90,318]"/></node></hierarchy>')
        got = {x["text"]: x["tile"] for x in a.android_nodes(xml.replace("<node ", f'<node package="{a.PACKAGE}" '), 160, 874) if x["text"]}
        self.assertEqual(got, {"London": True, "Trending": False})


if __name__ == "__main__":
    unittest.main()
