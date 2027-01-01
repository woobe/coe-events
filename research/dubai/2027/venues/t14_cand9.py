"""T14: candidate entries 9-11 (Address trio) full detail."""
import json
ROOT = '/home/joe/repo_dev/coe-events'
cand = json.load(open(f'{ROOT}/research/dubai/2027/candidates.json'))
for idx in [9, 10, 11]:
    print(f"=== [{idx}] ===")
    print(json.dumps(cand['candidates'][idx], indent=1)[:1400])
    print()