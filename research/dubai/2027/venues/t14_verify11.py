"""T14: closing_time / event_window convention survey in precedents."""
import json, glob

ROOT = '/home/joe/repo_dev/coe-events'
for city in ['chicago', 'munich']:
    for fp in sorted(glob.glob(f'{ROOT}/research/{city}/2027/venues/*.json'))[:6]:
        d = json.load(open(fp))
        ct = d.get('closing_time')
        if ct:
            print(f"{city}/{fp.split('/')[-1]}: closing_time={ct!r} opening_hours={str(d.get('opening_hours'))[:90]!r} ew_status={d.get('event_window_status')}")