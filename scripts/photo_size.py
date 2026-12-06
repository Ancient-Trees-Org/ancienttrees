#!/usr/bin/env python3
"""How big a reader's photograph is, so a small one is flagged before anyone judges it.

Why (Hidde, 2026-12-06, after a former story-platform founder warned about
photo-claim agencies: "timmer dit traject echt helemaal goed dicht"): a phone
photograph arrives here at 1600 pixels on its long edge or more. One under
1000 is most often saved from a website or a social feed, which is how a
photographer's picture ends up on our page under a reader's name. The four
small reader photographs the audit of that day found (Adelaide 640, Daintree
194, Malta 365, Richard Bong 425) all turned out to be doubtful; each had
been judged by eye, where nothing said the file was small.

So the size is measured, never guessed: every waiting reader photograph on
this machine (out/sightings/, where fetch_waiting_photos.py and the inbox put
them) is read here, and a small one is SMALL in the judge's list. Small is
never a verdict on its own (an old phone, a crop): it means look for the other
signs (BRIEF_READER_JUDGE.md "A photograph that may not be theirs") and say
in the verdict why it is theirs, or hold it as `doubt_photo` and ask.

Reads JPEG and PNG headers itself, so it needs no Pillow on a runner.

    python3 scripts/photo_size.py --small          # every small photo waiting on disk
    python3 scripts/photo_size.py <file>...        # long edge of each file
"""
import glob
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out", "sightings")

SMALL_EDGE = 1000  # pixels on the long edge; a phone photograph arrives at 1600+


def size(path):
    """(width, height) from the file's own header, or None when unreadable."""
    try:
        with open(path, "rb") as fh:
            head = fh.read(26)
            if head[:8] == b"\x89PNG\r\n\x1a\n":
                w, h = struct.unpack(">II", head[16:24])
                return w, h
            if head[:2] != b"\xff\xd8":
                return None
            fh.seek(2)
            while True:
                b = fh.read(1)
                while b and b != b"\xff":
                    b = fh.read(1)
                while b == b"\xff":
                    b = fh.read(1)
                if not b:
                    return None
                marker = b[0]
                if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                    continue
                if marker == 0xD9:
                    return None
                seg = fh.read(2)
                if len(seg) < 2:
                    return None
                length = struct.unpack(">H", seg)[0]
                # Start-of-frame markers carry the size (not DHT C4, JPG C8, DAC CC).
                if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                    data = fh.read(5)
                    h, w = struct.unpack(">HH", data[1:5])
                    return w, h
                fh.seek(length - 2, 1)
    except OSError:
        return None


def long_edge(path):
    s = size(path)
    return max(s) if s else None


def is_small(path):
    edge = long_edge(path)
    return edge is not None and edge < SMALL_EDGE


def mark(path):
    """'' for an ordinary photograph, 'SMALL 640 px' for a small one (for list lines)."""
    edge = long_edge(path)
    return f"SMALL {edge} px" if edge is not None and edge < SMALL_EDGE else ""


def small_on_disk(folder=OUT):
    """[(file, long edge)] for every small reader photograph waiting on this machine."""
    out = []
    for f in sorted(glob.glob(os.path.join(folder, "*.jpg")) + glob.glob(os.path.join(folder, "*.png"))):
        edge = long_edge(f)
        if edge is not None and edge < SMALL_EDGE:
            out.append((os.path.relpath(f, ROOT), edge))
    return out


def main(argv):
    if argv[:1] == ["--small"]:
        rows = small_on_disk()
        for f, edge in rows:
            print(f"SMALL {edge:>5} px  {f}")
        print(f"photo_size: {len(rows)} small photograph(s) waiting (long edge under {SMALL_EDGE} px); "
              "look for the other signs and say why each is theirs, or hold as doubt_photo")
        return 0
    if not argv:
        print(__doc__)
        return 2
    for f in argv:
        print(f"{long_edge(f) or '?':>5}  {f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
