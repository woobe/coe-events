#!/usr/bin/env python3
"""Source-page URLs for my 3 venues + alt text availability + curl re-check of all 30 URLs."""
import json, os, re, subprocess, datetime

base = os.path.dirname(os.path.abspath(__file__))

# 1) source page URLs from capture HTML (title + canonical + og:url)
sources = {
    'rookery': 'captures/discovery/rookery-private-events.html',
    'uic': 'captures/discovery/uic-meetings-conferences.html',
    'aloft_vendry': 'captures/discovery/aloft-dearborn-room.html',
    'aloft_marriott': 'captures/venues/aloft-chicago-downtown-river-north/aloft-marriott-events.html',
}
print('=== SOURCE PAGE METADATA ===')
for name, rel in sources.items():
    p = os.path.join(base, rel)
    if not os.path.exists(p):
        print(name, ': MISSING', rel)
        continue
    html = open(p, encoding='utf-8', errors='replace').read(200000)
    title = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
    canon = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)', html, re.I)
    ogu = re.search(r'property=["\']og:url["\'][^>]+content=["\']([^"\']+)', html, re.I)
    ogim = re.search(r'property=["\']og:image["\'][^>]+content=["\']([^"\']+)', html, re.I)
    print(f'--- {name} ({rel})')
    print('   title:', (title.group(1).strip()[:150] if title else None))
    print('   canonical:', canon.group(1) if canon else None)
    print('   og:url:', ogu.group(1) if ogu else None)
    print('   og:image:', (ogu and ogim and ogim.group(1)[:120]))

# does the aloft marriott capture reference CHICC assets / vendry image?
print('\n=== CHICC / vendry refs in aloft captures ===')
for rel in (sources['aloft_marriott'], sources['aloft_vendry']):
    p = os.path.join(base, rel)
    if os.path.exists(p):
        html = open(p, encoding='utf-8', errors='replace').read()
        chicc = len(re.findall(r'CHICC', html))
        vend = len(re.findall(r'thevendry', html))
        print(rel, '| CHICC refs:', chicc, '| thevendry refs:', vend)
        for m in re.finditer(r'(https?://[^"\'\s<>]*(?:CHICC|thevendry)[^"\'\s<>]*)', html):
            print('   ', m.group(1)[:160])

# 2) alt text in _t09_decode.json?
print('\n=== _t09_decode.json alt text for my idx ===')
dec = json.load(open(os.path.join(base, '_t09_decode.json')))
print('decode top type:', type(dec).__name__, '| keys/len:', (list(dec.keys())[:6] if isinstance(dec, dict) else len(dec)))
MYIDX = {6,7,8,9,10,11,112,113,114,115,116,117,118,119,120,121,122,123,132,133,134,135,136,137,138,139,140,141,142,143}
def find_alt(o, path=''):
    if isinstance(o, dict):
        if 'alt' in o and any(str(o.get(k)) == str(i) for k in ('idx','index') for i in [o.get('idx')]):
            pass
        for k, v in o.items():
            find_alt(v, path + '/' + str(k))
    elif isinstance(o, list):
        for i, it in enumerate(o):
            find_alt(it, path + f'[{i}]')
# simpler: scan for dicts containing idx in MYIDX
hits = []
def scan(o):
    if isinstance(o, dict):
        if o.get('idx') in MYIDX:
            hits.append(o)
        for v in o.values():
            scan(v)
    elif isinstance(o, list):
        for it in o:
            scan(it)
scan(dec)
print('decode items matching my idx:', len(hits))
for h in hits[:4]:
    print(json.dumps(h, ensure_ascii=False)[:400])
