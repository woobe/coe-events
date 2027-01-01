#!/usr/bin/env python3
"""Extract whitespace-normalised .txt derivatives of every captures/venues/*.html
(card t_ac57226c). Same to_text normalisation as the R1 _gates.py. Run from
research/doha/2027/."""
import html, os, re, sys

def to_text(raw):
    raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    raw = html.unescape(raw)
    raw = re.sub(r"[ \t\u00a0]+", " ", raw)
    raw = re.sub(r"\s+", " ", raw)
    return raw.strip()

root = "captures/venues"
n = 0
for dirpath, dirnames, filenames in os.walk(root):
    dirnames.sort()
    for fn in sorted(filenames):
        if not fn.endswith(".html"):
            continue
        p = os.path.join(dirpath, fn)
        txt = to_text(open(p, encoding="utf-8", errors="replace").read())
        out = p[:-5] + ".txt"
        open(out, "w", encoding="utf-8").write(txt)
        n += 1
        print(out, len(txt))
print("extracted:", n)