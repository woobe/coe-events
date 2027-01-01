#!/usr/bin/env python3
"""T14: photo-candidate scan over ALL venue captures -> .photos_all.json (with HEAD status)."""
import sys, os, json, glob, re, subprocess
sys.path.insert(0, '/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
from t14photos import extract

UA = 'coe-events-research/1.0 (venue deep-dive research)'
out = {}
for path in sorted(glob.glob('../captures/venues/*/*.html')):
    rel = os.path.relpath(path, '../captures/venues')
    slug = rel.split('/')[0]
    try:
        res = extract(rel)
    except Exception as e:
        res = []
        print('ERR', rel, e)
    for e in res:
        r = subprocess.run(['curl', '-sS', '-I', '-A', UA, '--max-time', '15',
                            '-o', '/dev/null', '-w', '%{http_code}', e['url']],
                           capture_output=True, text=True)
        e['http_status'] = r.stdout.strip()[-3:] or 'FAIL'
    out[rel] = res
    print(f'{rel}: {len(res)} candidates', flush=True)
json.dump(out, open('.photos_all.json', 'w'), indent=1)
print('DONE .photos_all.json')