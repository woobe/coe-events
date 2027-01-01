#!/usr/bin/env python3
"""T09f provdig 3: exact <img> tag for two-thirty idx 128 + how earlier
parts recorded URLs containing &amp;."""
import json, os, re, html

BASE = os.path.dirname(os.path.abspath(__file__))
t9 = json.load(open(os.path.join(BASE, "_t09_candidates.json")))
c = next(x for x in t9 if x["idx"] == 128)
cap = os.path.join(BASE, c["record_capture"])
doc = open(cap, encoding="utf-8", errors="replace").read()
target = html.unescape(c["url"])
print("target url:", target)
pos = doc.find(target)
print("pos:", pos)
# find the enclosing <img ...> tag
tag_start = doc.rfind("<img", 0, pos)
tag_end = doc.find(">", pos)
print("--- IMG TAG ---")
print(doc[tag_start:tag_end+1])
print("--- 600 chars AFTER tag ---")
after = doc[tag_end+1:tag_end+700]
after = re.sub(r'<script[^>]*>.*?</script>', '[SCRIPT]', after, flags=re.S)
print(after)
print("--- 600 chars BEFORE tag ---")
before = doc[max(0, tag_start-600):tag_start]
before = re.sub(r'<script[^>]*>.*?</script>', '[SCRIPT]', before, flags=re.S)
print(before)

print()
print("=== &amp; URL precedent in part1-4 ===")
for part in ("photo-verdicts.part1.json", "photo-verdicts.part2.json", "photo-verdicts.part3.json", "photo-verdicts.part4.json"):
    d = json.load(open(os.path.join(BASE, part)))
    n = 0
    for vname, v in d.items():
        for rec in v["allowed"] + v["excluded"]:
            u = rec.get("url", "")
            if "&amp;" in u:
                n += 1
                if n <= 2:
                    print(f"{part} {vname} idx={rec.get('idx')}: url has &amp; -> {u[:120]}")
                    print(f"   url_effective: {str(rec.get('url_effective'))[:120]}")
    print(f"{part}: {n} records with &amp; in url")