#!/usr/bin/env python3
"""T09 step 4: cross-check candidate extraction vs crashed-run manifest (consistency only),
verify zero-candidate venues have no missed photo entries."""
import json, glob, os
from collections import Counter

R = '/home/joe/repo_dev/coe-events/research/chicago/2027'
cands = json.load(open(f'{R}/_t09_candidates.json'))
lm = json.load(open(f'{R}/captures/photos/liveness-manifest.json'))
recs = lm['records']

print('manifest records:', len(recs), '| my candidates:', len(cands))

# 1:1 on (idx, venue_slug, url)
mine = {(c['idx'], c['venue_slug'], c['url']) for c in cands}
theirs = {(r['idx'], r['venue_slug'], r['url']) for r in recs}
print('(idx,venue,url) identical:', mine == theirs)
if mine != theirs:
    print('  mine-not-theirs:', sorted(mine - theirs)[:10])
    print('  theirs-not-mine:', sorted(theirs - mine)[:10])

# url set identical regardless of idx
mu = Counter(c['url'] for c in cands)
tu = Counter(r['url'] for r in recs)
print('url multiset identical:', mu == tu)
if mu != tu:
    for u in set(mu) | set(tu):
        if mu.get(u, 0) != tu.get(u, 0):
            print(f'  diff {u[-60:]}: mine={mu.get(u,0)} theirs={tu.get(u,0)}')

# statuses recorded by crashed run (context only — I re-check fresh)
print('\ncrashed-run statuses:', dict(Counter(r['status'] for r in recs)))
print('non-200 records:')
for r in recs:
    if not (isinstance(r['status'], int) and 200 <= r['status'] < 300):
        print(f"  idx={r['idx']} {r['venue_slug']} status={r['status']} {r['url'][:90]}")

# zero-candidate venues: confirm photos subtree truly has no files
print('\n=== zero-candidate venues check ===')
have = {c['venue_slug'] for c in cands}
for f in sorted(glob.glob(f'{R}/venues/*.json')):
    v = json.load(open(f))
    slug = v.get('slug')
    if slug in have:
        continue
    photos = v.get('photos') or {}
    print(f'--- {slug} ({v.get("name")}) ---')
    for k, val in photos.items():
        s = json.dumps(val, ensure_ascii=False)
        print(f'  {k}: {s[:260]}')
    # any stray photo-ish fields elsewhere?
    for k in ('photo', 'images', 'gallery'):
        if k in v:
            print(f'  stray {k}:', json.dumps(v[k], ensure_ascii=False)[:200])

# also: venues WITH candidates — any other photos subkeys besides operator_gallery/wikimedia/withheld?
print('\n=== photos subkeys across all 26 records ===')
subkeys = Counter()
for f in sorted(glob.glob(f'{R}/venues/*.json')):
    v = json.load(open(f))
    for k in (v.get('photos') or {}):
        subkeys[k] += 1
print(dict(subkeys))

# source_url per venue (for rights text step)
print('\n=== venue source_url + gallery source (for rights step) ===')
for f in sorted(glob.glob(f'{R}/venues/*.json')):
    v = json.load(open(f))
    slug = v.get('slug')
    if slug not in have:
        continue
    gal = (v.get('photos') or {}).get('operator_gallery') or {}
    src = gal.get('source', '') if isinstance(gal, dict) else ''
    print(f"  {slug}: source_url={v.get('source_url','')[:80]} | gallery_source={src[:110]}")
