#!/usr/bin/env python3
"""T09f probe 1: print batch-5 venue records from the liveness manifest
and the top-level shape of part4.json (schema reference). Read-only."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
MANIFEST = os.path.join(BASE, "captures", "photos", "liveness-manifest.json")

BATCH5 = [
    "logan-center-for-the-arts",
    "hotel-505-river-north",
    "harold-washington-library-center",
    "chicago-architecture-center",
    "dusable-black-history-museum",
    "the-wheeler-mansion",
    "two-thirty",
    "iit-event-services",
    "platform-conference-center-320-s-canal",
]

man = json.load(open(MANIFEST))
print("MANIFEST TYPE:", type(man).__name__)
if isinstance(man, dict):
    print("MANIFEST KEYS:", list(man.keys()))
    recs = man.get("records") or man.get("photos") or man.get("candidates")
    if recs is None:
        # maybe venue-keyed
        for k, v in man.items():
            print("  key:", k, type(v).__name__)
elif isinstance(man, list):
    recs = man
print("TOTAL RECORDS:", len(recs))
print("SAMPLE RECORD KEYS:", list(recs[0].keys()))

mine = [r for r in recs if r.get("venue_slug") in BATCH5]
print("BATCH5 RECORDS:", len(mine))
from collections import Counter
print("PER VENUE:", dict(Counter(r["venue_slug"] for r in mine)))
print()
for r in sorted(mine, key=lambda r: (BATCH5.index(r["venue_slug"]), r.get("idx", 0))):
    print(json.dumps(r, ensure_ascii=False))

print()
print("=== PART4 TOP-LEVEL SHAPE ===")
p4 = json.load(open(os.path.join(BASE, "photo-verdicts.part4.json")))
def shape(o, depth=0, maxd=2):
    pad = "  " * depth
    if isinstance(o, dict):
        for k, v in list(o.items())[:10]:
            if isinstance(v, (dict, list)) and depth < maxd:
                print(f"{pad}{k}: {type(v).__name__}")
                shape(v, depth + 1, maxd)
            else:
                n = len(v) if isinstance(v, (list, dict)) else v
                print(f"{pad}{k}: {type(v).__name__} = {str(n)[:100]}")
    elif isinstance(o, list):
        print(f"{pad}[list len {len(o)}]")
        if o and depth < maxd:
            shape(o[0], depth + 1, maxd)
shape(p4)