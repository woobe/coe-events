#!/usr/bin/env python3
"""T09f probe 3: venue records for batch-5 venues + _t09_candidates.json
photo-candidate metadata (source pages, rights). Read-only."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
BATCH5 = [
    "logan-center-for-the-arts", "hotel-505-river-north",
    "harold-washington-library-center", "chicago-architecture-center",
    "dusable-black-history-museum", "the-wheeler-mansion",
    "two-thirty", "iit-event-services",
    "platform-conference-center-320-s-canal",
]

cand = json.load(open(os.path.join(BASE, "candidates.json")))
venues = cand["candidates"]
print("=== VENUE RECORDS (batch5) ===")
for v in venues:
    slug = v.get("slug") or v.get("venue_slug")
    if slug in BATCH5:
        keep = {k: v.get(k) for k in ("name", "slug", "category", "status", "district", "source_url", "additional_sources", "capture", "additional_captures", "accessed_on") if k in v}
        print(json.dumps(keep, ensure_ascii=False))

print()
print("=== _t09_candidates.json ===")
t9 = json.load(open(os.path.join(BASE, "_t09_candidates.json")))
print("TYPE:", type(t9).__name__)
if isinstance(t9, dict):
    print("KEYS:", list(t9.keys()))
    items = t9.get("candidates") or t9.get("records") or t9.get("photos")
else:
    items = t9
if items:
    print("N:", len(items), "SAMPLE KEYS:", list(items[0].keys()))
    mine = [c for c in items if c.get("venue_slug") in BATCH5]
    print("BATCH5:", len(mine))
    for c in mine:
        print(json.dumps(c, ensure_ascii=False))