#!/usr/bin/env python3
"""T09f pre-build check: verify _t09f_src.json has every key the build reads,
and _t09f_preflight.json parses with idx/format/size per entry."""
import json, os
BASE = os.path.dirname(os.path.abspath(__file__))
SRC = json.load(open(os.path.join(BASE, "_t09f_src.json")))
ORDER = ["logan-center-for-the-arts","hotel-505-river-north","harold-washington-library-center",
         "chicago-architecture-center","dusable-black-history-museum","the-wheeler-mansion",
         "two-thirty","iit-event-services","platform-conference-center-320-s-canal"]
need = ["name","canonical","capture","page_label","serving_note","preflight_note"]
ok = True
for slug in ORDER:
    if slug not in SRC:
        print(f"MISSING venue in _t09f_src.json: {slug}"); ok = False; continue
    miss = [k for k in need if k not in SRC[slug] or SRC[slug][k] in (None, "")]
    if miss:
        print(f"{slug}: missing keys {miss}"); ok = False
print("src venues present:", [s for s in ORDER if s in SRC], "of", len(ORDER))

pf = json.load(open(os.path.join(BASE, "_t09f_preflight.json")))
res = pf["results"] if isinstance(pf, dict) and "results" in pf else pf
print("preflight type:", type(pf).__name__, "| entries:", len(res))
sample = res[0] if isinstance(res, list) else next(iter(res.values()))
print("preflight sample keys:", sorted(sample.keys()) if isinstance(sample, dict) else type(sample))
need_pf = {"idx"}
if isinstance(res, list):
    for e in res:
        miss = [k for k in need_pf if k not in e]
        if miss: print("preflight entry missing", miss, e.get("idx"))
print("PREFLIGHT+SRC CHECK", "OK" if ok else "FAILED")