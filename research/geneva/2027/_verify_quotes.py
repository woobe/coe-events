#!/usr/bin/env python3
"""Verify every quoted_span in events.json appears verbatim (whitespace-normalised)
in its cited capture .txt derivative. Run from research/geneva/2027/."""
import json, re, sys, os

def norm(s):
    s = s.replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2060', '').replace('\u2061', '')
    return re.sub(r'\s+', ' ', s).strip()

ev = json.load(open('events.json'))
fails = []
checked = 0
for e in ev['events']:
    for q in e.get('quoted_spans', []):
        cap = q.get('capture', '')
        txt_path = re.sub(r'\.html$', '.txt', cap)
        if not os.path.exists(txt_path):
            fails.append(f"{e['event_id']}: capture txt missing for {cap}")
            continue
        text = norm(open(txt_path, encoding='utf-8').read())
        quote = norm(q.get('quote', ''))
        checked += 1
        if quote not in text:
            fails.append(f"{e['event_id']}: quote NOT FOUND in {cap}: {quote[:90]!r}")

print(f'QUOTE CHECK: {checked} spans checked, {len(fails)} failures')
for f in fails:
    print('  -', f)
sys.exit(1 if fails else 0)
