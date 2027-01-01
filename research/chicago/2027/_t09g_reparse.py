#!/usr/bin/env python3
"""T09g: re-parse spot-check of the merged file (no inline -c)."""
import json, os
BASE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE, "photo-verdicts.json"), encoding="utf-8") as f:
    d = json.load(f)
print("re-parse OK; allowlist", len(d["allowlist"]), "withheld", len(d["withheld"]))
print("top-level key order:", list(d.keys()))
print("meta key order:", list(d["meta"].keys()))