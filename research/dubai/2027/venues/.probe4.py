import json, subprocess, sys, os
os.chdir('/home/joe/repo_dev/coe-events')
VALID = '/home/joe/repo_dev/hermes-skills/plan-event/scripts/validate_schema.py'
f = 'research/chicago/2027/venues/1871.json'
rec = json.load(open(f))
# venue kind is ARRAY: wrap single record
tmp = '/home/joe/.hermes/profiles/jnr-research/cache/scratch/_t14_probe_venue.json'
json.dump([rec], open(tmp, 'w'))
r = subprocess.run([sys.executable, VALID, 'venue', tmp], capture_output=True, text=True)
print('exit', r.returncode)
print(r.stdout[:800])
print(r.stderr[:1500])