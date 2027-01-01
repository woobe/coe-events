#!/usr/bin/env python3
"""T14: find the big embedded JSON in a page and print its key tree (keys + value previews)."""
import re, sys, os, json

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
rel = sys.argv[1]
area, _, rel2 = rel.partition('/')
base = 'captures/venues' if area == 'venues' else 'captures/discovery'
data = open(os.path.join(ROOT, base, rel2), encoding='utf-8', errors='replace').read()
blobs = re.findall(r'<script\b[^>]*>(.*?)</script>', data, re.S | re.I)

best = None
for b in blobs:
    b = b.strip()
    if len(b) < 500:
        continue
    # try to isolate a JSON object/array substring
    for open_ch, close_ch in [('{', '}'), ('[', ']')]:
        start = b.find(open_ch)
        if start == -1:
            continue
        depth = 0
        for i in range(start, len(b)):
            if b[i] == open_ch:
                depth += 1
            elif b[i] == close_ch:
                depth -= 1
                if depth == 0:
                    cand = b[start:i+1]
                    if best is None or len(cand) > len(best):
                        best = cand
                    break
obj = None
if best:
    try:
        obj = json.loads(best)
    except Exception as e:
        print("JSON parse failed:", e, "len:", len(best))
        sys.exit(1)

def walk(o, path='', depth=0, maxd=4):
    pad = '  ' * depth
    if depth > maxd:
        print(f"{pad}{path}: ...")
        return
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, f"{path}.{k}" if path else k, depth + 1, maxd)
    elif isinstance(o, list):
        print(f"{pad}{path}: list[{len(o)}]")
        if o and depth < maxd:
            walk(o[0], f"{path}[0]", depth + 1, maxd)
    else:
        s = json.dumps(o, ensure_ascii=False)
        print(f"{pad}{path}: {s[:110]}")

walk(obj)