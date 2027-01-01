#!/usr/bin/env python3
"""T09 step 6: rights-text evidence base.
Dump gallery-level source/rights/note for the 23 candidate venues + scan the
capture files referenced by photo entries for copyright/terms/credit snippets."""
import json, glob, os, re

R = '/home/joe/repo_dev/coe-events/research/chicago/2027'
cands = json.load(open(f'{R}/_t09_candidates.json'))
venues = sorted({c['venue_slug'] for c in cands})

KW = re.compile(r'(©|\(c\)|copyright|all rights|licence|license|photo credit|photos? (by|provided|courtesy)|impressum|terms of (use|service)|creative commons|CC[- ]BY|public domain|courtesy of)', re.I)

for slug in venues:
    v = json.load(open(f'{R}/venues/{slug}.json'))
    gal = (v.get('photos') or {}).get('operator_gallery') or {}
    print(f'\n===== {slug} =====')
    print(f'  gallery.source: {gal.get("source", "")}')
    if gal.get('rights'):
        print(f'  gallery.rights: {json.dumps(gal["rights"], ensure_ascii=False)[:400]}')
    if gal.get('note'):
        print(f'  gallery.note: {json.dumps(gal["note"], ensure_ascii=False)[:400]}')
    if gal.get('captures'):
        print(f'  gallery.captures: {json.dumps(gal["captures"], ensure_ascii=False)[:300]}')
    # entry-level notes mentioning rights/credits
    for e in gal.get('files', []):
        if isinstance(e, dict):
            note = e.get('note') or ''
            if note and KW.search(note):
                print(f'  entry-note({e.get("file","")[:40]}): {note[:220]}')

# scan referenced capture files for rights snippets
print('\n\n===== CAPTURE SCAN =====')
capture_paths = set()
for c in cands:
    if c['record_capture']:
        capture_paths.add(c['record_capture'])
for slug in venues:
    v = json.load(open(f'{R}/venues/{slug}.json'))
    gal = (v.get('photos') or {}).get('operator_gallery') or {}
    for cp in gal.get('captures') or []:
        capture_paths.add(cp)
    for e in gal.get('files', []):
        if isinstance(e, dict) and e.get('capture'):
            capture_paths.add(e['capture'])

found = 0
for cp in sorted(capture_paths):
    p = os.path.join(R, cp) if not cp.startswith('/') else cp
    if not os.path.exists(p):
        print(f'  MISSING: {cp}')
        continue
    try:
        txt = open(p, encoding='utf-8', errors='replace').read()
    except Exception as e:
        print(f'  UNREADABLE {cp}: {e}')
        continue
    hits = []
    for mm in KW.finditer(txt):
        s = max(0, mm.start() - 90)
        frag = ' '.join(txt[s:mm.end() + 130].split())
        if frag not in hits:
            hits.append(frag)
        if len(hits) >= 3:
            break
    if hits:
        found += 1
        print(f'\n--- {cp} ({len(hits)} snippet group(s)) ---')
        for h in hits:
            print(f'   ...{h[:240]}...')
print(f'\ncapture files referenced: {len(capture_paths)} | with rights-ish snippets: {found}')
