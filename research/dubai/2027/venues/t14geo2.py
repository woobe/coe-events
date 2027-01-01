"""T14: show all Nominatim alternatives for the three Address hotels + retry queries."""
import json, os, subprocess, time, urllib.parse

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
for slug in ['address-downtown', 'address-sky-view', 'palace-downtown']:
    p = f'{ROOT}/captures/geo/{slug}-nominatim.json'
    if os.path.exists(p):
        try:
            data = json.load(open(p))
        except Exception:
            data = []
        print(f"\n{slug}: {len(data)} saved alternatives")
        for d in data[:5]:
            print(f"  {d.get('lat')},{d.get('lon')} | {d.get('name')} | {d.get('display_name','')[:110]} | type={d.get('type')}")

# retries
# preserve attempt-1 evidence before retries overwrite
import shutil
for slug in ['address-downtown', 'address-sky-view', 'palace-downtown']:
    p = f'{ROOT}/captures/geo/{slug}-nominatim.json'
    if os.path.exists(p):
        shutil.copy(p, f'{ROOT}/captures/geo/{slug}-nominatim-attempt1.json')

UA = 'coe-events-research/1.0 (venue geo verification)'
LAST = [0.0]
def search(slug, query):
    p = {'q': query, 'format': 'json', 'limit': '5'}
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode(p)
    time.sleep(max(0.0, 1.1 - (time.time() - LAST[0])))
    LAST[0] = time.time()
    r = subprocess.run(['curl', '-sS', '-A', UA, '--max-time', '30', url], capture_output=True, text=True)
    out = f'{ROOT}/captures/geo/{slug}-nominatim.json'
    with open(out, 'w') as f:
        f.write(r.stdout)
    try:
        data = json.loads(r.stdout)
    except Exception:
        return f'PARSE_FAIL {r.stdout[:100]}'
    if not data:
        return 'NO_HITS'
    top = data[0]
    return f"HIT {top.get('lat')},{top.get('lon')} {top.get('name')} | {top.get('display_name','')[:100]}"

print("\n--- retries ---")
print("address-downtown q2:", search('address-downtown', 'Address Downtown hotel Dubai'))
print("address-sky-view q2:", search('address-sky-view', 'Address Sky View hotel Dubai'))
print("palace-downtown q2:", search('palace-downtown', 'Palace Downtown hotel Dubai'))