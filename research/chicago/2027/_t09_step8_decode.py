#!/usr/bin/env python3
"""T09 step 8: strict decode check on all fresh downloads (Munich precedent:
'strict PIL decode' + dated liveness re-check). Prints per-idx local paths so
vision calls can use them, and a decode summary."""
import json, os, sys, importlib.util

R = '/home/joe/repo_dev/coe-events/research/chicago/2027'
man = json.load(open(f'{R}/captures/photos/liveness-manifest.json'))
recs = man['records']

have_pil = importlib.util.find_spec('PIL') is not None
print('PIL available:', have_pil)
if not have_pil:
    print('NO PIL — structural checks only')

def structural(path):
    """Fallback structure check without PIL."""
    b = open(path, 'rb').read()
    if b[:2] == b'\xff\xd8':
        return ('JPEG', b'\xff\xd9' in b[-64:], len(b))
    if b[:8] == b'\x89PNG\r\n\x1a\n':
        return ('PNG', b'IEND' in b[-32:], len(b))
    if b[:4] == b'RIFF' and b[8:12] == b'WEBP':
        return ('WEBP', True, len(b))
    if b[4:8] == b'ftyp':
        return ('ISO-BMFF(avif/heif?)', b'ftyp' in b[:16], len(b))
    return ('UNKNOWN', False, len(b))

results = []
for r in recs:
    lp = r.get('local_path')
    if not lp:
        results.append({**{k: r[k] for k in ('idx', 'venue_slug', 'status', 'content_type')}, 'decode': 'NO-FILE (404)'})
        continue
    p = os.path.join(R, lp)
    if not os.path.exists(p):
        results.append({'idx': r['idx'], 'decode': 'MISSING'})
        continue
    if have_pil:
        from PIL import Image
        try:
            im = Image.open(p)
            fmt, size = im.format, im.size
            im.verify()
            im2 = Image.open(p)
            im2.load()  # full pixel decode
            results.append({'idx': r['idx'], 'decode': 'OK', 'format': fmt,
                            'size': f'{size[0]}x{size[1]}', 'bytes': r['bytes'],
                            'local_path': lp, 'venue_slug': r['venue_slug'],
                            'content_type': r['content_type']})
        except Exception as e:
            results.append({'idx': r['idx'], 'decode': f'FAIL: {type(e).__name__}: {e}',
                            'bytes': r['bytes'], 'local_path': lp,
                            'venue_slug': r['venue_slug'], 'content_type': r['content_type']})
    else:
        fmt, ok, n = structural(p)
        results.append({'idx': r['idx'], 'decode': 'STRUCT-OK' if ok else 'STRUCT-SUSPECT',
                        'format': fmt, 'bytes': n, 'local_path': lp,
                        'venue_slug': r['venue_slug'], 'content_type': r['content_type']})

with open(f'{R}/_t09_decode.json', 'w') as fh:
    json.dump(results, fh, indent=1)

from collections import Counter
print('decode summary:', dict(Counter(x['decode'].split(':')[0] for x in results)))
bad = [x for x in results if not (x['decode'] == 'OK' or x['decode'] == 'STRUCT-OK' or x['decode'].startswith('STRUCT'))]
for x in bad:
    print('  PROBLEM:', x)
fails = [x for x in results if x['decode'].startswith('FAIL') or x['decode'] == 'NO-FILE (404)' or x['decode'] == 'MISSING' or x['decode'] == 'STRUCT-SUSPECT']
print('non-OK count:', len(fails))
for x in fails:
    print('  ', x)

print('\n=== local paths for vision (idx: path, venue, format, size) ===')
for x in results:
    print(f"  {x['idx']:3d} {x.get('local_path','—'):28s} {x['venue_slug'][:34]:34s} {x.get('format','?'):6s} {x.get('size','?')}")
