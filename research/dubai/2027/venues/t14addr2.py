#!/usr/bin/env python3
"""T14: Address trio — full EventVenue list + event kinds (escaped-quote tolerant)."""
import re, os, json, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
for rel in ['address-downtown/events.html', 'address-sky-view/events.html', 'palace-downtown/events.html']:
    data = open(os.path.join(ROOT, 'captures/venues', rel), encoding='utf-8', errors='replace').read()
    print(f"\n########## {rel} ##########")
    for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', data, re.S | re.I):
        try:
            obj = json.loads(m.group(1))
        except Exception:
            continue
        if isinstance(obj, dict) and obj.get('@type') == 'Hotel':
            for pv in obj.get('containsPlace', []):
                print(f"VENUE: {pv.get('name')} :: {pv.get('description','')[:400]}")
    # kinds — tolerant of escaped quotes
    kinds = re.findall(r'\\?"key\\?":\\?"([a-z0-9-]+)\\?",\\?"label\\?":\\?"([^"\\]+)\\?",\\?"line\\?":\\?"([^"\\]{0,200})', data)
    seen = set()
    for k, lab, line in kinds:
        if k in seen:
            continue
        seen.add(k)
        print(f"KIND {k} | {html.unescape(lab)} | {html.unescape(line)[:180]}")