#!/usr/bin/env python3
"""Render the website's flat square flags (flag-icons 7.2.3, MIT) into the app's
asset catalog, Flags/<cc>, as 192 px pictures. Re-runnable, on a Mac.

PICTURES, NOT THE SVG (Hidde, 2026-12-22: "de japan vlag is afgesneden"). iOS
reads a clip path that sits under a transform in the wrong place, which cut or
emptied about sixty of the 257 (Japan's disc, the stars of the United States).
Quick Look draws them as a browser does. 192 covers the largest, 52 pt at 3x.
android/generate_flags.py takes its pictures from here."""
import glob, json, os, shutil, subprocess, tempfile

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(ROOT, "site", "public", "flags")
dst = os.path.join(ROOT, "ios", "AncientTrees", "AncientTrees", "Assets.xcassets", "Flags")
os.makedirs(dst, exist_ok=True)
json.dump({"info": {"author": "xcode", "version": 1}, "properties": {"provides-namespace": True}},
          open(os.path.join(dst, "Contents.json"), "w"), indent=2)
svgs = sorted(glob.glob(os.path.join(src, "*.svg")))
with tempfile.TemporaryDirectory() as tmp:
    for i in range(0, len(svgs), 40):
        subprocess.run(["qlmanage", "-t", "-s", "192", "-o", tmp] + svgs[i:i + 40], check=True, capture_output=True)
    for f in svgs:
        cc = os.path.basename(f)[:-4]
        d = os.path.join(dst, cc + ".imageset")
        os.makedirs(d, exist_ok=True)
        for old in glob.glob(os.path.join(d, "*.svg")):
            os.remove(old)
        picture = Image.open(os.path.join(tmp, cc + ".svg.png")).convert("RGB")
        assert picture.size == (192, 192), cc
        picture.quantize(256, dither=Image.Dither.NONE).save(os.path.join(d, cc + ".png"), optimize=True)
        json.dump({"images": [{"filename": cc + ".png", "idiom": "universal"}],
                   "info": {"author": "xcode", "version": 1}},
                  open(os.path.join(d, "Contents.json"), "w"), indent=2)
shutil.copy(os.path.join(src, "LICENSE.txt"), os.path.join(ROOT, "ios", "AncientTrees", "FLAGS-LICENSE.txt"))
print(len(svgs), "flags")
