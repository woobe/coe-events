#!/usr/bin/env python3
"""T14 final validation: all Dubai venue records parse, 62 keys, key-set == Chicago T04 shape."""
import json, os, glob, re

V = '/home/joe/repo_dev/coe-events/research/dubai/2027/venues'
C = '/home/joe/repo_dev/coe-events/research/chicago/2027/venues'

files = sorted(glob.glob(os.path.join(V, '*.json')))
files = [f for f in files if not os.path.basename(f).startswith('t14_') and 'fx-' not in os.path.basename(f) and 'candidates' not in os.path.basename(f)]
print(f"DUBAI RECORDS: {len(files)}")

# reference key set from Chicago
ref = None
for cf in sorted(glob.glob(os.path.join(C, '*.json'))):
    if os.path.basename(cf).startswith('t14'):
        continue
    ref = set(json.load(open(cf)).keys())
    break

bad = []
for fp in files:
    name = os.path.basename(fp)
    try:
        rec = json.load(open(fp))
    except Exception as e:
        bad.append(f"{name}: PARSE_FAIL {e}")
        continue
    keys = set(rec.keys())
    if len(keys) != 62:
        bad.append(f"{name}: {len(keys)} keys")
    if ref is not None and keys != ref:
        bad.append(f"{name}: keyset diff +{sorted(keys-ref)} -{sorted(ref-keys)}")
    # spot checks
    if rec.get('record') != 'run-a-venue-deep-dive/1':
        bad.append(f"{name}: record id {rec.get('record')}")
    if not rec.get('name'):
        bad.append(f"{name}: no name")
    if rec.get('city') != 'dubai':
        bad.append(f"{name}: city {rec.get('city')}")
    fd = rec.get('food_drink_checks', {})
    for k in ('venue_catering', 'delivery_allowed', 'alcohol_allowed'):
        if k not in fd:
            bad.append(f"{name}: food_drink_checks missing {k}")
    if 'transit' not in rec:
        bad.append(f"{name}: no transit")

# capture-existence check (t_c6e16ea3 fix round 1): every captures/... path cited in a
# record must resolve to an existing file under the Dubai research base.
BASE_DUBAI = '/home/joe/repo_dev/coe-events/research/dubai/2027'

def _strs(o):
    if isinstance(o, dict):
        for v in o.values(): yield from _strs(v)
    elif isinstance(o, list):
        for v in o: yield from _strs(v)
    elif isinstance(o, str):
        yield o

for fp in files:
    for s in _strs(json.load(open(fp))):
        for m in re.findall(r'captures/[A-Za-z0-9_\-./]+', s):
            if not os.path.exists(os.path.join(BASE_DUBAI, m.rstrip('.'))):
                bad.append(f"{os.path.basename(fp)}: unresolved citation {m}")

print("PROBLEMS:" if bad else "ALL CLEAN")
for b in bad:
    print("  -", b)

# capacity + geo summary
print("\nSUMMARY (name | capacity_comfortable | lat,lon | geo lat set):")
for fp in files:
    rec = json.load(open(fp))
    lat, lon = rec.get('latitude'), rec.get('longitude')
    geo = 'geo' if lat is not None else 'NO_PIN'
    print(f"  {rec['slug']:38s} | cap={rec.get('capacity_comfortable')} | {lat},{lon} | {geo}")

# O-C (Hygiene B): honest exit code — a CI-style caller must see failures.
raise SystemExit(1 if bad else 0)