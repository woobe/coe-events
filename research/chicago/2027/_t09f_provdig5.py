#!/usr/bin/env python3
"""T09f provdig 5: Logan Center page structure — all headings (space list),
plus raw JSON context around one image occurrence to find space-name fields."""
import json, os, re, html as htmlmod

BASE = os.path.dirname(os.path.abspath(__file__))
c = next(x for x in json.load(open(os.path.join(BASE, "_t09_candidates.json"))) if x["idx"] == 79)
cap = os.path.join(BASE, c["record_capture"])
doc = open(cap, encoding="utf-8", errors="replace").read()

print("=== LOGAN PAGE: headings (h1-h4) ===")
for m in re.finditer(r'<h([1-4])[^>]*>(.*?)</h\1>', doc, re.S):
    txt = re.sub(r'<[^>]+>', '', m.group(2))
    txt = htmlmod.unescape(re.sub(r'\s+', ' ', txt)).strip()
    if txt:
        print(f"h{m.group(1)}: {txt[:110]}")

print()
print("=== LOGAN PAGE: JSON-LD blocks with space names ===")
for m in re.finditer(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', doc, re.S):
    blk = m.group(1)
    names = re.findall(r'"(?:name|headline|about)"\s*:\s*"([^"]{2,120})"', blk)
    print("LD block:", names[:10])

print()
print("=== RAW context around idx79 occurrence (pos 942905) ===")
pos = 942905
ctx = doc[max(0, pos - 1600):pos + 600]
ctx = ctx.replace("&quot;", '"').replace("&amp;", "&")
print(ctx[-2200:])