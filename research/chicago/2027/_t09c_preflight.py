#!/usr/bin/env python3
"""Preflight: sha256 + strict decode for the 30 batch captures; show candidates item structure."""
import json, os, hashlib

base = os.path.dirname(os.path.abspath(__file__))
MY = ('the-rookery', 'uic-meetings-and-conferences', 'aloft-chicago-downtown-river-north')

# candidates file structure
cand = json.load(open(os.path.join(base, '_t09_candidates.json')))
print('candidates list len:', len(cand))
if cand and isinstance(cand[0], dict):
    print('item0 keys:', list(cand[0].keys()))
    mine = [c for c in cand if c.get('venue_slug') in MY]
    print('my items:', len(mine))
    if mine:
        print('sample item:', json.dumps(mine[0], ensure_ascii=False)[:600])

# preflight
from PIL import Image
man = json.load(open(os.path.join(base, 'captures', 'photos', 'liveness-manifest.json')))
recs = [r for r in man['records'] if r['venue_slug'] in MY]
print('\nbatch records:', len(recs))
ok = 0
results = []
for r in recs:
    lp = os.path.join(base, r['local_path'])
    row = {'idx': r['idx'], 'venue': r['venue_slug'], 'file': r['file'], 'status': r['status']}
    try:
        data = open(lp, 'rb').read()
        h = hashlib.sha256(data).hexdigest()
        row['sha_ok'] = (h == r['sha256'])
        im = Image.open(lp)
        im.load()
        row['decode_ok'] = True
        row['fmt'] = im.format
        row['size'] = im.size
        row['mode'] = im.mode
        ok += 1
    except Exception as e:
        row['decode_ok'] = False
        row['error'] = f'{type(e).__name__}: {e}'
    results.append(row)
    print(json.dumps(row))
print('\nALL OK:', ok == len(recs), f'({ok}/{len(recs)})')
