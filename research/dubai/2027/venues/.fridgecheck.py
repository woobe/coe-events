import re, html, os, sys
ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
for rel in ['captures/venues/the-fridge-warehouse/home.html']:
    data = open(os.path.join(ROOT, rel), encoding='utf-8', errors='replace').read()
    data2 = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
    text = html.unescape(re.sub(r'<[^>]+>', '\n', data2))
    lines = [' '.join(l.split()) for l in text.splitlines()]
    lines = [l for l in lines if len(l) > 3]
    seen, out = set(), []
    for l in lines:
        if l not in seen:
            seen.add(l); out.append(l)
    print(rel, '->', len(out), 'unique text lines')
    for l in out[:40]:
        print(' ', l[:150])