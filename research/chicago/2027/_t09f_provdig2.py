#!/usr/bin/env python3
"""T09f provenance dig 2: full context for Wheeler idx 124-127 (tagvenue
carousel question) and Two Thirty idx 128. Also prints full canonical URLs."""
import json, os, re, html

BASE = os.path.dirname(os.path.abspath(__file__))
prov = json.load(open(os.path.join(BASE, "_t09f_provenance.json")))
print("=== FULL CANONICAL/OG/TITLE PER VENUE ===")
seen = set()
for e in prov:
    key = (e["venue_slug"], e.get("canonical"))
    if key in seen: continue
    seen.add(key)
    print(f"{e['venue_slug']:36s} canonical={e.get('canonical')}")
    print(f"{'':36s} og_url={e.get('og_url')}")
    print(f"{'':36s} title={str(e.get('title'))[:100]}")

t9 = json.load(open(os.path.join(BASE, "_t09_candidates.json")))
by_idx = {c["idx"]: c for c in t9}

def dig(idx, win_before=2500, win_after=1500):
    c = by_idx[idx]
    cap = os.path.join(BASE, c["record_capture"])
    doc = open(cap, encoding="utf-8", errors="replace").read()
    target = html.unescape(c["url"])
    pos = doc.find(target)
    if pos < 0:
        pos = doc.find(target.split("?")[0])
    print(f"\n{'='*80}\nidx={idx} {c['venue_slug']} pos={pos}\n{'='*80}")
    start, end = max(0, pos - win_before), min(len(doc), pos + win_after)
    ctx = doc[start:end]
    ctx = re.sub(r'<script[^>]*>.*?</script>', '[SCRIPT]', ctx, flags=re.S)
    # collapse whitespace runs outside tags for readability but keep tags
    print(ctx)

for idx in (124, 125, 126, 127, 128):
    dig(idx)