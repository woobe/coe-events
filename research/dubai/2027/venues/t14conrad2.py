#!/usr/bin/env python3
"""T14: Conrad Cvent — exact table header order + all room rows."""
import re, os, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
data = open(os.path.join(ROOT, 'captures/venues/conrad-dubai/cvent-venue.html'),
             encoding='utf-8', errors='replace').read()

# header cells of the meeting-space table
i = data.find('carina-tan-table')
seg = data[max(0, i-3000):i+200]
txt = html.unescape(re.sub(r'<[^>]+>', ' | ', seg))
txt = ' '.join(txt.split())
print("HEADER SEGMENT:", txt[-1200:])

# all room names + their row numbers
plain = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', data)).split())
rooms = ['Grand Ballroom', 'Pre Fucntion Area', 'Pre Function Area', 'Baynunah', 'Khasifa', 'The World',
         'Dalma', 'Sir Bu Naeir', 'The Ballroom', 'Yas', 'Avery', 'Wafi', 'Millennium']
for r in set(rooms):
    for m in re.finditer(re.escape(r) + r'\s', plain):
        frag = plain[m.start():m.start()+240]
        if 'sq. ft' in frag or 'sq ft' in frag:
            print(f"\n== {r}: {frag[:230]}")
            break