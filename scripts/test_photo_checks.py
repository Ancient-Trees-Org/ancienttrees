#!/usr/bin/env python3
"""The four gaps behind the Elephant-Trunk Fig of Tilaran (Hidde, 2026-12-18):
a screenshot with plain bands went live, a lead was the fig next door, one
picture stood on two trees, and new rules were never run over the old pages."""
import json
import os
import random
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageFilter  # noqa: E402

import lead_photo as lp  # noqa: E402
import photo_checks as pc  # noqa: E402
import sightings_publish as sp  # noqa: E402


def scene(seed, size=(1200, 1600)):
    """A picture with something everywhere, different for every seed."""
    r = random.Random(seed)
    im = Image.new("RGB", (24, 32))
    im.putdata([tuple(r.randrange(256) for _ in range(3)) for _ in range(24 * 32)])
    im = im.resize(size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(3))
    # Fine grain, or it is a blurred picture by our own rule (2026-12-27).
    return Image.blend(im, Image.effect_noise(size, 90).convert("RGB"), 0.3)


def banded(im, colour, share=0.1, sides=False):
    out = im.copy()
    w, h = im.size
    if sides:
        out.paste(colour, (0, 0, int(w * share), h))
        out.paste(colour, (w - int(w * share), 0, w, h))
    else:
        out.paste(colour, (0, 0, w, int(h * share)))
        out.paste(colour, (0, h - int(h * share), w, h))
    return out


class PhotoChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.saved = pc.ROOT, pc.LEDGER, pc.CACHE
        pc.ROOT = self.tmp
        pc.LEDGER = os.path.join(self.tmp, "photo-checks.json")
        pc.CACHE = os.path.join(self.tmp, "cache.json")
        self.ledger({})

    def tearDown(self):
        pc.ROOT, pc.LEDGER, pc.CACHE = self.saved
        shutil.rmtree(self.tmp)

    def ledger(self, rules, allowed=()):
        with open(pc.LEDGER, "w") as fh:
            json.dump({"rules": rules, "allowed": list(allowed)}, fh)

    def file(self, name, im, quality=90):
        p = os.path.join(self.tmp, name)
        im.save(p, "JPEG", quality=quality)
        return p

    def test_a_photograph_too_small_for_a_page_is_refused_on_every_route(self):
        """194 by 227 pixels, stretched over the page (the OMG Tree, 2026-12-26)."""
        tiny = self.file("tiny.jpg", scene(3, (194, 227)))
        self.assertIn("too small", pc.problem(tiny, "x", "x_001", rows=[]))
        with self.assertRaises(pc.NeedsALook):
            sp.write_image(tiny, os.path.join(self.tmp, "page.jpg"))
        self.assertIsNone(pc.small_problem(self.file("ok.jpg", scene(3, (240, 320)))))
        cities = os.path.join(self.tmp, "data", "cities")
        os.makedirs(cities)
        with open(os.path.join(cities, "x.json"), "w") as fh:
            json.dump({"trees": [{"id": "x_001", "photo": {"url": "u/tiny.jpg", "status": "approved",
                                                          "width": 194, "height": 227}}]}, fh)
        self.assertEqual(pc.small_live(), [("x", "x_001", 0, 194, 227)])
        self.ledger({}, [{"rule": "small", "photo": "tiny", "why": "its maker confirmed it"}])
        self.assertIsNone(pc.small_problem(tiny))

    def test_a_blurred_photograph_is_refused_on_every_route(self):
        """A thumbnail blown up to 1,206 pixels led the Boller Oak's page (Hidde, 2026-12-27)."""
        blown_up = self.file("oak.jpg", scene(5).resize((150, 200)).resize((1200, 1600), Image.BICUBIC))
        self.assertIn("nothing in it is sharp", pc.problem(blown_up, "x", "x_001", rows=[]))
        with self.assertRaises(pc.NeedsALook):
            sp.write_image(blown_up, os.path.join(self.tmp, "page.jpg"))
        self.assertIsNone(pc.blurry_problem(self.file("sharp.jpg", scene(5))))
        row = dict(self.row("x", "x_001", 0, blown_up), full=blown_up)
        self.assertIn("nothing sharp", pc.live_problems(pc.measured([row]))[0])
        self.ledger({}, [{"rule": "blurry", "photo": "oak", "why": "mist over the whole valley"}])
        self.assertIsNone(pc.blurry_problem(blown_up))

    def row(self, city, tid, n, path, reader=True):
        return {"city": city, "id": tid, "n": n, "file": path, "url": "u/" + os.path.basename(path),
                "reader": reader, "sid": None}

    def test_bands_of_any_colour_are_seen_on_two_opposite_edges(self):
        for colour in ((0, 0, 0), (255, 255, 255), (238, 180, 90)):
            self.assertTrue(pc.bars(banded(scene(1), colour)), colour)
            self.assertTrue(pc.bars(banded(scene(1), colour, sides=True)), colour)

    def test_a_plain_sky_is_no_band(self):
        im = scene(2)
        im.paste((150, 190, 240), (0, 0, 1200, 500))
        self.assertIsNone(pc.bars(im))
        self.assertIsNone(pc.bars(scene(2)))

    def test_no_route_writes_a_banded_file_until_its_maker_said_yes(self):
        src, dest = self.file("abc.jpg", banded(scene(3), (0, 0, 0))), os.path.join(self.tmp, "out.jpg")
        with self.assertRaises(pc.NeedsALook):
            sp.write_image(src, dest)
        self.assertFalse(os.path.exists(dest))
        self.ledger({}, [{"rule": "bars", "photo": "abc", "why": "its maker said yes"}])
        sp.write_image(src, dest)
        self.assertIsNone(pc.bars(dest))

    def test_the_album_round_a_photograph_is_cut_off_at_the_judge_s_box(self):
        im = Image.new("RGB", (740, 1600), (250, 250, 252))
        im.paste(scene(7).resize((740, 960)), (0, 300))
        im.paste((10, 120, 200), (60, 1300, 400, 1340))  # a row of thumbnails
        src, dest = self.file("abd.jpg", im), os.path.join(self.tmp, "cut.jpg")
        self.ledger({}, [{"rule": "bars", "photo": "abd", "why": "their own album", "crop": [0, 304, 740, 1256]}])
        self.assertEqual(sp.write_image(src, dest), (740, 952))
        self.assertIsNone(pc.bars(dest))

    def test_the_same_picture_on_another_tree_is_found_after_a_resize(self):
        a = self.file("a.jpg", scene(4))
        b = self.file("b.jpg", scene(4).resize((375, 500)), quality=60)
        rows = pc.measured([self.row("town", "twn_001", 0, a)])
        self.assertIn("twn_001", pc.twin_problem(b, "town", "twn_002", rows=rows))
        self.assertIsNone(pc.twin_problem(b, "town", "twn_001", rows=rows))
        self.assertIsNone(pc.twin_problem(self.file("c.jpg", scene(5)), "town", "twn_002", rows=rows))

    def test_a_photograph_taken_far_from_the_pin_waits_for_a_look(self):
        # der_001: "Its GPS is 80 km off, so no pin moved", and live all the same.
        os.makedirs(os.path.join(self.tmp, "data", "cities"))
        with open(os.path.join(self.tmp, "data", "cities", "derby.json"), "w") as fh:
            json.dump({"trees": [{"id": "der_001", "location": {"latitude": -17.3507, "longitude": 123.6699},
                                  "photo": {"url": "u", "sighting_id": "s-1"}}]}, fh)
        with open(os.path.join(self.tmp, "data", "sightings-processed.json"), "w") as fh:
            json.dump({"done": {"s-1": {"lat": -17.8240, "lon": 124.2339}}}, fh)
        src = self.file("s.jpg", scene(8))
        self.assertIn("km from our pin", pc.problem(src, "derby", "der_001", "s-1", rows=[], fix=(-17.8240, 124.2339)))
        self.assertIsNone(pc.problem(src, "derby", "der_001", "s-1", rows=[], fix=(-17.3510, 123.6702)))
        self.assertIsNone(pc.problem(src, "derby", "der_001", "s-1", rows=[], fix=(None, None)))
        self.assertTrue(pc.live_problems([])[0].startswith("derby/der_001"))
        self.ledger({}, [{"rule": "far", "photo": "s-1", "why": "the sign is in the picture"}])
        self.assertEqual(pc.live_problems([]), [])

    def test_the_live_pages_are_checked_and_the_line_names_the_place(self):
        rows = pc.measured([self.row("town", "twn_001", 0, self.file("a.jpg", scene(6))),
                            self.row("town", "twn_002", 1, self.file("b.jpg", scene(6), 70)),
                            self.row("ville", "vil_001", 0, self.file("c.jpg", banded(scene(7), (9, 9, 9))))])
        hits = pc.live_problems(rows)
        self.assertEqual(len(hits), 2)
        self.assertTrue(hits[0].startswith("ville/vil_001") and hits[1].startswith("town/twn_001"))

    def test_a_rule_never_run_over_the_live_pages_is_refused(self):
        self.ledger({"new rule": {"swept": None}})
        self.assertIn("new rule", pc.live_problems([])[0])

    def test_a_lead_is_not_swapped_without_the_same_tree_look(self):
        new, files, answer = {"url": "u/x.jpg"}, lp._files, sp.blind_answer
        part = ("the fork at head height", "left of the middle", "right of the middle")
        try:
            lp._files = lambda *a, **k: {}
            sp.blind_answer = lambda key: None
            self.assertIn("name a part", lp.swap_problem("town", "twn_001", new, [{}], ()))
            self.assertIn("no blind look", lp.swap_problem("town", "twn_001", new, [{}], part))
            sp.blind_answer = lambda key: {"same_tree": "no"}
            self.assertIn("says no", lp.swap_problem("town", "twn_001", new, [{}], part))
            sp.blind_answer = lambda key: {"same_tree": "yes", "anchor": {
                "feature": "a forked trunk", "in_a": "left of the middle", "in_b": "right of the middle"}}
            self.assertIsNone(lp.swap_problem("town", "twn_001", new, [{}], part))
        finally:
            lp._files, sp.blind_answer = files, answer


