#!/usr/bin/env python3
"""Extract page text + captions around the 12 rookery image IDs from the source capture."""
import re, html

h = open('captures/discovery/rookery-private-events.html', encoding='utf-8', errors='replace').read()
print('page bytes:', len(h))

# 1) headings and space names
print('\n=== HEADINGS ===')
for m in re.finditer(r'<(h[1-4])[^>]*>(.*?)</\1>', h, re.S | re.I):
    t = html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
    if t:
        print(f'[{m.group(1)}]', t[:120])

# 2) image ids in page + nearby caption text
ids = ['1539122759578','1539123093449','1539123096249','1539123096719','1539123100102',
       '1544028903123','1544028903818','1544028883169','1546468524562',
       '1559228947080','1559228953542','1559228960191']
print('\n=== IMAGE ID CONTEXT ===')
for i in ids:
    j = h.find(i)
    if j < 0:
        print(i, ': NOT FOUND')
        continue
    seg = h[max(0, j-800):j+1200]
    txt = html.unescape(re.sub(r'<[^>]+>', ' ', seg))
    txt = re.sub(r'\s+', ' ', txt).strip()
    print('---', i, ':', txt[:300])

# 3) any alt attributes
print('\n=== ALT TEXTS ===')
for m in re.finditer(r'<img[^>]*alt="([^"]*)"[^>]*>', h, re.I):
    a = html.unescape(m.group(1)).strip()
    if a:
        print(' -', a[:140])
