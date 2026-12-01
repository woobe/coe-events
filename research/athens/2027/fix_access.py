import json
from pathlib import Path
p = Path(__file__).resolve().parent / 'venues.raw.json'
V = json.loads(p.read_text())
add = (' The venue-hire page also prints "All Museum areas are friendly and accessible to people with mobility disabilities."')
n = 0
for v in V:
    if v['name'].startswith('Museum of Cycladic Art'):
        if 'friendly and accessible' not in v['evidence']['observed_facts']:
            v['evidence']['observed_facts'] += add
            n += 1
p.write_text(json.dumps(V, ensure_ascii=False, indent=1))
print('patched', n)
