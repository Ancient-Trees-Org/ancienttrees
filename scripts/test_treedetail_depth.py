"""Build 47 crashed opening a tree: TreeDetail.body's view type was so deeply nested
that Swift overflowed a phone's 1 MB main stack (the simulator's 8 MB hides it).
b52273926 wrapped every section in AnyView. No machine here can run the phone, so
this reads the source: each section view must stay inside AnyView(...) in the body.
"""
import re
import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "ios/AncientTrees/AncientTrees/Screens/TreeDetail.swift"
SECTIONS = ["header", "mineStatus", "suggestionCard", "ownFacts", "draftFields", "seasonsRow", "yourPhotos",
            "story", "morePhotosRow", "notesSection", "gettingThere", "WorthItView(tree: tree, edit: editRow)",
            "whereNext", "facts", "photographerLine"]


class TestTreeDetailDepth(unittest.TestCase):
    def test_every_section_is_type_erased(self):
        text = SRC.read_text()
        for s in SECTIONS:
            wrapped = "AnyView(" + s + ")"
            self.assertIn(wrapped, text, f"{s} must be wrapped in AnyView (build 47 stack overflow)")
            bare = re.findall(r"^\s*(?:if [^\n{]*\{\s*)?" + re.escape(s) + r"(?:\s*\})?\s*$", text, re.M)
            self.assertEqual(bare, [], f"{s} stands bare in a view body: {bare}")


if __name__ == "__main__":
    sys.exit(unittest.main())
