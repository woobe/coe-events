#!/usr/bin/env python3
"""T09g step 4: source/view_kind distributions + Munich list ordering."""
import json, os, collections

BASE = os.path.dirname(os.path.abspath(__file__))

def load(p):
    with open(p) as f:
        return json.load(f)

parts = [load(os.path.join(BASE, f"photo-verdicts.part{i}.json")) for i in range(1, 6)]

src = collections.Counter()
vk = collections.Counter()
vk_excl = collections.Counter()
for d in parts:
    for slug, vd in d.items():
        for a in vd.get("allowed", []):
            src[str(a.get("source"))] += 1
            vk[str(a.get("view_kind"))] += 1
        for e in vd.get("excluded", []):
            # excluded records: do they carry view_kind? (keys earlier: no view_kind)
            pass
print("allowed source distribution:", dict(src))
print("allowed view_kind distribution:", dict(vk))

# Munich ordering precedent
m = load(os.path.join(BASE, "..", "..", "munich", "2027", "photo-verdicts.json"))
seen = []
last = None
for x in m["allowlist"]:
    if x["venue_slug"] != last:
        seen.append(x["venue_slug"])
        last = x["venue_slug"]
print("Munich allowlist venue block order:", seen)
print("Munich allowlist alphabetical?", seen == sorted(seen))
seenw = []
last = None
for x in m["withheld"]:
    if x["venue_slug"] != last:
        seenw.append(x["venue_slug"])
        last = x["venue_slug"]
print("Munich withheld venue block order:", seenw)
# per_venue key order in Munich meta
pv_keys = list(m["meta"]["per_venue"].keys())
print("Munich per_venue alphabetical?", pv_keys == sorted(pv_keys))
print("Munich per_venue keys:", pv_keys)
# part venue key order within each part
for i, d in enumerate(parts, 1):
    print(f"part{i} venue order:", list(d.keys()), "alphabetical?", list(d.keys()) == sorted(d.keys()))