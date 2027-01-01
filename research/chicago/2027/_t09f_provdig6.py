#!/usr/bin/env python3
"""T09f provdig 6: Logan — interleave image occurrences with section headings.
Classify each occurrence (script-JSON vs rendered HTML) and map each image
to its nearest preceding rendered heading."""
import json, os, re, html as htmlmod

BASE = os.path.dirname(os.path.abspath(__file__))
t9 = json.load(open(os.path.join(BASE, "_t09_candidates.json")))
c79 = next(x for x in t9 if x["idx"] == 79)
doc = open(os.path.join(BASE, c79["record_capture"]), encoding="utf-8", errors="replace").read()

# script tag spans
scripts = [(m.start(), m.end()) for m in re.finditer(r'<script[^>]*>.*?</script>', doc, re.S)]
def in_script(pos):
    return any(s <= pos <= e for s, e in scripts)

# rendered headings (outside scripts)
heads = []
for m in re.finditer(r'<h([1-4])[^>]*>(.*?)</h\1>', doc, re.S):
    if in_script(m.start()):
        continue
    txt = htmlmod.unescape(re.sub(r'<[^>]+>', '', m.group(2)))
    txt = re.sub(r'\s+', ' ', txt).strip()
    if txt:
        heads.append((m.start(), txt))

print("rendered headings:", len(heads))
for p, t in heads:
    print(f"  {p:>9} {t[:80]}")

print()
for idx in range(78, 85):
    c = next(x for x in t9 if x["idx"] == idx)
    fn = htmlmod.unescape(c["url"].split("?")[0].split("/")[-1]).replace("+", "%2B")
    positions = [m.start() for m in re.finditer(re.escape(fn[:45]), doc)]
    kinds = [("SCRIPT" if in_script(p) else "HTML") for p in positions]
    html_pos = [p for p, k in zip(positions, kinds) if k == "HTML"]
    nearest = None
    if html_pos:
        prev = [h for h in heads if h[0] < html_pos[0]]
        if prev:
            nearest = prev[-1][1]
    print(f"idx={idx} {fn[:52]:52s} occ={len(positions)} kinds={kinds} nearest_heading_before_first_html={nearest}")