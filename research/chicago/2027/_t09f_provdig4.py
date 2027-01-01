#!/usr/bin/env python3
"""T09f provdig 4: deep context for images embedded in JSON/preload blocks.
- logan: dump unescaped JSON context around each assetUrl (title/text fields)
- hotel-505 + dusable: find ALL occurrences of each asset id; dump <img> tag
  alts and nearby room-name text for the non-preload occurrences."""
import json, os, re, html as htmlmod

BASE = os.path.dirname(os.path.abspath(__file__))
t9 = json.load(open(os.path.join(BASE, "_t09_candidates.json")))

def load(slug_or_idx):
    c = next(x for x in t9 if x["idx"] == slug_or_idx)
    cap = os.path.join(BASE, c["record_capture"])
    return c, open(cap, encoding="utf-8", errors="replace").read()

print("#" * 30, "LOGAN — JSON context around assetUrl", "#" * 30)
c, doc = load(78)
for idx in range(78, 85):
    cc = next(x for x in t9 if x["idx"] == idx)
    # asset filename is unique per image
    fn = cc["url"].split("?")[0].split("/")[-1]
    fn_un = htmlmod.unescape(fn)
    key = fn_un.replace("+", "%2B")
    positions = [m.start() for m in re.finditer(re.escape(fn_un[:40]), doc)]
    print(f"\n--- idx={idx} file={fn_un[:60]} occurrences={len(positions)}")
    for pos in positions[:3]:
        ctx = doc[max(0, pos - 1200):pos + 400]
        ctx = ctx.replace("&quot;", '"').replace("&amp;", "&").replace("&#39;", "'")
        # pull title/text-ish JSON fields near
        fields = re.findall(r'"(title|text|caption|name|heading|subtitle|description)"\s*:\s*"([^"]{0,160})"', ctx)
        print(f"   pos={pos} fields={fields}")

print()
print("#" * 30, "HOTEL-505 — all occurrences per asset", "#" * 30)
c, doc = load(60)
for idx in range(60, 66):
    cc = next(x for x in t9 if x["idx"] == idx)
    m = re.search(r'/images/([0-9a-f]{32})_large', cc["url"])
    aid = m.group(1) if m else cc["file"][:20]
    positions = [m2.start() for m2 in re.finditer(aid, doc)]
    print(f"\n--- idx={idx} asset={aid} occurrences={len(positions)}")
    for pos in positions:
        ctx = doc[max(0, pos - 300):pos + 700]
        if 'rel="preload"' in doc[max(0, pos - 200):pos]:
            kind = "PRELOAD"
        else:
            kind = "DOM"
        alts = re.findall(r'alt="([^"]{0,120})"', ctx)
        # room-name-ish text after
        after_txt = re.sub(r'<[^>]+>', ' ', doc[pos:pos + 900])
        after_txt = re.sub(r'\s+', ' ', after_txt).strip()[:160]
        print(f"   pos={pos} {kind} alts={alts[:3]} after='{after_txt}'")

print()
print("#" * 30, "DUSABLE — all occurrences per asset", "#" * 30)
c, doc = load(39)
for idx in range(39, 43):
    cc = next(x for x in t9 if x["idx"] == idx)
    m = re.search(r'/images/([0-9a-f]{32})!', cc["url"])
    aid = m.group(1) if m else cc["file"][:20]
    positions = [m2.start() for m2 in re.finditer(aid, doc)]
    print(f"\n--- idx={idx} asset={aid} occurrences={len(positions)}")
    for pos in positions:
        ctx = doc[max(0, pos - 300):pos + 700]
        kind = "PRELOAD" if 'rel="preload"' in doc[max(0, pos - 200):pos] else "DOM"
        alts = re.findall(r'alt="([^"]{0,120})"', ctx)
        after_txt = re.sub(r'<[^>]+>', ' ', doc[pos:pos + 900])
        after_txt = re.sub(r'\s+', ' ', after_txt).strip()[:160]
        print(f"   pos={pos} {kind} alts={alts[:3]} after='{after_txt}'")