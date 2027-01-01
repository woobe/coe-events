"""T14: Sofitel geo q2 + preserve attempt1."""
import json, os, subprocess, time, urllib.parse, shutil

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
UA = 'coe-events-research/1.0 (venue geo verification)'
p = f'{ROOT}/captures/geo/sofitel-dubai-downtown-nominatim.json'
shutil.copy(p, f'{ROOT}/captures/geo/sofitel-dubai-downtown-nominatim-attempt1.json')

q = 'Sofitel Dubai Downtown hotel'
url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': q, 'format': 'json', 'limit': '5'})
time.sleep(1.2)
r = subprocess.run(['curl', '-sS', '-A', UA, '--max-time', '30', url], capture_output=True, text=True)
out = f'{ROOT}/captures/geo/sofitel-dubai-downtown-nominatim-q2.json'
with open(out, 'w') as f:
    f.write(r.stdout)
data = json.loads(r.stdout) if r.stdout.strip().startswith('[') else []
print(f"q2 '{q}': {len(data)} hits")
for d in data[:4]:
    print(f"  {d.get('lat')},{d.get('lon')} | {d.get('name')} | {d.get('display_name','')[:100]} | type={d.get('type')}")