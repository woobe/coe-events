#!/usr/bin/env python3
"""Inspect: full manifest record keys, part1 excluded schema + view kinds, munich meta."""
import json, os

base = os.path.dirname(os.path.abspath(__file__))

man = json.load(open(os.path.join(base, 'captures', 'photos', 'liveness-manifest.json')))
recs = man['records']
print('=== MANIFEST meta ===')
print({k: man[k] for k in ('checked_on', 'timeout_s', 'max_retries', 'run') if k in man})
print('=== FULL first rookery record (all keys) ===')
r = [x for x in recs if x['venue_slug'] == 'the-rookery'][0]
print(json.dumps(r, indent=1))

p1 = json.load(open(os.path.join(base, 'photo-verdicts.part1.json')))
print('\n=== PART1 view kinds per venue ===')
for vk, v in p1.items():
    kinds = sorted({a.get('view_kind') for a in v['allowed']})
    print(vk, '->', kinds, '| allowed:', v['allowed_count'], 'excluded:', v['excluded_count'])
    if v['excluded']:
        print('   EXCLUDED SAMPLE:', json.dumps(v['excluded'][0], indent=1)[:700])

mun = json.load(open(os.path.join(base, '..', '..', 'munich', '2027', 'photo-verdicts.json')))
print('\n=== MUNICH meta ===')
print(json.dumps(mun.get('meta', {}), indent=1)[:1200])
# one allowed + one withheld sample for field alignment
al = mun['allowlist']
wl = mun['withheld']
print('\n=== MUNICH allowlist item sample ===')
print(json.dumps(al[0] if isinstance(al, list) else list(al.items())[0], indent=1)[:900])
print('\n=== MUNICH withheld item sample ===')
print(json.dumps(wl[0] if isinstance(wl, list) else list(wl.items())[0], indent=1)[:900])
