#!/usr/bin/env python3
"""T14: extract event kinds, request hrefs, EventVenue JSON-LD names/descriptions from Address hotel event captures."""
import re, sys, os, json, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
for rel in ['venues/address-downtown/events.html', 'venues/address-sky-view/events.html', 'venues/palace-downtown/events.html']:
    area, _, rel2 = rel.partition('/')
    data = open(os.path.join(ROOT, 'captures/venues', rel2), encoding='utf-8', errors='replace').read()
    print(f"\n########## {rel2} ##########")
    # JSON-LD blocks
    for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', data, re.S | re.I):
        try:
            obj = json.loads(m.group(1))
        except Exception:
            continue
        s = json.dumps(obj, ensure_ascii=False)
        if 'EventVenue' in s or 'Hotel' in s:
            print("LD-JSON:", s[:900])
    # event kinds
    kinds = re.findall(r'\{"key":"([a-z0-9-]+)","label":"([^"]+)","line":"([^"]{0,160})', data)
    seen = set()
    for k, lab, line in kinds:
        if k in seen:
            continue
        seen.add(k)
        print(f"KIND {k} | {lab} | {html.unescape(line)[:150]}")
    # events-request hrefs
    hrefs = sorted(set(re.findall(r'/events/events-request\?[^"\\&]+(?:&[^"\\]+)*', data)))
    for h in hrefs[:12]:
        print("HREF:", html.unescape(h)[:120])