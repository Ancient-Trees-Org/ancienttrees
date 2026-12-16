"""A Seasons tile opens the viewer on that season's photographs only (2026-12-16, fwo_001).

Reads the sources: the tile carries every shot index of its season, the tile's
script hands them to the opener, and the viewer pages inside them.
"""
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
TD = (ROOT / "site/src/components/TreeDetail.astro").read_text()
PF = (ROOT / "site/src/components/PhotoFigure.astro").read_text()
CSS = (ROOT / "site/public/assets/style.css").read_text()


class SeasonViewer(unittest.TestCase):
    def test_tile_carries_its_season_shots(self):
        self.assertIn("data-open-all={s.all}", TD)
        self.assertIn('all: idx.join(",")', TD)

    def test_tile_hands_them_to_the_opener(self):
        self.assertIn("data-only", TD)

    def test_viewer_pages_inside_them(self):
        self.assertIn("d.dataset.only", PF)
        self.assertIn("delete d.dataset.only", PF)

    def test_counter_hidden_when_filtered(self):
        self.assertIn("dialog.photo-view[data-only] .pv-count", CSS)


if __name__ == "__main__":
    unittest.main()
