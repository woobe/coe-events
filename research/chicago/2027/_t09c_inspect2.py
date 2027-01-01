#!/usr/bin/env python3
"""Full schema of one allowed record from part1 + Munich view-kind vocabulary + batch records from manifest."""
import json, os

base = os.path.dirname(os.path.abspath(__file__))

# 1) full schema of first allowed record in part1
p1 = json.load(open(os.path.join(base, 'photo-verdicts.part1.json')))
venue0 = list(p1.keys())[0]
rec = p1[venue0]['allowed'][0]
print('=== PART1 ALLOWED RECORD FULL SCHEMA (venue %s) ===' % venue0)
print(json.dumps(rec, indent=1))

# 2) Munich verdict structure — top-level shape + view kinds used
mun = json.load(open(os.path.join(base, '..', '..', 'munich', '2027', 'photo-verdicts.json')))
print('\n=== MUNICH TOP KEYS ===')
print(list(mun.keys())[:15])
vk = set()
def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('view_kind', 'viewKind', 'view_type', 'viewType') and isinstance(v, str):
                vk.add(v)
            walk(v)
    elif isinstance(o, list):
        for it in o:
            walk(it)
walk(mun)
print('\n=== MUNICH VIEW KINDS ===')
for v in sorted(vk):
    print(' -', v)

# 3) my batch records from liveness manifest
man = json.load(open(os.path.join(base, 'captures', 'photos', 'liveness-manifest.json')))
print('\n=== MANIFEST TYPE ===', type(man).__name__)
if isinstance(man, dict):
    print('manifest keys:', list(man.keys())[:10])
    recs = man.get('records') or man.get('photos') or []
else:
    recs = man
mine = [r for r in recs if r.get('venue_slug') in
        ('the-rookery', 'uic-meetings-and-conferences', 'aloft-chicago-downtown-river-north')]
print('\n=== BATCH RECORD COUNT:', len(mine), '===')
for r in mine:
    print(json.dumps({k: r.get(k) for k in ('idx','venue_slug','file','status','content_type','bytes','url','local_path','sha256')}, ensure_ascii=False))
