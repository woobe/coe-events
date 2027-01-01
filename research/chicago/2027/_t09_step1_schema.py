#!/usr/bin/env python3
"""T09 clean-rebuild step 1: compact schema extraction.
(a) Munich photo-verdicts.json schema — keys + one allow + one withheld entry.
(b) Chicago venues/*.json structure — count + one venue's photos subtree keys.
No large files into context; print compact summaries only.
"""
import json, glob, os

print('=== (a) MUNICH photo-verdicts.json schema ===')
m = json.load(open('/home/joe/repo_dev/coe-events/research/munich/2027/photo-verdicts.json'))
print('top keys:', list(m.keys()))
for k, v in m.items():
    if isinstance(v, list):
        print(f'{k}: list[{len(v)}]')
        if v and isinstance(v[0], dict):
            print(f'  item keys: {list(v[0].keys())}')
    elif isinstance(v, dict):
        print(f'{k}: dict keys={list(v.keys())}')
    else:
        print(f'{k}: {repr(v)[:120]}')

# one full allow entry + one full withheld entry (truncated strings)
def trunc(o, n=300):
    s = json.dumps(o, ensure_ascii=False)
    return s[:n] + ('...' if len(s) > n else '')

for arr_name in ('allowlist', 'allowed', 'withheld', 'excluded'):
    if arr_name in m and isinstance(m[arr_name], list) and m[arr_name]:
        print(f'\n--- {arr_name}[0] full ---')
        print(trunc(m[arr_name][0], 1200))
        break
for arr_name in ('withheld', 'excluded'):
    if arr_name in m and isinstance(m[arr_name], list) and m[arr_name]:
        print(f'\n--- {arr_name}[0] full ---')
        print(trunc(m[arr_name][0], 600))
        break
if 'meta' in m:
    print('\n--- meta ---')
    print(trunc(m['meta'], 1500))

print('\n=== (b) CHICAGO venues/ structure ===')
files = sorted(glob.glob('/home/joe/repo_dev/coe-events/research/chicago/2027/venues/*.json'))
print('venue files:', len(files))
print('names:', [os.path.basename(f) for f in files])
# first venue: top-level keys + photos subtree shape
v = json.load(open(files[0]))
print(f'\n--- {os.path.basename(files[0])} top keys ---')
print(list(v.keys()) if isinstance(v, dict) else type(v))
photos = None
for key in ('photos', 'photo_candidates', 'images'):
    if isinstance(v, dict) and key in v:
        photos = v[key]
        print(f'\nphotos subtree key={key}: {type(photos).__name__}')
        break
if photos is None and isinstance(v, dict):
    # search one level deep
    for key, val in v.items():
        if isinstance(val, dict) and ('photos' in val or 'photo_candidates' in val):
            print(f'found under {key}:', list(val.keys()))
if isinstance(photos, list) and photos:
    print('photo item keys:', list(photos[0].keys()) if isinstance(photos[0], dict) else photos[0])
    print('photo[0]:', trunc(photos[0], 700))
elif isinstance(photos, dict):
    print('photos dict keys:', list(photos.keys()))
    print(trunc(photos, 700))
