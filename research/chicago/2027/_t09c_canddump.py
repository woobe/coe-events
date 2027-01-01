#!/usr/bin/env python3
"""Dump full candidate items for my 3 venues (source page / gallery / alt provenance)."""
import json, os

base = os.path.dirname(os.path.abspath(__file__))
MY = ('the-rookery', 'uic-meetings-and-conferences', 'aloft-chicago-downtown-river-north')

cand = json.load(open(os.path.join(base, '_t09_candidates.json')))
mine = [c for c in cand if c.get('venue_slug') in MY]
for c in mine:
    print(json.dumps(c, ensure_ascii=False))

print('\n=== discovery captures available ===')
d = os.path.join(base, 'captures', 'discovery')
for f in sorted(os.listdir(d)):
    print(' -', f, os.path.getsize(os.path.join(d, f)))
