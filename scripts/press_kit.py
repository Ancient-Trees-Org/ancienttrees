#!/usr/bin/env python3
"""The app picture on /press and in the press kit, replaced in one go.

Hidde, 2026-12-31, on the new press page: "moet wel de hele tijd uptodate
gehouden worden qua app fotos en getallen". The numbers are counted at every
build (site/src/lib/press.ts). The picture is made by hand, so release.py
reminds, and this puts a new one in both places at once.

    python3 scripts/press_kit.py <new app-screens.png>
"""
import os
import sys
import zipfile

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRESS = os.path.join(ROOT, "site", "public", "assets", "press")
KIT = os.path.join(PRESS, "ancient-trees-press-kit.zip")
INSIDE = "ancient-trees-press-kit/app-screens.png"


def replace(png, kit=KIT, press=PRESS):
    im = Image.open(png).convert("RGB")
    if im.width < 2000:
        sys.exit("too small for print: %d pixels wide, the kit's is 3840" % im.width)
    tmp = kit + ".new"
    with zipfile.ZipFile(kit) as old, zipfile.ZipFile(tmp, "w") as new:
        if INSIDE not in old.namelist():
            sys.exit("no %s in the kit" % INSIDE)
        for i in old.infolist():
            if i.filename != INSIDE:
                new.writestr(i, old.read(i.filename))
        new.write(png, INSIDE, zipfile.ZIP_DEFLATED)
    os.replace(tmp, kit)
    im.thumbnail((2080, 2080))
    im.save(os.path.join(press, "app-screens.jpg"), quality=86)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    replace(sys.argv[1])
    print("app picture replaced on /press and in the kit")
