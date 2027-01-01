#!/usr/bin/env python3
"""Full excluded record schema from part1; source-page hints in _t09_candidates.json for my venues; PIL/AVIF capability."""
import json, os, sys

base = os.path.dirname(os.path.abspath(__file__))

p1 = json.load(open(os.path.join(base, 'photo-verdicts.part1.json')))
ex = p1['eurostars-magnificent-mile']['excluded']
print('=== FULL EXCLUDED RECORD SCHEMA (all keys) ===')
print(json.dumps(ex[0], indent=1))
print('excluded[1] keys:', list(ex[1].keys()))

print('\n=== _t09_candidates.json structure (my venues only) ===')
cand = json.load(open(os.path.join(base, '_t09_candidates.json')))
print('top type:', type(cand).__name__)
if isinstance(cand, dict):
    print('top keys:', list(cand.keys())[:8])
    mine = {k: v for k, v in cand.items() if k in ('the-rookery', 'uic-meetings-and-conferences', 'aloft-chicago-downtown-river-north')}
    for k, v in mine.items():
        print('--- venue:', k, '| type:', type(v).__name__)
        if isinstance(v, list):
            print('   n items:', len(v))
            if v:
                print('   item0 keys:', list(v[0].keys()) if isinstance(v[0], dict) else v[0])
                print('   item0:', json.dumps(v[0], ensure_ascii=False)[:500])
        elif isinstance(v, dict):
            print('   keys:', list(v.keys()))

print('\n=== PIL / AVIF capability ===')
try:
    import PIL
    from PIL import Image
    print('PIL version:', PIL.__version__)
    for fmt in ('WEBP', 'AVIF'):
        try:
            print(fmt, 'registered:', fmt in Image.registered_extensions() or fmt in Image.MIME.values() or (hasattr(Image, 'open') and fmt.lower() in getattr(Image, '_open_ids', {})))
        except Exception as e:
            print(fmt, 'check error:', e)
    # try opening one avif capture
    ap = os.path.join(base, 'captures', 'photos', '132.avif')
    im = Image.open(ap)
    im.load()
    print('avif open OK:', ap, im.format, im.size, im.mode)
except Exception as e:
    print('PIL error:', type(e).__name__, e)
