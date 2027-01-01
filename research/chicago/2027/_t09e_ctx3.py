#!/usr/bin/env python3
"""T09e: source-page URLs, alts, mart page context, view-kind vocab."""
import json, re

def meta(path):
    html = open(path, encoding="utf-8", errors="replace").read()
    out = {}
    for prop in ('property="og:url"', 'name="canonical"', 'rel="canonical"'):
        m = re.search(re.escape(prop) + r'[^>]*(?:content="([^"]*)"|href="([^"]*)")', html)
        if m:
            out[prop.split('"')[1]] = m.group(1) or m.group(2)
    m = re.search(r'<title[^>]*>(.{0,120}?)</title>', html, re.S)
    out["title"] = m.group(1).strip() if m else None
    return out

for p in ["captures/discovery/cultural-center-vendry.html",
          "captures/discovery/mhub-host-an-event.html",
          "captures/venues/pianoforte-chicago/pianoforte-tagvenue.html",
          "captures/discovery/wndr-choosechicago.html",
          "captures/discovery/worklife-meetings-mart.html"]:
    print(p, "->", json.dumps(meta(p), ensure_ascii=False))

# pianoforte's own tagvenue venue id
html = open("captures/venues/pianoforte-chicago/pianoforte-tagvenue.html", encoding="utf-8", errors="replace").read()
m = re.findall(r'/us/venues/chicago/\d+/[a-z0-9-]*piano[a-z0-9-]*', html)
print("pianoforte venue urls:", sorted(set(m))[:5])
m2 = re.findall(r'"@type":\s*"EventVenue"[^}]{0,400}', html)
for x in m2[:1]:
    print("EventVenue jsonld:", x[:300])

# mart page context for 155/156
mart = open("captures/discovery/worklife-meetings-mart.html", encoding="utf-8", errors="replace").read()
print("\nMART len", len(mart))
for pat in ["Marshalls-Landing", "Food-Hall", "Founders-Room"]:
    hits = [mm.start() for mm in re.finditer(re.escape(pat), mart)]
    print("--- %r hits: %d" % (pat, len(hits)))
    for h in hits[:2]:
        print("   ...%s..." % mart[max(0, h - 300):h + 120].replace("\n", " "))

# mhub alts from candidates file
cands = json.load(open("_t09_candidates.json"))
print("\nMHUB ALTS:")
for r in cands:
    if r.get("venue_slug") == "mhub":
        ek = r.get("extra_keys") or {}
        print(r["idx"], "|", json.dumps(ek, ensure_ascii=False)[:200])
print("\nWND ALTS:")
for r in cands:
    if r.get("venue_slug") == "wndr-museum":
        print(r["idx"], "|", json.dumps(r.get("extra_keys"), ensure_ascii=False)[:160])
print("\nPIANO ALTS:")
for r in cands:
    if r.get("venue_slug") == "pianoforte-chicago":
        print(r["idx"], "|", json.dumps(r.get("extra_keys"), ensure_ascii=False)[:160])
