import json
from pathlib import Path
p = Path(__file__).resolve().parent / 'venues.raw.json'
V = json.loads(p.read_text())
n = 0
for v in V:
    t = v['evidence']['observed_facts']
    if ('station' not in t.lower()) and ('metro' not in t.lower()):
        t = t.rstrip() + ' The captured page prints no station name, so the nearest transit stop is unknown and not inferred from the address.'
        v['evidence']['observed_facts'] = t
        n += 1
p.write_text(json.dumps(V, ensure_ascii=False, indent=1))
print('added transit-unknown sentence to', n)
