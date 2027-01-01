#!/usr/bin/env python3
"""T09g: full manifest records for idx 13/14 (the inherited duplicate)."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
man = json.load(open(os.path.join(BASE, "captures", "photos", "liveness-manifest.json")))
for r in man["records"]:
    if r["idx"] in (13, 14):
        print(json.dumps(r, indent=1, ensure_ascii=False))