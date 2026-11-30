"""Mock 2: My trees without Find people, and your Following list with search on top (AllTrails).

Built from real screens: Hidde's My trees screenshot (2026-11-30) and the iOS Find people
screen (out/tmp/walk1126/p1-42-findpeople.png), which is the same People.swift page.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

mytrees_src, people_src, out = sys.argv[1:4]
GAB = "ios/AncientTrees/AncientTrees/Fonts/Gabarito-Bold.ttf"
SF = "/System/Library/Fonts/SFNS.ttf"
INK = (35, 45, 30)

# --- panel 1: My trees, the Find people disc gone ---------------------------
a = Image.open(mytrees_src).convert("RGB")
d = ImageDraw.Draw(a)
d.rectangle((665 - 50, 211, 735, 250 + 52), fill=(246, 246, 246))
# point at "8 following": that is where Find people now lives
d.rounded_rectangle((308, 254, 462, 298), radius=22, outline=(76, 110, 45), width=4)
a = a.crop((0, 0, 735, 1000))

# --- panel 2: Following, search field on top --------------------------------
p = Image.open(people_src).convert("RGB")
W, H = p.size
s = 1.113  # displayed to original
b = Image.new("RGB", (W, int(2200)), (255, 255, 255))
b.paste(p.crop((0, 0, W, int(466))), (0, 0))
dd = ImageDraw.Draw(b)
# title: Find people -> Following
dd.rectangle((int(420 * s), int(180 * s), int(780 * s), int(250 * s)), fill=(255, 255, 255))
f = ImageFont.truetype(GAB, 49)
dd.text((W / 2, int(214 * s)), "Following", font=f, fill=INK, anchor="mm")
# the list straight under the field (no Share row, no SUGGESTED header)
top_src = int(722 * s)
dst = 500
b.paste(p.crop((0, top_src, W, H)), (0, dst))
shift = dst - top_src
# Follow -> Following (a white pill: you already follow them)
sf = ImageFont.truetype(SF, 40)
try:
    sf.set_variation_by_name("Semibold")
except Exception:
    pass
for cy in (822, 1029, 1237, 1444, 1652, 1849, 2038, 2227, 2415):
    y = int(cy * s) + shift
    box = (int(722 * s), y - 50, int(982 * s), y + 50)
    dd.rounded_rectangle((box[0] - 4, box[1] - 4, box[2] + 4, box[3] + 4), radius=56, fill=(255, 255, 255))
    dd.rounded_rectangle(box, radius=50, fill=(255, 255, 255), outline=(222, 222, 218), width=3)
    dd.text(((box[0] + box[2]) / 2, y), "Following", font=sf, fill=INK, anchor="mm")
b = b.crop((0, 0, W, 2200))

# --- side by side, same height ----------------------------------------------
h = 1000
b = b.resize((int(W * h / 2200), h))
pair = Image.new("RGB", (a.width + 60 + b.width, h), (255, 255, 255))
pair.paste(a, (0, 0))
pair.paste(b, (a.width + 60, 0))
pair.save(out)
