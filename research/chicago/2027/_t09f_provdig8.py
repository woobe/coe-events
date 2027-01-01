#!/usr/bin/env python3
"""T09f provdig 8: HWLC Vendry listing — room card structure around each
image (room names, capacities, descriptions) + listing title/h1 context."""
import json, os, re, html as htmlmod

BASE = os.path.dirname(os.path.abspath(__file__))
t9 = json.load(open(os.path.join(BASE, "_t09_candidates.json")))
c = next(x for x in t9 if x["idx"] == 55)
doc = open(os.path.join(BASE, c["record_capture"]), encoding="utf-8", errors="replace").read()

print("=== H1/H2/H3 on the Vendry listing ===")
for m in re.finditer(r'<h([1-3])[^>]*>(.*?)</h\1>', doc, re.S):
    if m.start() > 400000:
        break
    txt = htmlmod.unescape(re.sub(r'<[^>]+>', '', m.group(2)))
    txt = re.sub(r'\s+', ' ', txt).strip()
    if txt:
        print(f"h{m.group(1)} @{m.start()}: {txt[:100]}")

print()
for idx in range(55, 60):
    cc = next(x for x in t9 if x["idx"] == idx)
    fn = htmlmod.unescape(cc["url"].split("/")[-1]).split("?")[0]
    positions = [m.start() for m in re.finditer(re.escape(fn[:40]), doc)]
    print(f"\n=== idx={idx} {fn[:55]} occ={len(positions)} ===")
    for pos in positions[:3]:
        ctx = doc[max(0, pos - 2000):pos + 1200]
        ctx = re.sub(r'<script[^>]*>.*?</script>', '', ctx, flags=re.S)
        alts = re.findall(r'alt="([^"]{0,140})"', ctx)
        # room-name-ish text after the img
        after = re.sub(r'<[^>]+>', ' ', doc[pos:pos + 1500])
        after = re.sub(r'\s+', ' ', after).strip()[:200]
        # capacity-ish numbers
        caps = re.findall(r'(\d{2,4})\s*(?:guests|people|persons|seated|standing|classroom|theater|banquet)', after, re.I)
        print(f"  pos={pos} alts={alts[:3]} caps={caps}")
        print(f"    after='{after}'")