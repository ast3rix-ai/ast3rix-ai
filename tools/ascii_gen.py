#!/usr/bin/env python3
"""Convert the GitHub avatar into neofetch-style ASCII art."""
import os
import sys
import urllib.request
from PIL import Image, ImageOps, ImageEnhance

SRC = os.path.join(os.path.dirname(__file__), "avatar.png")
AVATAR_URL = "https://avatars.githubusercontent.com/u/213727605?v=4"

if not os.path.exists(SRC):
    urllib.request.urlretrieve(AVATAR_URL, SRC)

# density ramp: dark -> bright (for dark terminal background, bright pixels get dense chars)
RAMP = " .,:;i|+*%kM@"

def main(width=50, crop_l=0.16, crop_r=0.84, crop_t=0.02, crop_b=0.98,
         contrast=1.35, floor=52):
    img = Image.open(SRC).convert("L")
    w, h = img.size
    img = img.crop((int(w*crop_l), int(h*crop_t), int(w*crop_r), int(h*crop_b)))
    img = ImageOps.autocontrast(img, cutoff=1)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    cw, ch = img.size
    height = int(width * (ch / cw) * 0.5)
    img = img.resize((width, height))
    px = img.load()
    lines = []
    for y in range(height):
        row = []
        for x in range(width):
            v = px[x, y]
            if v < floor:
                row.append(" ")
            else:
                idx = int((v - floor) / (255 - floor) * (len(RAMP) - 1))
                row.append(RAMP[idx])
        lines.append("".join(row).rstrip())
    print("\n".join(lines))

if __name__ == "__main__":
    args = [float(a) for a in sys.argv[1:]]
    main(*[int(args[0])] if args[:1] else [], *args[1:])
