#!/usr/bin/env python3
"""Check top/bottom letterbox bars on 009/010 (and 007/011 for completeness)."""
from PIL import Image
import os
BASE = os.path.dirname(os.path.abspath(__file__))

def row_dark(im, y, w, hgt):
    vals = [im.getpixel((x, y)) for x in range(0, w, max(1, w // 80))]
    return sum(1 for p in vals if max(p) < 25), len(vals)

for fn in ('007.avif', '009.avif', '010.avif', '011.avif'):
    im = Image.open(os.path.join(BASE, 'captures', 'photos', fn)).convert('RGB')
    w, hgt = im.size
    top = [row_dark(im, y, w, hgt) for y in range(0, 12)]
    bot = [row_dark(im, hgt - 1 - y, w, hgt) for y in range(0, 12)]
    solid_top = all(d >= t - 1 for d, t in top[:5])
    solid_bot = all(d >= t - 1 for d, t in bot[:5])
    print(f'{fn}: size={im.size} solid_top={solid_top} solid_bottom={solid_bot}')
    if solid_top or solid_bot:
        # measure bar height
        tb = 0
        for y in range(0, hgt):
            d, t = row_dark(im, y, w, hgt)
            if d >= t - 1:
                tb += 1
            else:
                break
        bb = 0
        for y in range(hgt - 1, -1, -1):
            d, t = row_dark(im, y, w, hgt)
            if d >= t - 1:
                bb += 1
            else:
                break
        print(f'   bar height top={tb}px bottom={bb}px of {hgt}px')
