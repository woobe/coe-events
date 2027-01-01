#!/usr/bin/env python3
"""T14: Etihad wayback rate rows + Cvent address; TEC venue blocks; UNBOX/ParkRegis string verification."""
import re, os, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'

def plain(rel, area='discovery'):
    base = 'captures/discovery' if area == 'discovery' else 'captures/venues'
    data = open(os.path.join(ROOT, base, rel), encoding='utf-8', errors='replace').read()
    txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', txt)).split())

print("=== ETIHAD WAYBACK rate rows ===")
p = plain('etihad-wayback.html')
for room in ['Classrooms 1 and 2', 'Auditorium', 'Multipurpose hall', 'Flagpole', 'Outside Area']:
    for m in re.finditer(re.escape(room) + r'[^|]{0,200}', p):
        frag = ' '.join(m.group(0).split())
        if 'AED' in frag or 'PAX' in frag or 'sq' in frag:
            print(f"  {frag[:220]}")
            break
print("\n=== ETIHAD CVENT address ===")
p = plain('etihad-cvent.html')
for m in re.finditer(r'[^.]*(?:Jumeira St|2nd December|Standing capacity|Seating capacity|sq\. ft)[^.]*', p, re.I):
    print("  ", ' '.join(m.group(0).split())[:180])

print("\n=== TEC venue blocks ===")
p = plain('tec-event-space-dubai.html')
for m in re.finditer(r'Max capacity: \d+ seated, \d+ standing', p):
    frag = p[max(0, m.start()-300):m.end()+200]
    # find venue name preceding
    print("  ...", ' '.join(frag.split())[-380:])
    print("  ---")

print("\n=== UNBOX meta ===")
p = plain('unbox-meeting-spaces.html')
m = re.search(r'Book meeting rooms[^"]{0,120}', p)
print("  ", m.group(0)[:150] if m else "NOT FOUND")
p2 = plain('unbox-home.html', 'discovery')
for pat in [r'Dubai: Bay Square[^"]{0,60}', r'\+971 4 871 6700', r'WhatsApp[^0-9]{0,10}56 401 4260']:
    m = re.search(pat, p2)
    print("  ", ' '.join(m.group(0).split())[:100] if m else f"NOT FOUND: {pat}")

print("\n=== PARK REGIS ===")
p = plain('park-regis-meetings.html')
m = re.search(r'4 individual conference rooms[^.]{0,160}', p)
print("  ", ' '.join(m.group(0).split())[:220] if m else "NOT FOUND")
m = re.search(r"streetAddress[^,]{0,60}", p)
print("  ", m.group(0)[:100] if m else "streetAddress NOT FOUND")