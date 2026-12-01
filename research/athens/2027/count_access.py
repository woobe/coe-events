import json
from pathlib import Path
V = json.loads((Path(__file__).resolve().parent / 'venues.raw.json').read_text())
hits = [v['name'] for v in V if 'accessib' in v['evidence']['observed_facts'].lower()]
print(len(hits))
for h in hits:
    print(' -', h)
