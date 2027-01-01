#!/usr/bin/env python3
"""T09e: wndr-choosechicago.html context for batch assets 144-153."""
import re

html = open("captures/discovery/wndr-choosechicago.html", encoding="utf-8", errors="replace").read()
print("len", len(html))
pats = ["IMG_1855", "IMG_1168", "IMG_1555", "IMG_1864",
        "bean-night", "cta-newsletter", "chvg26-enews", "american-airlines",
        "united-airlines-750x159", "FOR-DIGITAL-Southwest"]
for p in pats:
    hits = [m.start() for m in re.finditer(re.escape(p), html)]
    print("--- %r hits: %d" % (p, len(hits)))
    for h in hits[:2]:
        s = html[max(0, h - 320):h + 140].replace("\n", " ")
        print("   ...%s..." % s)
    print()
