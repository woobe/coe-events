import json
from pathlib import Path
BASE = Path(__file__).resolve().parent
status = {}
for line in (BASE / 'captures/fetch_status.txt').read_text().splitlines():
    p = line.split()
    if len(p) >= 4:
        status[p[3]] = p[1]

def norm(u):
    return u.split('#')[0].rstrip('/')

urls = set()
for f, key in [('venues.raw.json', 'source_url'), ('communities.raw.json', 'source_url'), ('calendar_conflicts.json', 'source_url')]:
    for r in json.loads((BASE / f).read_text()):
        urls.add(r[key])

missing = []
for u in sorted(urls):
    if norm(u) not in {norm(x) for x in status}:
        missing.append(u)
print('cited urls', len(urls), 'not captured:', len(missing))
for m in missing:
    print('  MISSING', m)

text = (BASE / 'evidence_summary.md').read_text() + (BASE / 'city_input.json').read_text()
for phrase in ['recommended date', 'recommend a date', 'Date window', 'preferred date', 'best week', 'we suggest']:
    print(phrase, text.lower().count(phrase.lower()))
