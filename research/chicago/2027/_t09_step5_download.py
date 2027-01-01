#!/usr/bin/env python3
"""T09 clean-rebuild step 5: quarantine crashed-run captures, download all 157
candidates FRESH (this is the fresh reachability re-check + capture evidence).
Writes captures/photos/liveness-manifest.json (run 868)."""
import json, os, sys, hashlib, time, shutil
import urllib.request, urllib.error, ssl
from concurrent.futures import ThreadPoolExecutor, as_completed

R = '/home/joe/repo_dev/coe-events/research/chicago/2027'
OLD = f'{R}/captures/photos'
NEW = f'{R}/captures/photos'
QUAR = f'{R}/captures/photos_run867_quarantine'
UA = ('Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36')
TIMEOUT = 25
RETRIES = 2

# 1. quarantine
if os.path.exists(QUAR):
    print('quarantine dir already exists — aborting to avoid double-move'); sys.exit(1)
shutil.move(OLD, QUAR)
os.makedirs(NEW)
with open(f'{QUAR}/README.md', 'w') as fh:
    fh.write("""# Quarantine — crashed run 867 artifacts (NOT merged, NOT evidence)

Run 867 (T09 attempt 1) crashed on a gateway failure at 2026-12-07 03:18 UTC
mid-vision-verification (idx 0-127 of 157 recorded in its context; verdicts were
never written to disk). Per the card contract (#215): gateway crash = infra —
restart clean from approved inputs; never merge partial scratch.

Run 868 rebuilt from zero: candidates re-extracted from the T04 venue records
(verified 1:1 identical URL set vs this run's liveness-manifest.json), all images
re-downloaded fresh into ../photos/, all 157 vision verdicts re-derived in run 868.

Nothing in this directory was used as evidence for any run-868 verdict.
""")
print(f'quarantined crashed-run captures -> {QUAR}')

cands = json.load(open(f'{R}/_t09_candidates.json'))
print('candidates:', len(cands))

EXT = {'image/jpeg': '.jpg', 'image/jpg': '.jpg', 'image/png': '.png',
       'image/webp': '.webp', 'image/avif': '.avif', 'image/gif': '.gif',
       'image/tiff': '.tiff'}

ctx = ssl.create_default_context()

def fetch(c):
    idx, url = c['idx'], c['url']
    attempts = 0
    last_err = None
    for attempt in range(RETRIES + 1):
        attempts = attempt + 1
        try:
            req = urllib.request.Request(url, headers={
                'User-Agent': UA,
                'Accept': 'image/avif,image/webp,image/apng,image/*,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.9',
            })
            with urllib.request.urlopen(req, timeout=TIMEOUT, context=ctx) as resp:
                data = resp.read()
                ct = (resp.headers.get('Content-Type') or '').split(';')[0].strip().lower()
                status = resp.status
            if status >= 400:
                last_err = f'HTTP {status}'
                continue
            ext = EXT.get(ct)
            if ext is None:
                path_suffix = url.split('?')[0].rsplit('.', 1)[-1].lower()
                ext = '.' + path_suffix if 1 < len(path_suffix) <= 5 and path_suffix.isalnum() else '.bin'
            local = f'{idx:03d}{ext}'
            with open(f'{NEW}/{local}', 'wb') as fh:
                fh.write(data)
            return {
                'idx': idx, 'venue_slug': c['venue_slug'], 'url': url,
                'file': c['file'], 'status': status, 'bytes': len(data),
                'content_type': ct, 'local_path': f'captures/photos/{local}',
                'sha256': hashlib.sha256(data).hexdigest(), 'attempts': attempts,
                'error': None,
            }
        except urllib.error.HTTPError as e:
            last_err = f'HTTP {e.code}'
            time.sleep(1.5 * attempt)
        except Exception as e:
            last_err = f'{type(e).__name__}: {e}'
            time.sleep(1.5 * attempt)
    return {
        'idx': idx, 'venue_slug': c['venue_slug'], 'url': url,
        'file': c['file'], 'status': None, 'bytes': 0,
        'content_type': None, 'local_path': None,
        'sha256': None, 'attempts': attempts, 'error': last_err,
    }

results = []
t0 = time.time()
with ThreadPoolExecutor(max_workers=8) as ex:
    futs = {ex.submit(fetch, c): c for c in cands}
    done = 0
    for fu in as_completed(futs):
        r = fu.result()
        results.append(r)
        done += 1
        if done % 25 == 0:
            print(f'  ...{done}/{len(cands)} done ({time.time()-t0:.0f}s)')
results.sort(key=lambda r: r['idx'])

ok = [r for r in results if r['status'] and 200 <= r['status'] < 300 and r['content_type'].startswith('image/')]
bad = [r for r in results if r not in ok]
manifest = {
    'checked_on': time.strftime('%Y-%m-%d', time.gmtime()),
    'timeout_s': TIMEOUT, 'max_retries': RETRIES,
    'run': 868,
    'records': results,
}
with open(f'{NEW}/liveness-manifest.json', 'w') as fh:
    json.dump(manifest, fh, indent=1, ensure_ascii=False)

print(f'\nDONE in {time.time()-t0:.0f}s')
print(f'2xx image/* OK: {len(ok)} | problems: {len(bad)}')
for r in bad:
    print(f"  idx={r['idx']} {r['venue_slug']} status={r['status']} ct={r['content_type']} err={r['error']} url={r['url'][:90]}")
print('non-image 2xx (downloaded but not image/*):')
for r in results:
    if r['status'] and 200 <= r['status'] < 300 and not (r['content_type'] or '').startswith('image/'):
        print(f"  idx={r['idx']} {r['venue_slug']} status={r['status']} ct={r['content_type']} local={r['local_path']} url={r['url'][:90]}")
print('WROTE', f'{NEW}/liveness-manifest.json')
