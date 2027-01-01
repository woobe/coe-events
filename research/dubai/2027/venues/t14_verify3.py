"""T14: inspect eligibility_and_outside_hire in precedents + find validate_schema.py."""
import json, glob, subprocess, os

ROOT = '/home/joe/repo_dev/coe-events'

chi = sorted(glob.glob(f'{ROOT}/research/chicago/2027/venues/*.json'))
for fp in chi[:2]:
    c = json.load(open(fp))
    print(f"== CHICAGO {os.path.basename(fp)}")
    print("eligibility_and_outside_hire:", json.dumps(c.get('eligibility_and_outside_hire'), indent=1)[:600])
    print("schema_note:", json.dumps(c.get('schema_note'))[:300])

mun = sorted(glob.glob(f'{ROOT}/research/munich/2027/venues/*.json'))
for fp in mun[:2]:
    d = json.load(open(fp))
    print(f"== MUNICH {os.path.basename(fp)}")
    print("eligibility:", json.dumps(d.get('eligibility_and_outside_hire'))[:300])

# find validate_schema.py
r = subprocess.run(['find', ROOT, '-name', 'validate_schema.py', '-not', '-path', '*/node_modules/*'],
                   capture_output=True, text=True, timeout=60)
print("\nvalidate_schema.py locations:")
print(r.stdout)