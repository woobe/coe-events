#!/usr/bin/env python3
"""T14: TEC full Dubai section + UNBOX meta + ParkRegis JSON-LD address."""
import re, os, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'

data = open(os.path.join(ROOT, 'captures/discovery/tec-event-space-dubai.html'),
             encoding='utf-8', errors='replace').read()
txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
p = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', txt)).split())
i = p.find('4 venues available in Dubai')
seg = p[i:i+4200]
print("=== TEC DUBAI SECTION ===")
print(seg)

print("\n=== UNBOX raw meta description ===")
d = open(os.path.join(ROOT, 'captures/discovery/unbox-meeting-spaces.html'),
         encoding='utf-8', errors='replace').read()
for m in re.finditer(r'<meta[^>]+name="description"[^>]*>', d, re.I):
    print("  ", html.unescape(m.group(0))[:300])
for m in re.finditer(r'[Ll]ecture [Rr]oom[^<]{0,100}', d):
    print("  lecture:", ' '.join(m.group(0).split())[:140])
    break

print("\n=== PARK REGIS raw JSON-LD address ===")
d = open(os.path.join(ROOT, 'captures/discovery/park-regis-meetings.html'),
         encoding='utf-8', errors='replace').read()
for m in re.finditer(r'"streetAddress"\s*:\s*"([^"]+)"', d):
    print("  streetAddress:", m.group(1))
for m in re.finditer(r'"addressLocality"\s*:\s*"([^"]+)"', d):
    print("  addressLocality:", m.group(1))