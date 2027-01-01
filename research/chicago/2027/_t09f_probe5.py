#!/usr/bin/env python3
"""T09f probe 5: view_kind vocabulary in Munich verdicts + parts 1-4;
low_quality exclusion precedent; Munich meta shape."""
import json, os
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(BASE, "..", "..", ".."))

mun = json.load(open(os.path.join(REPO, "research", "munich", "2027", "photo-verdicts.json")))
print("=== MUNICH TOP KEYS ===", list(mun.keys()))
print("meta:", json.dumps(mun.get("meta", {}), ensure_ascii=False)[:400])
vk = Counter()
for a in mun.get("allowlist", []):
    vk[a.get("view_kind")] += 1
print("MUNICH allowlist view_kinds:", dict(vk))
wk = Counter()
for w in mun.get("withheld", []):
    wk[w.get("reason")] += 1
print("MUNICH withheld reasons:", dict(wk))
# sample one allowed + one withheld full record
print("SAMPLE ALLOWED:", json.dumps(mun["allowlist"][0], ensure_ascii=False)[:500])
if mun.get("withheld"):
    print("SAMPLE WITHHELD:", json.dumps(mun["withheld"][0], ensure_ascii=False)[:400])

print()
print("=== PARTS 1-4 view_kinds + reasons ===")
for part in ("photo-verdicts.part1.json", "photo-verdicts.part2.json", "photo-verdicts.part3.json", "photo-verdicts.part4.json"):
    d = json.load(open(os.path.join(BASE, part)))
    av, ev = Counter(), Counter()
    for vname, v in d.items():
        for rec in v["allowed"]:
            av[rec.get("view_kind")] += 1
        for rec in v["excluded"]:
            ev[rec.get("reason")] += 1
    print(f"{part}: allowed view_kinds={dict(av)}")
    print(f"{'':4s}excluded reasons={dict(ev)}")

print()
print("=== low_quality / small-thumb precedent ===")
for part in ("photo-verdicts.part1.json", "photo-verdicts.part2.json", "photo-verdicts.part3.json", "photo-verdicts.part4.json"):
    d = json.load(open(os.path.join(BASE, part)))
    for vname, v in d.items():
        for rec in v["excluded"]:
            if rec.get("reason") in ("low_quality", "view_kind_mismatch"):
                print(f"{part} {vname} idx={rec.get('idx')} reason={rec['reason']}: {str(rec.get('detail'))[:180]}")