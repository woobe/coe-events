#!/usr/bin/env python3
"""T14: extract embedded JSON text blobs from a captured page and search them.
Usage: python3 t14json.py <relpath-under-captures> <regex> [maxhits]
Unescapes \\n \\\" \\uXXXX inside script/JSON blobs, then regex-searches the result.
"""
import re, sys, os, json, codecs

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
rel = sys.argv[1]
pat = re.compile(sys.argv[2], re.I)
maxhits = int(sys.argv[3]) if len(sys.argv) > 3 else 20

area, _, rel2 = rel.partition('/')
base = 'captures/venues' if area == 'venues' else 'captures/discovery'
data = open(os.path.join(ROOT, base, rel2), encoding='utf-8', errors='replace').read()

# collect all <script> bodies + any long attribute strings
blobs = re.findall(r'<script\b[^>]*>(.*?)</script>', data, re.S | re.I)
text = '\n'.join(blobs)
# also strip tags from whole doc as fallback text
full = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', ' ', data, flags=re.S | re.I)

out = []
for b in blobs:
    b2 = b.strip()
    if not b2:
        continue
    # try JSON parse of whole blob
    try:
        obj = json.loads(b2)
        out.append(json.dumps(obj, ensure_ascii=False))
        continue
    except Exception:
        pass
    # unescape common sequences
    try:
        b3 = codecs.decode(b2, 'unicode_escape')
    except Exception:
        b3 = b2.replace('\\n', '\n').replace('\\"', '"').replace("\\'", "'")
    out.append(b3)

hay = '\n'.join(out) if out else full
hay = re.sub(r'\s+', ' ', hay)
hits = 0
seen = set()
for m in pat.finditer(hay):
    frag = hay[max(0, m.start() - 150):m.end() + 250]
    key = frag[:80]
    if key in seen:
        continue
    seen.add(key)
    print(f"[{m.start()}] ...{frag}...")
    print('---')
    hits += 1
    if hits >= maxhits:
        break
if hits == 0:
    print('(no hits)')