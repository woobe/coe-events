#!/usr/bin/env python3
"""UIC source-page context: alt text + room/space names around the 12 image assets."""
import re, html, os
BASE = os.path.dirname(os.path.abspath(__file__))
h = open(os.path.join(BASE, 'captures', 'discovery', 'uic-meetings-conferences.html'), encoding='utf-8', errors='replace').read()
print('page bytes:', len(h))

ids = ['MC_Slides_Meet_Room603','MC_Slides_Meet_SCWRoom204','MC_Slides_Meet_SCWRoom216','MC_HomeBanner',
       'Cardinal1','ILARM1','Monarch1','RM301.3','MC_Slides_Meet_SCWThompson','MC_Slides_Meet_SSBconferenceA',
       'MC_Slides_Meet_SSBconferenceB','SC_Tile_SCW']
print('\n=== ASSET CONTEXT (alt + nearby) ===')
for i in ids:
    j = h.find(i)
    if j < 0:
        print(i, ': NOT FOUND')
        continue
    seg = h[max(0, j-700):j+700]
    txt = html.unescape(re.sub(r'<[^>]+>', ' ', seg))
    txt = re.sub(r'\s+', ' ', txt).strip()
    print('---', i, ':', txt[:340])

print('\n=== HEADINGS ===')
for m in re.finditer(r'<(h[1-4])[^>]*>(.*?)</\1>', h, re.S | re.I):
    t = html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
    if t:
        print(f'[{m.group(1)}]', t[:130])

print('\n=== ALT TEXTS (unique, non-filename) ===')
seen = set()
for m in re.finditer(r'alt="([^"]*)"', h, re.I):
    a = html.unescape(m.group(1)).strip()
    if a and a not in seen and not re.search(r'\.(jpg|jpeg|png|webp|avif|gif)$', a, re.I):
        seen.add(a)
        print(' -', a[:160])
