#!/usr/bin/env python3
"""T14: Conrad Cvent capture — room capacity chart + space description + photos."""
import re, os, html, json

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
data = open(os.path.join(ROOT, 'captures/venues/conrad-dubai/cvent-venue.html'),
             encoding='utf-8', errors='replace').read()

# find the room-table region
i = data.find('Grand Ballroom')
while i != -1:
    frag = data[i:i+400]
    if 'sq. ft' in frag or 'sq ft' in frag:
        break
    i = data.find('Grand Ballroom', i+1)
if i != -1:
    txt = html.unescape(re.sub(r'<[^>]+>', ' | ', data[i-2000:i+6000]))
    txt = ' '.join(txt.split())
    print("TABLE REGION:", txt[:3500])

print("\n\nSPACE DESCRIPTION:")
for m in re.finditer(r'[^.]*(?:5,440|47,544|multi-function meeting rooms|urban oasis)[^.]*\.', html.unescape(re.sub(r'<[^>]+>', ' ', data))):
    print("   *", ' '.join(m.group(0).split())[:300])

print("\nPHOTOS (cvent reposite):")
urls = sorted(set(re.findall(r'https://images\.cvent\.com/reposite/[^"\\\s]+', data)))
for u in urls[:12]:
    print("   ", u[:130])