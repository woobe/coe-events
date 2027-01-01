#!/usr/bin/env python3
"""T14: cleaned ordered text of Address trio event pages (svg noise stripped)."""
import re, os, html, sys

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
rel = sys.argv[1]
data = open(os.path.join(ROOT, 'captures/venues', rel), encoding='utf-8', errors='replace').read()
txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
txt = html.unescape(txt).replace('\\"', '"')
# drop svg elements and class attrs
txt = re.sub(r'<svg\b.*?</svg>', ' ', txt, flags=re.S)
txt = re.sub(r'\sclass="[^"]*"', ' ', txt)
plain = re.sub(r'<[^>]+>', '\n', txt)
lines, seen = [], set()
for raw in plain.splitlines():
    ln = ' '.join(raw.split())
    if len(ln) < 4 or ln in seen:
        continue
    seen.add(ln)
    lines.append(ln)
for i, l in enumerate(lines):
    print(f"[{i}] {l[:200]}")