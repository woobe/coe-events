#!/usr/bin/env python3
"""T09f probe 6: cvent/thumbnail precedent in parts 1-4 + allowed-record
size distribution where recorded."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
for part in ("photo-verdicts.part1.json", "photo-verdicts.part2.json", "photo-verdicts.part3.json", "photo-verdicts.part4.json"):
    d = json.load(open(os.path.join(BASE, part)))
    for vname, v in d.items():
        for rec in v["allowed"]:
            u = rec.get("url", "")
            if "cvent" in u or "d=384" in u or "d=640" in u:
                print(f"ALLOWED {part} {vname} idx={rec.get('idx')} {u[:110]}")
        for rec in v["excluded"]:
            u = rec.get("url", "")
            if "cvent" in u or "d=384" in u or "d=640" in u:
                print(f"EXCLUDED {part} {vname} idx={rec.get('idx')} reason={rec.get('reason')} {u[:110]}")
print("--- done ---")
# also: what sizes did part2 aloft (marriott avif) records note? and part3 impact-house resize note
d = json.load(open(os.path.join(BASE, "photo-verdicts.part3.json")))
for vname, v in d.items():
    for rec in v["allowed"]:
        if rec.get("idx") in (67, 76):
            print("PART3 allowed sample integrity:", rec.get("integrity", "")[:220])
            print("  verified_status:", rec.get("verified_status", "")[:260])