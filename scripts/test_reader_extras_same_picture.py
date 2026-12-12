"""reader_extras.same_picture(): two different shots whose 8x8 hashes nearly
agree are not one photograph (2026-12-12, the Talmaplein wingnut's second
crown view was recorded already_live and left off the page).

    python3 scripts/test_reader_extras_same_picture.py
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw  # noqa: E402

import reader_extras as rx  # noqa: E402


def scene(path, branches, cloud=False):
    im = Image.new("RGB", (600, 800), (90, 140, 220))
    d = ImageDraw.Draw(im)
    if cloud:
        d.ellipse([-80, 80, 170, 420], fill=(235, 238, 245))
    d.rectangle([0, 600, 600, 800], fill=(60, 50, 40))
    for x0, y0, x1, y1 in branches:
        d.line([x0, y0, x1, y1], fill=(40, 30, 20), width=14)
    im.save(path, quality=90)


def main():
    tmp = tempfile.mkdtemp()
    a = os.path.join(tmp, "a.jpg")
    b = os.path.join(tmp, "b.jpg")
    a2 = os.path.join(tmp, "a2.jpg")
    scene(a, [(300, 600, 100, 200), (300, 600, 500, 150), (300, 600, 300, 100)])
    scene(b, [(250, 600, 50, 300), (250, 600, 550, 250), (250, 600, 420, 90), (250, 600, 120, 120)], cloud=True)
    Image.open(a).resize((450, 600)).save(a2, quality=70)
    assert bin(rx.ahash(a) ^ rx.ahash(b)).count("1") <= 6, "the scenes must fool the 8x8 hash, as the real two did"
    assert rx.same_picture(a, a2), "a re-encoded, resized copy is the same picture"
    assert not rx.same_picture(a, b), "two different shots of a crown against sky are not"
    print("ok")


if __name__ == "__main__":
    main()
