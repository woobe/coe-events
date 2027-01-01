import re, os
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027')

def ctx(path, pat, width=110, limit=14):
    print('#####', path)
    if not os.path.exists(path):
        print('  MISSING'); return
    data = open(path, encoding='utf-8', errors='replace').read()
    data = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
    text = re.sub(r'<[^>]+>', ' ', data)
    text = re.sub(r'\s+', ' ', text)
    n = 0
    for m in re.finditer(pat, text, re.I):
        s = max(0, m.start() - width)
        print('  ...', text[s:m.end() + width].strip()[:240])
        n += 1
        if n >= limit:
            break
    if n == 0:
        print('  NO MATCH')

ctx('captures/discovery/slate-shuttrd.html', r'AED|1,?250|capacity|200 people|hour|address|Goshi', 100, 16)
ctx('captures/discovery/warehouse-four-location.html', r'address|street|road|exit|Al Quoz|Manara|map|metro', 100, 14)