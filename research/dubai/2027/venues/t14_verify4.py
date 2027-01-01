"""T14: find schema validators; survey eligibility_and_outside_hire usage across precedents."""
import json, glob, os, subprocess

ROOT = '/home/joe/repo_dev/coe-events'

# 1. search for schema validator files
r = subprocess.run(['bash', '-c',
                    f"find {ROOT} -maxdepth 4 \\( -name '*schema*' -o -name '*validate*' \\) -not -path '*/.git/*' -not -path '*/node_modules/*' -type f 2>/dev/null | head -30"],
                   capture_output=True, text=True, timeout=90)
print("schema/validate files in coe-events:")
print(r.stdout or "(none)")

# 2. eligibility usage survey
for city in ['chicago', 'munich']:
    files = sorted(glob.glob(f'{ROOT}/research/{city}/2027/venues/*.json'))
    nn = 0
    for fp in files:
        d = json.load(open(fp))
        if d.get('eligibility_and_outside_hire'):
            nn += 1
    print(f"{city}: {len(files)} records, {nn} with non-null eligibility_and_outside_hire")

# 3. full Munich bfv eligibility value (semantics check)
fp = f'{ROOT}/research/munich/2027/venues/bfv-event-arena-brienner-gärten.json'
d = json.load(open(fp))
print("\nMunich bfv eligibility full:")
print(json.dumps(d['eligibility_and_outside_hire'], indent=1)[:1200])