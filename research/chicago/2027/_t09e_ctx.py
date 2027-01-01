#!/usr/bin/env python3
"""T09e: locate batch image assets in source HTML and print surrounding context."""
import re, sys

def ctx(path, pats, before=350, after=120, maxhits=3):
    html = open(path, encoding="utf-8", errors="replace").read()
    print("=====", path, "len", len(html))
    for p in pats:
        hits = [m.start() for m in re.finditer(re.escape(p), html)]
        print("--- pattern %r hits: %d" % (p, len(hits)))
        for h in hits[:maxhits]:
            s = html[max(0, h - before):h + after].replace("\n", " ")
            print("   ...%s..." % s)
        print()

ctx("captures/venues/pianoforte-chicago/pianoforte-tagvenue.html",
    ["fit-900-600;86033", "fit-900-600;108268", "fit-900-600;98513"])
