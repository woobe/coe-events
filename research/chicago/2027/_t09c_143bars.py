#!/usr/bin/env python3
"""Check 143.avif for pillarbox bars: sample edge columns/rows for near-black uniform pixels."""
from PIL import Image
import os
BASE = os.path.dirname(os.path.abspath(__file__))
im = Image.open(os.path.join(BASE, 'captures', 'photos', '143.avif')).convert('RGB')
w, hgt = im.size
print('size:', im.size)

def col_profile(x):
    px = [im.getpixel((x, y)) for y in range(0, hgt, max(1, hgt // 40))]
    dark = sum(1 for p in px if max(p) < 30)
    return dark, len(px)

def row_profile(y):
    px = [im.getpixel((x, y)) for x in range(0, w, max(1, w // 40))]
    dark = sum(1 for p in px if max(p) < 30)
    return dark, len(px)

print('left cols  dark/total:', [(x, *col_profile(x)) for x in range(0, 12)])
print('right cols dark/total:', [(x, *col_profile(w - 1 - x)) for x in range(0, 12)])
print('top rows    dark/total:', [(y, *row_profile(y)) for y in range(0, 8)])
print('bottom rows dark/total:', [(y, *row_profile(hgt - 1 - y)) for y in range(0, 8)])
