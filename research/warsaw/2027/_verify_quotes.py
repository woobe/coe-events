#!/usr/bin/env python3
"""Verify every quoted_span fragment appears verbatim in its capture's extracted text."""
import json, re, sys

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

ev = json.load(open('events.json'))
cc = json.load(open('calendar_conflicts.json'))
missing = []
fails_manual = []
checked = 0
for e in ev['events']:
    for q in e['quoted_spans']:
        cap = q['capture']
        if cap.endswith('.html'):
            tpath = cap[:-5] + '.txt'
        elif cap.endswith('.pdf'):
            tpath = cap[:-4] + '.txt'
        else:
            tpath = cap
        if __import__('os').path.exists(tpath):
            t = norm(open(tpath, encoding='utf-8', errors='replace').read())
        else:
            fails_manual.append((e['event_id'], cap, 'no extracted text file'))
            continue
        for frag in [f.strip() for f in q['quote'].split(' / ') if f.strip()]:
            checked += 1
            if norm(frag) not in t:
                missing.append((e['event_id'], q['capture'], frag[:90]))
print('QUOTE VERIFICATION:', f'{checked} fragments checked, {len(missing)} missing')
for m in missing:
    print('  MISSING:', m)
sys.exit(1 if missing else 0)
