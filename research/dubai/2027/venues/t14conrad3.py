#!/usr/bin/env python3
"""T14: Conrad — Cvent FAQ answers (alcohol/catering/outdoor/AV) + Wix AED context."""
import re, os, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
data = open(os.path.join(ROOT, 'captures/venues/conrad-dubai/cvent-venue.html'),
             encoding='utf-8', errors='replace').read()

# Cvent FAQ: questionId/answer pairs
print("=== CVENT FAQ ===")
for m in re.finditer(r'\{\\"questionId\\":(\d+),\\"answer\\":\\"(.*?)\\"\}', data):
    qid, ans = m.group(1), m.group(2)
    if re.search(r'alcohol|cater|outdoor|A/V|audio|parking|wifi|wi-fi|access|hours|smoking|service charge|vendor', ans, re.I):
        print(f"Q{qid}: {ans[:260]}")

# question texts nearby
plain = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', data)).split())
for pat in [r'[^?]*alcohol[^?]*\?', r'[^?]*catering[^?]*\?', r'[^?]*A/V[^?]*\?', r'[^?]*outdoor[^?]*\?']:
    for m in re.finditer(pat, plain, re.I):
        print("QTEXT:", ' '.join(m.group(0).split())[:160])
        break

print("\n=== WIX AED context ===")
wix = open(os.path.join(ROOT, 'captures/venues/conrad-dubai/conraddubaihotel-mice.html'),
           encoding='utf-8', errors='replace').read()
i = wix.find('AED')
while i != -1:
    frag = re.sub(r'<[^>]+>', ' ', wix[max(0, i-250):i+250])
    frag = ' '.join(html.unescape(frag).split())
    if len(frag) > 30:
        print("AED CTX:", frag[:400])
        break
    i = wix.find('AED', i+1)