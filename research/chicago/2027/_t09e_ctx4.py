#!/usr/bin/env python3
"""T09e: full raw records for one mhub/wndr/piano candidate + mart page image search."""
import json, re

cands = json.load(open("_t09_candidates.json"))
for idx in (85, 144, 96, 155):
    r = next(x for x in cands if x["idx"] == idx)
    print("FULL idx%d:" % idx, json.dumps(r, ensure_ascii=False))
    print()

mart = open("captures/discovery/worklife-meetings-mart.html", encoding="utf-8", errors="replace").read()
print("MART len", len(mart))
for pat in ["wp-content/uploads", "Marshalls", "marshalls", "Food Hall", "food-hall", "Founders"]:
    hits = [m.start() for m in re.finditer(re.escape(pat), mart, re.I)]
    print("--- %r hits: %d" % (pat, len(hits)))
    for h in hits[:3]:
        print("   ...%s..." % mart[max(0, h - 200):h + 150].replace("\n", " "))
