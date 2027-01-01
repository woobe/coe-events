#!/usr/bin/env python3
"""T09g step 2: deep inspect — record fields in parts, manifest statuses, Munich meta formula."""
import json, os, collections

BASE = os.path.dirname(os.path.abspath(__file__))

def load(p):
    with open(p) as f:
        return json.load(f)

def trunc(v, n=160):
    s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
    return s if len(s) <= n else s[:n] + f"...(+{len(s)-n})"

# ---- Part record fields ----
print("=" * 70)
print("PART RECORD FIELDS (first venue of part1: allowed[0], excluded[0])")
d1 = load(os.path.join(BASE, "photo-verdicts.part1.json"))
v0 = list(d1.keys())[0]
vd = d1[v0]
print(f"venue={v0} candidates={trunc(vd.get('candidates'), 80)} allowed_count={vd.get('allowed_count')} excluded_count={vd.get('excluded_count')}")
print(f"  allowed list len={len(vd.get('allowed', []))} excluded list len={len(vd.get('excluded', []))}")
if vd.get("allowed"):
    a = vd["allowed"][0]
    print("  ALLOWED[0] keys:", sorted(a.keys()))
    for k in sorted(a.keys()):
        print(f"    {k}: {trunc(a[k])}")
if vd.get("excluded"):
    e = vd["excluded"][0]
    print("  EXCLUDED[0] keys:", sorted(e.keys()))
    for k in sorted(e.keys()):
        print(f"    {k}: {trunc(e[k])}")
print("  preflight keys:", sorted(vd.get("preflight", {}).keys()) if isinstance(vd.get("preflight"), dict) else trunc(vd.get("preflight"), 80))
print("  verified_on:", vd.get("verified_on"), " verifier_profile:", trunc(vd.get("verifier_profile"), 60))

# field-coverage across ALL parts: union of allowed/excluded keys
print("=" * 70)
print("FIELD COVERAGE ACROSS ALL PARTS")
all_allowed_keys = collections.Counter()
all_excluded_keys = collections.Counter()
n_allowed = n_excluded = 0
venue_part_map = {}
for i in range(1, 6):
    d = load(os.path.join(BASE, f"photo-verdicts.part{i}.json"))
    for slug, vd in d.items():
        if slug in venue_part_map:
            print(f"  !! venue {slug} appears in part{venue_part_map[slug]} AND part{i}")
        venue_part_map[slug] = i
        for a in vd.get("allowed", []):
            n_allowed += 1
            for k in a: all_allowed_keys[k] += 1
        for e in vd.get("excluded", []):
            n_excluded += 1
            for k in e: all_excluded_keys[k] += 1
print(f"totals: allowed={n_allowed} excluded={n_excluded} venues={len(venue_part_map)}")
print("allowed-record keys (key: count):")
for k, c in sorted(all_allowed_keys.items()):
    print(f"  {k}: {c}")
print("excluded-record keys (key: count):")
for k, c in sorted(all_excluded_keys.items()):
    print(f"  {k}: {c}")

# ---- Manifest statuses ----
print("=" * 70)
print("MANIFEST STATUSES")
man = load(os.path.join(BASE, "captures", "photos", "liveness-manifest.json"))
recs = man["records"]
st = collections.Counter(str(r.get("status")) for r in recs)
print("status distribution:", dict(st))
for r in recs:
    if str(r.get("status")) != "200":
        print("NON-200 record:", trunc(r, 400))
# idx range check
idxs = [r.get("idx") for r in recs]
print(f"idx: min={min(idxs)} max={max(idxs)} count={len(idxs)} distinct={len(set(idxs))}")

# ---- Munich meta formula ----
print("=" * 70)
print("MUNICH META FORMULA CHECK")
m = load(os.path.join(BASE, "..", "..", "munich", "2027", "photo-verdicts.json"))
allow_by_venue = collections.Counter(x["venue_slug"] for x in m["allowlist"])
pool_kinds = {"interior", "layout", "floor_plan", "past_event"}
for slug, pv in list(m["meta"]["per_venue"].items())[:4]:
    kinds = collections.Counter(x["view_kind"] for x in m["allowlist"] if x["venue_slug"] == slug)
    pool = sum(c for k, c in kinds.items() if k in pool_kinds)
    print(f"  {slug}: meta={trunc(pv, 300)}")
    print(f"    recomputed view_kinds={dict(kinds)} pool(in interior/layout/floor_plan/past_event)={pool} min(4,pool)={min(4,pool)}")
# sample allowlist + withheld items
print("  allowlist[0]:", trunc(m["allowlist"][0], 500))
print("  withheld[0]:", trunc(m["withheld"][0], 300))
print("  meta.note:", trunc(m["meta"]["note"], 600))
print("  meta top keys:", {k: (trunc(v, 100) if not isinstance(v, (dict, list)) else type(v).__name__) for k, v in m["meta"].items() if k != 'per_venue'})