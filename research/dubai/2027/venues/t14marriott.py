#!/usr/bin/env python3
"""T14: parse Marriott-style JSON-LD (Hotel containsPlace MeetingRooms) + keyword pass.
Usage: python3 t14marriott.py <relpath-under-captures-venues>
"""
import re, sys, os, json, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
rel = sys.argv[1]
data = open(os.path.join(ROOT, 'captures/venues', rel), encoding='utf-8', errors='replace').read()

for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', data, re.S | re.I):
    try:
        obj = json.loads(m.group(1))
    except Exception:
        continue
    t = obj.get('@type') if isinstance(obj, dict) else None
    if t == 'Hotel':
        addr = obj.get('address') or {}
        if isinstance(addr, list):
            addr = addr[0]
        print("HOTEL:", obj.get('name'))
        print("  streetAddress:", addr.get('streetAddress'))
        print("  addressLocality:", addr.get('addressLocality'), "| postal:", addr.get('postalCode'), "| country:", addr.get('addressCountry'))
        tel = obj.get('telephone') or obj.get('contactPoint')
        print("  telephone/contact:", json.dumps(tel)[:200])
        for pv in obj.get('containsPlace', []):
            fs = pv.get('floorSize') or {}
            print(f"  ROOM {pv.get('name')}: cap={pv.get('maximumAttendeeCapacity')} size={fs.get('value')}{fs.get('unitCode')}")
    elif isinstance(obj, dict) and obj.get('@type') == 'FAQPage':
        for q in obj.get('mainEntity', [])[:40]:
            print("FAQ:", q.get('name', '')[:90], "::", (q.get('acceptedAnswer') or {}).get('text', '')[:150])

# keyword pass on plain text
txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
plain = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', txt)).split())
print("\nKEYWORD PASS:")
for name, pat in [
    ('ALC', r'[^.]*(?:alcohol|liquor|wine|champagne|licensed?)\s[^.]*\.'),
    ('AV', r'[^.]*(?:audio-visual|audio visual|projector|screen|LED|wi-?fi|internet)[^.]*\.'),
    ('CAT', r'[^.]*(?:catering|cater|banquet| culinary)[^.]*\.'),
    ('TRANSIT', r'[^.]*(?:metro|station|shuttle|parking|taxi|airport)[^.]*\.'),
    ('PRICE', r'[^.]*(?:AED|price|rate|package|from \d)[^.]*\.'),
]:
    seen = set()
    print(f"--- {name}")
    for m in re.finditer(pat, plain, re.I):
        frag = m.group(0).strip()
        if len(frag) < 30 or frag[:50] in seen:
            continue
        seen.add(frag[:50])
        print("   *", frag[:240])
        if len(seen) >= 6:
            break