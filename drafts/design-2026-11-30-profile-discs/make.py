"""Mock: Find people joins the bell and the gear in one row (from Hidde's screenshot, 2026-11-30)."""
import sys
from PIL import Image, ImageDraw

src = sys.argv[1]
out = sys.argv[2]
im = Image.open(src).convert("RGB")
BG = (246, 246, 246)
R = 46  # half the crop box: disc radius ~38 px plus its shadow

def crop(cx, cy):
    return im.crop((cx - R, cy - R, cx + R, cy + R))

bell = crop(563, 168)
person = crop(665, 250)

C = 42  # disc radius plus a hair of shadow, round so no neighbour comes along
mask = Image.new("L", (2 * R, 2 * R), 0)
ImageDraw.Draw(mask).ellipse((R - C, R - C + 1, R + C, R + C + 2), fill=255)

new = im.copy()
d = ImageDraw.Draw(new)
# take away the old bell and Find people
d.ellipse((563 - C, 168 - C, 563 + C, 168 + C + 3), fill=BG)
d.rectangle((665 - 50, 211, 735, 250 + 52), fill=BG)
# one row, same 102 px pitch as bell to gear today: Find people, bell, gear
new.paste(person, (461 - R, 168 - R), mask)
new.paste(bell, (563 - R, 168 - R), mask)

top = 0
bottom = 560
pair = Image.new("RGB", (735 * 2 + 40, bottom - top), (255, 255, 255))
pair.paste(im.crop((0, top, 735, bottom)), (0, 0))
pair.paste(new.crop((0, top, 735, bottom)), (735 + 40, 0))
pair.save(out)
