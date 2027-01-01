#!/usr/bin/env python3
"""T14 geo helper: Nominatim search -> captures/geo/<slug>-nominatim.json
Usage: python3 t14geo.py <slug> <query> [extra params...]
Saves the raw Nominatim JSON array response. 1 req/sec pacing built in.
"""
import json, os, subprocess, sys, time, urllib.parse

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
UA = 'coe-events-research/1.0 (venue geo verification)'
LAST = [0.0]

def search(slug, query, **params):
    p = {'q': query, 'format': 'json', 'limit': '5', **params}
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode(p)
    time.sleep(max(0.0, 1.1 - (time.time() - LAST[0])))
    LAST[0] = time.time()
    r = subprocess.run(['curl', '-sS', '-A', UA, '--max-time', '30', url],
                       capture_output=True, text=True)
    out = os.path.join(ROOT, 'captures/geo', f'{slug}-nominatim.json')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w') as f:
        f.write(r.stdout)
    try:
        data = json.loads(r.stdout)
    except Exception:
        return out, f'PARSE_FAIL {r.stdout[:120]}'
    if not isinstance(data, list) or not data:
        return out, 'NO_HITS'
    top = data[0]
    return out, f"HIT {top.get('lat')},{top.get('lon')} {top.get('display_name','')[:110]}"

if __name__ == '__main__':
    slug, query = sys.argv[1], sys.argv[2]
    out, msg = search(slug, query)
    print(msg)
    print(out)