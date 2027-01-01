#!/usr/bin/env python3
"""T09f probe 2: exact record shapes from part4 + candidates.json metadata
for batch-5 venues. Read-only, prints only what is needed."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
BATCH5 = [
    "logan-center-for-the-arts", "hotel-505-river-north",
    "harold-washington-library-center", "chicago-architecture-center",
    "dusable-black-history-museum", "the-wheeler-mansion",
    "two-thirty", "iit-event-services",
    "platform-conference-center-320-s-canal",
]

p4 = json.load(open(os.path.join(BASE, "photo-verdicts.part4.json")))
# one allowed + one excluded record, full
for vname, v in p4.items():
    for rec in v["allowed"]:
        print("=== PART4 ALLOWED RECORD (%s) ===" % vname)
        print(json.dumps(rec, ensure_ascii=False, indent=1))
        break
    else:
        continue
    break
for vname, v in p4.items():
    for rec in v["excluded"]:
        print("=== PART4 EXCLUDED RECORD (%s) ===" % vname)
        print(json.dumps(rec, ensure_ascii=False, indent=1))
        break
    else:
        continue
    break

print()
print("=== CANDIDATES.JSON SHAPE ===")
cand = json.load(open(os.path.join(BASE, "candidates.json")))
print("TYPE:", type(cand).__name__)
if isinstance(cand, dict):
    print("KEYS:", list(cand.keys())[:20])
    items = cand.get("candidates") or cand.get("records")
    if items is None:
        for k, v in cand.items():
            print(" ", k, type(v).__name__, (len(v) if isinstance(v, (list, dict)) else v))
elif isinstance(cand, list):
    items = cand
print("N:", len(items))
print("SAMPLE KEYS:", list(items[0].keys()))
mine = [c for c in items if c.get("venue_slug") in BATCH5]
print("BATCH5 CANDIDATES:", len(mine))
print(json.dumps(mine[0], ensure_ascii=False, indent=1))
print("...")
# print all batch5 candidate metadata compactly
for c in mine:
    keep = {k: c.get(k) for k in ("idx", "venue_slug", "url", "source_page", "source", "rights", "rights_basis", "view_kind", "alt", "group") if k in c}
    print(json.dumps(keep, ensure_ascii=False))

print()
print("=== VENUES DIR ===")
vd = os.path.join(BASE, "venues")
print(sorted(os.listdir(vd))[:40])