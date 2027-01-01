#!/usr/bin/env python3
"""T09 clean-rebuild step 2: extract Chicago photo candidates from T04 venue records.
Writes small working file _t09_candidates.json; prints compact per-venue summary.
Also prints Munich verified-field shape + view_kind set for schema alignment.
Cross-checks candidate URL set against crashed-run liveness-manifest.json (consistency only).
"""
import json, glob, os
from collections import Counter, OrderedDict

R = '/home/joe/repo_dev/coe-events/research/chicago/2027'

# --- Munich schema details needed for alignment ---
m = json.load(open('/home/joe/repo_dev/coe-events/research/munich/2027/photo-verdicts.json'))
al = m['allowlist']
print('=== MUNICH alignment details ===')
print('view_kind values across allowlist:', sorted({a['view_kind'] for a in al}))
print('source values:', sorted({a['source'] for a in al}))
wm = next((a for a in al if a['source'] == 'wikimedia'), None)
if wm:
    print('\nwikipedia-entry example keys:', list(wm.keys()))
    print('  verified field:', json.dumps(wm.get('verified'), ensure_ascii=False)[:300])
    print('  licence:', json.dumps(wm.get('licence'), ensure_ascii=False)[:300])
    print('  rights_basis:', json.dumps(wm.get('rights_basis'), ensure_ascii=False)[:300])
op = al[0]
print('\noperator-entry verified field:', json.dumps(op.get('verified'), ensure_ascii=False)[:300])
print('operator-entry checked_on:', json.dumps(op.get('checked_on'), ensure_ascii=False)[:200])
print('operator-entry observed:', json.dumps(op.get('observed'), ensure_ascii=False)[:300])
print('operator-entry reason:', json.dumps(op.get('reason'), ensure_ascii=False)[:300])
print('\nmunich full note:', m['meta'].get('note', '')[:600])

# --- Chicago candidate extraction ---
files = sorted(glob.glob(f'{R}/venues/*.json'))
cands = []
entry_key_sets = Counter()
for f in files:
    v = json.load(open(f))
    slug = v.get('slug') or os.path.basename(f)[:-5]
    name = v.get('name')
    photos = v.get('photos') or {}
    subkeys = list(photos.keys())
    for gkey in ('operator_gallery', 'agency_gallery', 'wikimedia', 'wiki_images', 'other'):
        gal = photos.get(gkey)
        if gal is None:
            continue
        fl = gal.get('files') if isinstance(gal, dict) else gal
        if not isinstance(fl, list):
            print(f'  !! {slug}/{gkey}: unexpected shape {type(gal).__name__}')
            continue
        for entry in fl:
            if not isinstance(entry, dict):
                print(f'  !! {slug}/{gkey}: non-dict entry {entry!r}')
                continue
            entry_key_sets[tuple(sorted(entry.keys()))] += 1
            cands.append({
                'idx': len(cands),
                'venue_slug': slug,
                'venue_name': name,
                'gallery': gkey,
                'file': entry.get('file') or entry.get('filename'),
                'url': entry.get('url'),
                'record_http_status': entry.get('http_status'),
                'record_view_kind': entry.get('view_kind'),
                'record_capture': entry.get('capture'),
                'record_rights': entry.get('rights') or entry.get('licence') or entry.get('license'),
                'extra_keys': sorted(set(entry.keys()) - {'file', 'filename', 'url', 'http_status', 'view_kind', 'capture', 'rights', 'licence', 'license'}),
            })
    # count withheld subtree (not candidates; T04 already dispositioned)
    wh = photos.get('withheld')
    n_wh = len(wh.get('files', [])) if isinstance(wh, dict) and isinstance(wh.get('files'), list) else (len(wh) if isinstance(wh, list) else 0)
    if n_wh:
        print(f'  {slug}: withheld-subtree entries={n_wh} (not candidates)')

print(f'\n=== CHICAGO CANDIDATES: {len(cands)} ===')
per = Counter(c['venue_slug'] for c in cands)
per_g = Counter((c['venue_slug'], c['gallery']) for c in cands)
for slug in sorted(per):
    gs = {g: n for (s, g), n in per_g.items() if s == slug}
    print(f'  {slug}: {per[slug]}  {gs}')
print('\nphoto-entry key sets across all records:')
for ks, n in entry_key_sets.items():
    print(f'  {n}x {ks}')
print('\ngallery totals:', dict(Counter(c['gallery'] for c in cands)))
print('record view_kind values (provisional):')
for vk, n in Counter(str(c['record_view_kind']) for c in cands).most_common(20):
    print(f'  {n}x {vk}')
print('entries with record rights:', sum(1 for c in cands if c['record_rights']))
print('entries with extra keys:', {k: n for k, n in Counter(str(c['extra_keys']) for c in cands).items() if k != '[]'})

# url uniqueness check
urls = [c['url'] for c in cands]
dupes = [u for u, n in Counter(urls).items() if n > 1]
print('\nduplicate URLs across candidates:', dupes if dupes else 'none')
missing_url = [c['idx'] for c in cands if not c['url'] or not str(c['url']).startswith('http')]
print('candidates without http url:', missing_url if missing_url else 'none')

with open(f'{R}/_t09_candidates.json', 'w') as fh:
    json.dump(cands, fh, indent=1, ensure_ascii=False)
print(f'\nWROTE {R}/_t09_candidates.json ({os.path.getsize(f"{R}/_t09_candidates.json")} bytes)')

# --- cross-check vs crashed-run liveness manifest (consistency only, no verdicts) ---
lm_path = f'{R}/captures/photos/liveness-manifest.json'
if os.path.exists(lm_path):
    lm = json.load(open(lm_path))
    print('\n=== liveness-manifest cross-check (crashed-run artifact; URLs only) ===')
    print('manifest type:', type(lm).__name__, '| keys:' , list(lm.keys())[:8] if isinstance(lm, dict) else f'len={len(lm)}')
    lm_urls = set()
    entries = lm if isinstance(lm, list) else lm.get('entries') or lm.get('files') or lm.get('downloads') or []
    if isinstance(entries, list):
        for e in entries:
            if isinstance(e, dict) and e.get('url'):
                lm_urls.add(e['url'])
    my_urls = set(urls)
    print('manifest urls:', len(lm_urls), '| my urls:', len(my_urls))
    print('in manifest not mine:', len(lm_urls - my_urls), sorted(lm_urls - my_urls)[:5])
    print('mine not in manifest:', len(my_urls - lm_urls), sorted(my_urls - lm_urls)[:5])
