import re, html, sys, os
ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
rel = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 120
data = open(os.path.join(ROOT, 'captures/venues', rel), encoding='utf-8', errors='replace').read()
data = re.sub(r'<(script|style|noscript)\b.*?</\1>', ' ', data, flags=re.S | re.I)
text = html.unescape(re.sub(r'<[^>]+>', '\n', data))
lines, seen = [], set()
for raw in text.splitlines():
    ln = ' '.join(raw.split())
    if len(ln) < 15 or ln in seen:
        continue
    seen.add(ln)
    lines.append(ln)
print(f'== {rel}: {len(lines)} unique text lines (showing {min(limit, len(lines))})')
for l in lines[:limit]:
    print(' ', l[:200])