#!/usr/bin/env python3
"""Build the small square exam badges used by the previous-year cards.

`images/exams/<id>-logo.webp` (from tools/build-exam-logos.js) is a 512px
square tile with a fixed 5% margin, and several emblems sit inside a lot of
extra white space. At the 46px the previous-year cards use, those look like a
faint smudge. This script trims each tile to the bounding box of its artwork,
centres that on a square white canvas with a small margin, and writes a 128px
`images/exams/badges/<id>.webp`. The full-size logo files are left untouched.

Requires python3 with Pillow. Run it by hand when the logo art changes:

    python3 tools/build-exam-badges.py
"""
import os

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "images", "exams")
OUT = os.path.join(SRC, "badges")
SIZE = 128
MARGIN = 0.07
WHITE_CUTOFF = 18

# Only the exams the previous-year cards list in CONFIG.PYEAR_EXAMS.
IDS = [
    "ssc",
    "railway",
    "rrb-ntpc",
    "guwahati-hc",
    "dhs-dme",
    "assam-police",
    "adre-grade-3",
    "adre-grade-4",
]


def badge(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    px = im.load()
    # Some source art still carries a light grey transparency checkerboard
    # (ssc-logo.webp); anything that light and colourless is background.
    for y in range(h):
        for x in range(w):
            if min(px[x, y]) >= 200:
                px[x, y] = (255, 255, 255)
    xs, ys = [], []
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if max(255 - r, 255 - g, 255 - b) > WHITE_CUTOFF:
                xs.append(x)
                ys.append(y)
    if xs:
        im = im.crop((min(xs), min(ys), max(xs) + 1, max(ys) + 1))
    side = int(max(im.size) * (1 + 2 * MARGIN))
    canvas = Image.new("RGB", (side, side), "white")
    canvas.paste(im, ((side - im.size[0]) // 2, (side - im.size[1]) // 2))
    return canvas.resize((SIZE, SIZE), Image.LANCZOS)


def main():
    os.makedirs(OUT, exist_ok=True)
    for exam in IDS:
        src = os.path.join(SRC, "%s-logo.webp" % exam)
        if not os.path.exists(src):
            print("missing:", src)
            continue
        badge(src).save(os.path.join(OUT, "%s.webp" % exam), "WEBP", quality=92, method=6)
        print("wrote images/exams/badges/%s.webp" % exam)


if __name__ == "__main__":
    main()
