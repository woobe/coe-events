import json, sys
slug = sys.argv[1]
p = f'/home/joe/repo_dev/coe-events/research/dubai/2027/captures/geo/{slug}-nominatim.json'
try:
    d = json.load(open(p))
except Exception as e:
    print('READ FAIL', e); sys.exit(1)
print('hits:', len(d))
for x in d[:4]:
    print(f"  {x.get('lat')},{x.get('lon')} | {x.get('type')} | {x.get('display_name','')[:110]}")