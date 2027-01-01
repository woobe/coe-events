#!/usr/bin/env python3
"""T09 helper: inspect Munich verdict schema + Chicago venue photo-candidate shape."""
import json, sys

R = 'research/chicago/2027'

# 1. Munich schema precedent
m = json.load(open('research/munich/2027/photo-verdicts.json'))
print('=== MUNICH photo-verdicts.json ===')
if isinstance(m, dict):
    print('top keys:', list(m.keys()))
    for k, v in m.items():
        if isinstance(v, list):
            print(f'{k}: list[{len(v)}]')
            if v:
                print('  sample item keys:', list(v[0].keys()) if isinstance(v[0], dict) else v[0])
                print('  sample item:', json.dumps(v[0])[:900])
        elif isinstance(v, dict):
            print(f'{k}: dict keys={list(v.keys())[:12]}')
        else:
            print(f'{k}: {v!r}'[:200])
elif isinstance(m, list):
    print('list of', len(m))
    if m:
        print('sample keys:', list(m[0].keys()) if isinstance(m[0], dict) else m[0])
        print(json.dumps(m[0])[:900])

# 2. Chicago venue file shape — pick first two venue files
import glob, os
files = sorted(glob.glob(f'{R}/venues/*.json'))
print(f'\n=== CHICAGO: {len(files)} venue files ===')
for f in files[:2]:
    v = json.load(open(f))
    print(f'\n--- {os.path.basename(f)} ---')
    if isinstance(v, dict):
        for k, val in v.items():
            s = json.dumps(val) if not isinstance(val, str) else val
            print(f'  {k}: {s[:220]}')