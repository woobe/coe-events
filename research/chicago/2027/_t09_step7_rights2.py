#!/usr/bin/env python3
"""T09 step 7: Munich licence-derivation precedent + Chicago per-venue site
copyright/terms statements from existing captures."""
import json, glob, os, re

# --- 1. Munich precedent: full note + how records' rights compare to verdict licences ---
m = json.load(open('/home/joe/repo_dev/coe-events/research/munich/2027/photo-verdicts.json'))
print('=== MUNICH FULL NOTE ===')
print(m['meta']['note'])
print()
mun_rec = None
for f in glob.glob('/home/joe/repo_dev/coe-events/research/munich/2027/venues/*.json'):
    mun_rec = json.load(open(f))
    break
if mun_rec:
    gal = (mun_rec.get('photos') or {}).get('operator_gallery') or {}
    print('=== MUNICH sample record gallery.rights ===')
    print(json.dumps(gal.get('rights'), ensure_ascii=False)[:500])
    print('sample venue slug:', mun_rec.get('slug'))

# does the Munich BVF verdict licence text appear in its venue record?
bfv_verdict_licence = next((a['licence'] for a in m['allowlist'] if a['venue_slug'].startswith('bfv')), '')
print('\nBVF verdict licence first 200:', bfv_verdict_licence[:200])
found_in_record = False
for f in glob.glob('/home/joe/repo_dev/coe-events/research/munich/2027/venues/*.json'):
    txt = open(f, encoding='utf-8', errors='replace').read()
    if 'Die Website beinhaltet' in txt or 'urheber- und/oder markenrechtlich' in txt:
        found_in_record = True
        print(f'  -> BVF impressum text FOUND in venue record {os.path.basename(f)}')
        break
if not found_in_record:
    print('  -> BVF impressum text NOT found in venue records => Munich fetched site terms during verification')

# --- 2. Chicago: per-venue copyright/terms lines from existing captures ---
R = '/home/joe/repo_dev/coe-events/research/chicago/2027'
cands = json.load(open(f'{R}/_t09_candidates.json'))
venues = sorted({c['venue_slug'] for c in cands})

CAP_KW = re.compile(r'(©\s*[^<\n]{0,80}|\(c\)\s*[^<\n]{0,80}|copyright[^<\n]{0,100}|all rights reserved[^<\n]{0,60}|photo[s]? (by|provided by|courtesy)[^<\n]{0,100}|credits?[^<\n]{0,80})', re.I)

print('\n\n=== CHICAGO per-venue copyright/credit lines from captures ===')
for slug in venues:
    v = json.load(open(f'{R}/venues/{slug}.json'))
    gal = (v.get('photos') or {}).get('operator_gallery') or {}
    cap_paths = list(gal.get('captures') or [])
    for e in gal.get('files', []):
        if isinstance(e, dict) and e.get('capture') and e['capture'] not in cap_paths:
            cap_paths.append(e['capture'])
    lines = []
    for cp in cap_paths:
        p = os.path.join(R, cp)
        if not os.path.exists(p):
            lines.append(f'[{cp}: MISSING]')
            continue
        txt = open(p, encoding='utf-8', errors='replace').read()
        seen = set()
        for mm in CAP_KW.finditer(txt):
            frag = ' '.join(mm.group(0).split())[:110]
            low = frag.lower()
            if any(x in low for x in ('bootstrap', 'jquery', 'google', 'facebook', 'twitter', 'wayback', 'internet archive', 'javascript', 'cookie', 'privacy', 'css', 'font', 'svg', 'xml')):
                continue
            if frag not in seen:
                seen.add(frag)
                lines.append(f'[{os.path.basename(cp)}] {frag}')
            if len(lines) >= 8:
                break
        if len(lines) >= 8:
            break
    print(f'\n--- {slug} ---')
    for l in lines[:6]:
        print(f'   {l}')
