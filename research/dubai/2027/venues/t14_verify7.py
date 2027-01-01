"""T14: Chicago eligibility key placement + eventspace delivery_allowed; then patch builder + 8 records."""
import json, re, os, glob

ROOT = '/home/joe/repo_dev/coe-events'
chi = sorted(glob.glob(f'{ROOT}/research/chicago/2027/venues/*.json'))[0]
lines = open(chi).read().splitlines()
for i, ln in enumerate(lines):
    if 'eligibility_and_outside_hire' in ln:
        print("Chicago line", i, ":", ln[:100])
        print("prev line:", lines[i-1].strip()[:80])
        print("next line:", lines[i+1].strip()[:80])

es = json.load(open(f'{ROOT}/research/dubai/2027/venues/eventspace-warehouse.json'))
print("\neventspace delivery_allowed:", json.dumps(es['food_drink_checks']['delivery_allowed'], indent=1)[:500])
print("\neventspace venue_catering:", json.dumps(es['food_drink_checks']['venue_catering'], indent=1)[:400])