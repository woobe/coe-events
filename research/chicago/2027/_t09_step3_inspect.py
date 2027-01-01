#!/usr/bin/env python3
"""T09 step 3: inspect wikimedia subtree notes, tagvenue duplicate spread,
crashed-run manifest structure, and Munich licence-string pattern."""
import json, glob, os
from collections import Counter

R = '/home/joe/repo_dev/coe-events/research/chicago/2027'

print('=== wikimedia subtree strings (first 6 venues) ===')
for f in sorted(glob.glob(f'{R}/venues/*.json'))[:6]:
    v = json.load(open(f))
    wm = (v.get('photos') or {}).get('wikimedia')
    print(f"  {v.get('slug')}: {json.dumps(wm, ensure_ascii=False)[:200]}")

print('\n=== tagvenue duplicate URLs: which venues ===')
cands = json.load(open(f'{R}/_t09_candidates.json'))
by_url = {}
for c in cands:
    by_url.setdefault(c['url'], []).append(c)
for u, cs in by_url.items():
    if 'tagvenue' in u:
        print(f'  {len(cs)}x {u[-70:]}')
        for c in cs:
            print(f"      idx={c['idx']} {c['venue_slug']} file={c['file']!r} alt={(c['extra_keys'])}")
# full alt for the duplicated ones
print('\n  alt text of duplicated-URL entries:')
for u, cs in by_url.items():
    if 'tagvenue' in u:
        for c in cs:
            v = json.load(open(f"{R}/venues/{c['venue_slug']}.json"))
            for e in ((v.get('photos') or {}).get('operator_gallery') or {}).get('files', []):
                if e.get('url') == u:
                    print(f"      idx={c['idx']} {c['venue_slug']}: alt={e.get('alt')!r} note={e.get('note')!r}")

print('\n=== crashed-run liveness manifest structure ===')
lm = json.load(open(f'{R}/captures/photos/liveness-manifest.json'))
print('keys:', list(lm.keys()), '| checked_on:', lm.get('checked_on'), '| timeout_s:', lm.get('timeout_s'))
recs = lm.get('records')
print('records type:', type(recs).__name__, 'len:', len(recs) if hasattr(recs, '__len__') else '?')
if isinstance(recs, list) and recs:
    print('record[0] keys:', list(recs[0].keys()) if isinstance(recs[0], dict) else recs[0])
    print('record[0]:', json.dumps(recs[0], ensure_ascii=False)[:300])
elif isinstance(recs, dict):
    k0 = next(iter(recs))
    print('records dict, first key:', k0, '->', json.dumps(recs[k0], ensure_ascii=False)[:300])

print('\n=== Munich licence pattern ===')
m = json.load(open('/home/joe/repo_dev/coe-events/research/munich/2027/photo-verdicts.json'))
al = m['allowlist']
lic = Counter(a.get('licence', '')[:60] for a in al)
print(f'distinct licence prefixes across {len(al)} allow entries: {len(lic)}')
for p, n in lic.most_common(12):
    print(f'  {n}x {p!r}')
rb = Counter(a.get('rights_basis', '')[:70] for a in al)
print(f'distinct rights_basis prefixes: {len(rb)}')
for p, n in rb.most_common(8):
    print(f'  {n}x {p!r}')
print('\nfull Munich note:')
print(m['meta']['note'])
