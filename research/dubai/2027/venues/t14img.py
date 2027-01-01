#!/usr/bin/env python3
"""T14: extract image paths from JSON blobs + meta tags; list unique venue-photo candidates.
Usage: python3 t14img.py <relpath-under-captures>
"""
import re, sys, os, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
rel = sys.argv[1]
area, _, rel2 = rel.partition('/')
base = 'captures/venues' if area == 'venues' else 'captures/discovery'
data = open(os.path.join(ROOT, base, rel2), encoding='utf-8', errors='replace').read()

found = []
seen = set()
# meta og:image / twitter:image
for m in re.finditer(r'<meta[^>]+(?:property|name)="(og:image[^"]*|twitter:image)"[^>]+content="([^"]+)"', data, re.I):
    found.append(('meta:' + m.group(1), html.unescape(m.group(2))))
# JSON "image":"/path or full url" (handles escaped quotes \")
for m in re.finditer(r'\\?"(?:image|imageAlt|src|backgroundImage|img|photo|poster)\\?"\s*:\s*\\?"([^"\\]+?)(?:\\?"|")', data):
    u = m.group(1)
    if u.startswith('data:') or u.endswith('.svg'):
        continue
    found.append(('json', u))
# background-image url()
for m in re.finditer(r'url\((https?://[^)"\s]+|/[^)"\s]+)\)', data):
    u = m.group(1)
    if any(x in u.lower() for x in ['.svg', 'icon', 'logo', '.woff', '.js', '.css']):
        continue
    found.append(('css-url', u))

for kind, u in found:
    if u in seen:
        continue
    seen.add(u)
    fname = os.path.basename(u.split('?')[0])
    print(f"{kind:12s} {u[:130]}  #file={fname[:60]}")
print(f"\ntotal unique: {len(seen)}")