class BetweenBands(unittest.TestCase):
    """The reading behind "Did you take this photo yourself?" (2026-12-20)."""

    def picture(self, w, h, box, home=None):
        im = Image.new("RGB", (w, h))
        n = Image.frombytes("RGB", (30, 40), random.Random(7).randbytes(3600)).resize((box[2] - box[0], box[3] - box[1]))
        im.paste(n, box[:2])
        if home:
            im.paste((170, 170, 170), home)
        return im

    def test_a_screenshot_with_a_home_bar_keeps_only_the_photograph(self):
        im = self.picture(740, 1600, (0, 306, 740, 1292), (238, 1578, 502, 1586))
        _, top, _, bottom = pc.photo_between_bands(im)
        self.assertAlmostEqual(top, 306 / 1600, delta=0.012)
        self.assertAlmostEqual(bottom, 1292 / 1600, delta=0.012)
        self.assertIsNotNone(pc.bars(im))

    def test_bands_left_and_right(self):
        left, _, right, _ = pc.photo_between_bands(self.picture(1334, 750, (167, 0, 1167, 750)))
        self.assertAlmostEqual(left, 0.125, delta=0.012)
        self.assertAlmostEqual(right, 0.875, delta=0.012)

    def test_an_ordinary_photograph_is_not_asked(self):
        self.assertIsNone(pc.photo_between_bands(self.picture(900, 1200, (0, 0, 900, 1200))))
        self.assertIsNone(pc.photo_between_bands(self.picture(900, 1200, (0, 300, 900, 1200))))

    def test_all_four_carry_the_same_numbers(self):
        for f, limits in (("site/src/lib/image-downsize-js.ts", "from < 5 || H - to < 5 || to - from < 40 || bands < 10"),
                          ("ios/AncientTrees/AncientTrees/Kit/ScreenshotBars.swift", "from >= 5, H - to >= 5, to - from >= 40, bands >= 10"),
                          ("android/app/src/main/java/app/ancienttrees/ui/ScreenshotBars.kt", "from < 5 || lines - to < 5 || to - from < 40 || bands < 10")):
            with open(os.path.join(pc.ROOT, f), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn(limits, text, f)
            self.assertIn("worst < 1.5", text, f)


if __name__ == "__main__":
    unittest.main()
