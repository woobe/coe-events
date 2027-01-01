#!/usr/bin/env python3
"""T14: geo retries — TEC One Central, DWTC, Renaissance, Delano Bluewaters."""
import json, os, subprocess, time, urllib.parse, shutil

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
UA = 'coe-events-research/1.0 (venue geo verification)'
LAST = [0.0]

def search(slug, query, suffix=''):
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': query, 'format': 'json', 'limit': '5'})
    time.sleep(max(0.0, 1.1 - (time.time() - LAST[0])))
    LAST[0] = time.time()
    r = subprocess.run(['curl', '-sS', '-A', UA, '--max-time', '30', url], capture_output=True, text=True)
    out = f'{ROOT}/captures/geo/{slug}-nominatim{suffix}.json'
    with open(out, 'w') as f:
        f.write(r.stdout)
    try:
        data = json.loads(r.stdout)
    except Exception:
        return f'PARSE_FAIL'
    if not data:
        return 'NO_HITS'
    top = data[0]
    alts = '; '.join(f"{d.get('name')}({d.get('lat')},{d.get('lon')})" for d in data[1:3])
    return f"HIT {top.get('lat')},{top.get('lon')} | {top.get('name')} | {top.get('display_name','')[:95]} | type={top.get('type')} | alts: {alts[:110]}"

# preserve attempt1 files
for slug in ['the-executive-centre-dubai', 'dwtc-meeting-rooms', 'renaissance-business-bay', 'delano-dubai']:
    p = f'{ROOT}/captures/geo/{slug}-nominatim.json'
    if os.path.exists(p):
        shutil.copy(p, f'{ROOT}/captures/geo/{slug}-nominatim-attempt1.json')

print("TEC q2:", search('the-executive-centre-dubai', 'One Central Tower Dubai'))
print("DWTC q2:", search('dwtc-meeting-rooms', 'Dubai World Trade Centre'))
print("Renaissance q2:", search('renaissance-business-bay', 'Renaissance Business Bay Hotel Dubai'))
print("Delano q2:", search('delano-dubai', 'Bluewaters Island Dubai'))