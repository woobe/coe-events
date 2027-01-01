#!/usr/bin/env python3
"""T14: full (untruncated) lines 88-140 of Sofitel meetings-rooms capture + link list."""
import re, os, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
data = open(os.path.join(ROOT, 'captures/venues/sofitel-dubai-downtown/meetings-rooms.html'),
             encoding='utf-8', errors='replace').read()
txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
txt = html.unescape(txt)
plain = re.sub(r'<[^>]+>', '\n', txt)
lines, seen = [], set()
for raw in plain.splitlines():
    ln = ' '.join(raw.split())
    if len(ln) < 4 or ln in seen:
        continue
    seen.add(ln)
    lines.append(ln)
for i, l in enumerate(lines):
    if 88 <= i <= 140:
        print(f"[{i}] {l}")
print("\n=== links containing meeting/ballroom/board ===")
for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>([^<]{0,60})', data, re.I):
    href, label = m.group(1), m.group(2).strip()
    if re.search(r'meeting|ballroom|board|event', href + ' ' + label, re.I):
        print(f"{href}  ::  {label}")