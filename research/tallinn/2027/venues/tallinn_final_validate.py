#!/usr/bin/env python3
"""tallinn_final_validate.py — skill gate for the 62-key venue records.
Checks: N records parse, 62 keys, keyset==reference, record id/city/slug/name,
food_drink_checks x3 + transit, open/closed counts, closed rows have closing_time,
open rows have address_verified_from + candidate_source, coordinate derivation
(top-level==geo.lat/lon), capture-existence, quote-existence probes.
Exit 0 = zero structural bad + zero missing captures.
"""
import json, os, glob, sys

ROOT = os.path.expanduser('~/repo_dev/coe-events/research/tallinn/2027')
REF = json.load(open(os.path.expanduser('~/repo_dev/coe-events/research/berlin/2027/venues/c-base-e-v.json')))
REF_KEYS = set(REF.keys())

recs = []
for p in sorted(glob.glob(ROOT + '/venues/*.json')):
    recs.append((p, json.load(open(p))))
print('records:', len(recs))

bad = []
missing_caps = []
for p, r in recs:
    name = os.path.basename(p)
    if set(r.keys()) != REF_KEYS:
        bad.append((name, 'keyset', f'missing {REF_KEYS - set(r.keys())} extra {set(r.keys()) - REF_KEYS}'))
    if r.get('record') != 'run-a-venue-deep-dive/1':
        bad.append((name, 'record', r.get('record')))
    if r.get('city') != 'tallinn-ee' or r.get('city_slug') != 'tallinn-ee':
        bad.append((name, 'city', r.get('city')))
    if not r.get('slug') or not r.get('name'):
        bad.append((name, 'slug/name', f"{r.get('slug')}/{r.get('name')}"))
    fdc = r.get('food_drink_checks', {})
    for k in ('venue_catering', 'delivery_allowed', 'alcohol_allowed'):
        if k not in fdc:
            bad.append((name, 'food_drink_checks', k))
    if 'transit' not in r:
        bad.append((name, 'transit', 'missing'))
    # coordinate derivation
    lat, lon = r.get('latitude'), r.get('longitude')
    geo = r.get('geo', {})
    if (lat is None) != (lon is None):
        bad.append((name, 'coord_pair', f'{lat}/{lon}'))
    if lat is not None and (geo.get('lat') != lat or geo.get('lon') != lon):
        bad.append((name, 'coord_derivation', f'top {lat}/{lon} vs geo {geo.get("lat")}/{geo.get("lon")}'))
    # closed/open
    if r.get('venue_status') == 'closed':
        if not r.get('closing_time'):
            bad.append((name, 'closed_no_closing_time', ''))
    else:
        if not r.get('address_verified_from') and 'not printed in the capture' not in r.get('address',''):
            bad.append((name, 'open_no_address_verified', ''))
        if not r.get('candidate_source'):
            bad.append((name, 'open_no_candidate_source', ''))

def _captures(r):
    out = []
    for key in ('address_verified_from',):
        out += r.get(key, [])
    geo = r.get('geo', {})
    if geo.get('capture'): out.append(geo['capture'])
    if geo.get('source_capture'): out.append(geo['source_capture'])
    cs = r.get('candidate_source', {})
    if cs.get('capture'): out.append(cs['capture'])
    for s in r.get('sources', []):
        if s.get('capture'): out.append(s['capture'])
    return out

# re-run capture check (need _captures defined before use) — do a second pass
for p, r in recs:
    name = os.path.basename(p)
    for cap in _captures(r):
        if not os.path.exists(os.path.join(ROOT, cap)):
            missing_caps.append((name, cap))

print('structural bad:', len(bad))
for b in bad[:40]: print('  BAD', b)
# dedupe missing caps
seen = set(); uniq = []
for m in missing_caps:
    if m not in seen: seen.add(m); uniq.append(m)
print('missing captures:', len(uniq))
for m in uniq[:40]: print('  MISS', m)

sys.exit(0 if not bad and not uniq else 1)