#!/usr/bin/env python3
"""T09f probe 4: venue source URLs by name + alt texts + AVIF precedent in
earlier parts. Read-only."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
NAMES = [
    "Logan Center", "Hotel 505", "Harold Washington", "Chicago Architecture",
    "DuSable", "Wheeler", "Two Thirty", "Illinois Institute", "Platform",
]

cand = json.load(open(os.path.join(BASE, "candidates.json")))
print("=== VENUE RECORDS matching batch5 names ===")
for v in cand["candidates"]:
    nm = v.get("name", "")
    if any(n.lower() in nm.lower() for n in NAMES):
        print(json.dumps({k: v.get(k) for k in ("name", "source_url", "additional_sources", "capture", "additional_captures", "accessed_on") if k in v}, ensure_ascii=False))

print()
print("=== ALT texts for batch5 candidates ===")
t9 = json.load(open(os.path.join(BASE, "_t09_candidates.json")))
for c in t9:
    if "alt" in c:
        print(c["idx"], c["venue_slug"], "| alt:", c["alt"])

print()
print("=== AVIF handling precedent in part2/3/4 ===")
for part in ("photo-verdicts.part2.json", "photo-verdicts.part3.json", "photo-verdicts.part4.json"):
    d = json.load(open(os.path.join(BASE, part)))
    found = 0
    for vname, v in d.items():
        for rec in v["allowed"] + v["excluded"]:
            lp = rec.get("local_path", "")
            if lp.endswith(".avif"):
                print(f"--- {part} {vname} idx={rec.get('idx')} local_path={lp}")
                print("    integrity:", rec.get("integrity", "(no integrity field)"))
                print("    verified_status:", rec.get("verified_status", "(none)")[:200])
                found += 1
    if not found:
        print(f"--- {part}: no .avif records")