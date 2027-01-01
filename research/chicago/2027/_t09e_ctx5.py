#!/usr/bin/env python3
"""T09e: mart page context + Munich/part exclusion-reason and view-kind vocabulary."""
import json, re, collections

mart = open("captures/discovery/worklife-meetings-mart.html", encoding="utf-8", errors="replace").read()
print("MART len", len(mart))
for pat in ["Marshall", "catering", "Catering", "Founders", "Food hall", "food hall", "Food-Hall", "Landing"]:
    hits = [m.start() for m in re.finditer(re.escape(pat), mart)]
    print("--- %r hits: %d" % (pat, len(hits)))
    for h in hits[:2]:
        print("   ...%s..." % mart[max(0, h - 150):h + 150].replace("\n", " "))

print()
print("=== view_kind + reason vocab across munich/parts ===")
vk, rs = collections.Counter(), collections.Counter()
for f in ["../../munich/2027/photo-verdicts.json", "photo-verdicts.part1.json",
          "photo-verdicts.part2.json", "photo-verdicts.part3.json"]:
    try:
        d = json.load(open(f))
    except Exception as ex:
        print(f, "ERR", ex); continue
    for venue, rec in d.items():
        if not isinstance(rec, dict):
            continue
        for a in rec.get("allowed", []):
            vk[("A", a.get("view_kind"))] += 1
        for e in rec.get("excluded", []):
            vk[("E", e.get("view_kind"))] += 1
            rs[(f.split("/")[-1], e.get("reason"))] += 1
print("VIEW KINDS:")
for k, v in sorted(vk.items()):
    print(" ", k, v)
print("REASONS:")
for k, v in sorted(rs.items()):
    print(" ", k, v)
