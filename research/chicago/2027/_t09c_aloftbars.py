#!/usr/bin/env python3
"""Check 008.avif (and 009/010 for completeness) for solid pillarbox bars at edges."""
from PIL import Image
import os
BASE = os.path.dirname(os.path.abspath(__file__))

def check(fn):
    im = Image.open(os.path.join(BASE, 'captures', 'photos', fn)).convert('RGB')
    w, hgt = im.size
    def col_dark(x):
        vals = [im.getpixel((x, y)) for y in range(0, hgt, max(1, hgt // 60))]
        return sum(1 for p in vals if max(p) < 25), len(vals)
    left = [col_dark(x) for x in range(0, 10)]
    right = [col_dark(w - 1 - x) for x in range(0, 10)]
    solid_left = all(d >= t - 1 for d, t in left[:4])
    solid_right = all(d >= t - 1 for d, t in right[:4])
    print(f'{fn}: size={im.size} solid_bar_left={solid_left} solid_bar_right={solid_right}')
    print('   left cols dark/total:', left)
    print('   right cols dark/total:', right)

for fn in ('008.avif', '009.avif', '010.avif', '011.avif'):
    check(fn)
