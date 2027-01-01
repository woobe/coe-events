"""T14: Address Sky View geo retries (q3, q4)."""
import json, os, subprocess, time, urllib.parse, shutil

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
UA = 'coe-events-research/1.0 (venue geo verification)'
LAST = [0.0]

def search(slug, query, suffix=''):
    p = {'q': query, 'format': 'json', 'limit': '5'}
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode(p)
    time.sleep(max(0.0, 1.1 - (time.time() - LAST[0])))
    LAST[0] = time.time()
    r = subprocess.run(['curl', '-sS', '-A', UA, '--max-time', '30', url], capture_output=True, text=True)
    out = f'{ROOT}/captures/geo/{slug}-nominatim{suffix}.json'
    with open(out, 'w') as f:
        f.write(r.stdout)
    try:
        data = json.loads(r.stdout)
    except Exception:
        return f'PARSE_FAIL {r.stdout[:100]}'
    if not data:
        return 'NO_HITS'
    top = data[0]
    return f"HIT {top.get('lat')},{top.get('lon')} {top.get('name')} | {top.get('display_name','')[:110]}"

# preserve the NO_HITS attempt-2 evidence
p = f'{ROOT}/captures/geo/address-sky-view-nominatim.json'
if os.path.exists(p):
    shutil.copy(p, f'{ROOT}/captures/geo/address-sky-view-nominatim-q2-nohits.json')

print("q3:", search('address-sky-view', 'Address Sky View'))
print("q4:", search('address-sky-view', 'برج العنوان سكي فيو دبي', suffix='-q4'))