#!/usr/bin/env python3
"""T09 step 9: pixel-diff idx 59 vs 60 + systematic perceptual-hash (aHash)
duplicate sweep across all 156 downloaded images (catches cross-venue stock
duplication that different URL hosts hide)."""
import json, os, itertools
from PIL import Image

R = '/home/joe/repo_dev/coe-events/research/chicago/2027'
dec = json.load(open(f'{R}/_t09_decode.json'))
cands = {c['idx']: c for c in json.load(open(f'{R}/_t09_candidates.json'))}

def path_of(idx):
    lp = dec[idx].get('local_path')
    return os.path.join(R, lp) if lp else None

# --- 1. direct pixel diff 59 vs 60 ---
try:
    a = Image.open(path_of(59)).convert('RGB')
    b = Image.open(path_of(60)).convert('RGB')
    print(f'59 size={a.size} 60 size={b.size}')
    if a.size == b.size:
        from PIL import ImageChops
        diff = ImageChops.difference(a, b)
        bbox = diff.getbbox()
        import numpy as np
        arr = np.asarray(diff, dtype=np.int32)
        print(f'59 vs 60: diff bbox={bbox} max={arr.max()} mean={arr.mean():.4f}')
        if bbox is None:
            print('=> PIXEL-IDENTICAL images')
        elif arr.mean() < 1.0:
            print('=> near-identical (mean diff < 1/255)')
        else:
            print('=> different images')
    else:
        print('=> different sizes, different images')
except Exception as e:
    print('diff failed:', e)

# --- 2. aHash sweep ---
def ahash(p, size=16):
    im = Image.open(p).convert('L')
    resample = getattr(getattr(Image, 'Resampling', Image), 'LANCZOS')
    im = im.resize((size, size), resample)
    px = list(im.getdata())
    avg = sum(px) / len(px)
    return ''.join('1' if v > avg else '0' for v in px)

def ham(x, y):
    return sum(a != b for a, b in zip(x, y))

hashes = {}
for idx in sorted(cands):
    p = path_of(idx)
    if p and os.path.exists(p):
        try:
            hashes[idx] = ahash(p)
        except Exception as e:
            print(f'hash fail {idx}: {e}')

print(f'\nhashed: {len(hashes)} images')
near = []
for i, j in itertools.combinations(sorted(hashes), 2):
    d = ham(hashes[i], hashes[j])
    if d <= 10:  # out of 256 bits — near-duplicate threshold
        ci, cj = cands[i], cands[j]
        same_venue = ci['venue_slug'] == cj['venue_slug']
        near.append((d, i, j, ci['venue_slug'], cj['venue_slug'], ci['url'][:60], cj['url'][:60], same_venue))
near.sort()
print(f'near-duplicate pairs (hamming<=10): {len(near)}')
for d, i, j, vi, vj, ui, uj, sv in near:
    tag = 'SAME-VENUE' if sv else '*** CROSS-VENUE ***'
    print(f'  d={d:2d} idx{i:3d}({vi[:30]}) <-> idx{j:3d}({vj[:30]}) {tag}')
    print(f'       {ui}')
    print(f'       {uj}')

# exact hash collisions regardless of venue
exact = {}
for idx, h in hashes.items():
    exact.setdefault(h, []).append(idx)
multi = {h: v for h, v in exact.items() if len(v) > 1}
print(f'\nexact-hash groups with >1 image: {len(multi)}')
for h, v in multi.items():
    print('  ', [(i, cands[i]['venue_slug']) for i in v])
