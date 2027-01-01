#!/usr/bin/env python3
"""Find the missing candidate slug."""
import json, glob, os
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027')
c = json.load(open('candidates.json'))
items = c if isinstance(c, list) else c.get('candidates', c.get('leads', []))
slugs = []
for it in items:
    if isinstance(it, dict):
        s = it.get('slug') or it.get('id') or it.get('name', '?')
        slugs.append(str(s))
    else:
        slugs.append(str(it))
print('CANDIDATES:', len(slugs))
have = {os.path.basename(p)[:-5] for p in glob.glob('venues/*.json')}
for s in slugs:
    mark = 'OK     ' if s in have else 'MISSING'
    print(f'  {mark} {s}')
print('EXTRA RECORDS (not candidates):', sorted(have - set(slugs)))