"""T14 resume: verify 8 existing records vs Munich precedent; list remaining leads."""
import json, os, glob, sys

ROOT = os.path.expanduser('~/repo_dev/coe-events')

def keys_of(path):
    with open(path) as f:
        return json.load(f)

munich_files = sorted(glob.glob(f'{ROOT}/research/munich/2027/venues/*.json'))
print("MUNICH files:", len(munich_files))
if munich_files:
    m = keys_of(munich_files[0])
    print("Munich top-level keys:", sorted(m.keys()))

chi_files = sorted(glob.glob(f'{ROOT}/research/chicago/2027/venues/*.json'))
print("\nCHICAGO files:", len(chi_files))
if chi_files:
    c = keys_of(chi_files[0])
    print("Chicago top-level keys:", sorted(c.keys()))

dub_files = sorted(glob.glob(f'{ROOT}/research/dubai/2027/venues/*.json'))
print("\nDUBAI records:", len(dub_files))
for fp in dub_files:
    try:
        d = keys_of(fp)
        print(f"  OK {os.path.basename(fp)}: {len(d)} keys | record_id={d.get('record_id')}")
    except Exception as e:
        print(f"  FAIL {os.path.basename(fp)}: {e}")

# candidates.json summary
cand_path = f'{ROOT}/research/dubai/2027/candidates.json'
cand = keys_of(cand_path)
print("\nCANDIDATES type:", type(cand).__name__)
if isinstance(cand, dict):
    print("  top keys:", sorted(cand.keys()))
    leads = cand.get('leads') or cand.get('candidates') or cand.get('records')
else:
    leads = cand
if leads:
    print("  lead count:", len(leads))
    for i, l in enumerate(leads):
        if isinstance(l, dict):
            print(f"  [{i}] name={l.get('name') or l.get('venue') or l.get('title')} | district={l.get('district')} | status={l.get('status') or l.get('open_status')} | id={l.get('lead_id') or l.get('id')}")
        else:
            print(f"  [{i}] {l}")
EOF_MARKER = None