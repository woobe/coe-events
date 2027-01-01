#!/usr/bin/env python3
"""T09f provdig 7: Logan — find section title fields in the Squarespace JSON
near each image's assetUrl occurrence. Wide-window scan for title/text keys."""
import json, os, re, html as htmlmod

BASE = os.path.dirname(os.path.abspath(__file__))
t9 = json.load(open(os.path.join(BASE, "_t09_candidates.json")))
c79 = next(x for x in t9 if x["idx"] == 79)
doc = open(os.path.join(BASE, c79["record_capture"]), encoding="utf-8", errors="replace").read()

for idx in range(78, 85):
    c = next(x for x in t9 if x["idx"] == idx)
    fn = htmlmod.unescape(c["url"].split("?")[0].split("/")[-1])
    positions = [m.start() for m in re.finditer(re.escape(fn), doc)]
    print(f"\n=== idx={idx} {fn[:55]} occ={len(positions)} ===")
    for pos in positions[:2]:
        win = doc[max(0, pos - 9000):pos + 2000]
        win_u = win.replace("&quot;", '"').replace("&amp;", "&").replace("&#39;", "'")
        # title-ish JSON fields
        fields = re.findall(r'"(?:title|sectionTitle|headerTitle|heading|name|text|caption|subtitle)"\s*:\s*"([^"]{2,140})"', win_u)
        # filter obvious junk
        fields = [f for f in fields if not f.startswith("http") and "squarespace" not in f.lower()]
        print(f"  pos={pos} title_fields_in_9k_window={fields[-8:]}")
        # also look for the nearest preceding 'section' boundary marker
        sec_marks = [(m.start(), m.group(0)[:80]) for m in re.finditer(r'"(?:systemUrl|sectionId|id)"\s*:\s*"[^"]{4,60}"', win_u)]
        if idx == 79:
            print("  --- sample window tail (last 1200 chars before assetUrl) ---")
            tail = win_u[-1300:]
            print(tail)