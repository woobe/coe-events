"""T14: resolve the eligibility-key mystery across all Chicago records."""
import json, glob, os

ROOT = '/home/joe/repo_dev/coe-events'
files = sorted(glob.glob(f'{ROOT}/research/chicago/2027/venues/*.json'))
print("total:", len(files))
for fp in files:
    d = json.load(open(fp))
    has = 'eligibility_and_outside_hire' in d
    val = d.get('eligibility_and_outside_hire')
    raw = open(fp).read()
    rawhas = 'eligibility' in raw
    print(f"{os.path.basename(fp):55s} key_in_json={has} raw_has={rawhas} val_type={type(val).__name__} keys={len(d)}")