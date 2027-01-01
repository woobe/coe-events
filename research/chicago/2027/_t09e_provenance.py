#!/usr/bin/env python3
"""T09e: dump source-page provenance for batch-4 records from _t09_candidates.json (structure-aware, batch-only)."""
import json

VENUES = ["wndr-museum", "mhub", "pianoforte-chicago",
          "worklife-meetings-at-the-mart", "chicago-cultural-center"]

c = json.load(open("_t09_candidates.json"))
print("top type:", type(c).__name__)
if isinstance(c, dict):
    print("top keys:", list(c.keys())[:10])
recs = None
if isinstance(c, list):
    recs = c
elif isinstance(c, dict):
    for k in ("records", "candidates", "photos", "items"):
        if k in c and isinstance(c[k], list):
            recs = c[k]; break
if recs is None:
    # maybe venue-keyed dict of lists
    print("venue-keyed?")
    for k, v in list(c.items())[:3]:
        print(k, type(v).__name__, (len(v) if isinstance(v, (list, dict)) else v))
else:
    print("n records:", len(recs))
    print("sample keys:", sorted(recs[0].keys()) if recs else None)
    batch = [r for r in recs if r.get("venue_slug") in VENUES or r.get("venue") in VENUES]
    print("batch n:", len(batch))
    for r in batch:
        slim = {k: v for k, v in r.items() if k in
                ("idx", "venue_slug", "venue", "url", "source", "source_page", "source_url",
                 "page", "page_url", "context", "caption", "alt", "title", "note", "room",
                 "room_name", "listing", "origin")}
        print(json.dumps(slim, ensure_ascii=False))
