#!/usr/bin/env python3
"""T14: TEC Dubai venues only + UNBOX/ParkRegis verification."""
import re, os, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'

def plain(rel, area='discovery'):
    base = 'captures/discovery' if area == 'discovery' else 'captures/venues'
    data = open(os.path.join(ROOT, base, rel), encoding='utf-8', errors='replace').read()
    txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', txt)).split())

p = plain('tec-event-space-dubai.html')
print("=== TEC: text around 'Dubai' venue mentions ===")
for m in re.finditer(r'One Central|One Za|Za’abeel|Za\'abeel', p):
    frag = p[max(0, m.start()-450):m.end()+250]
    frag = ' '.join(frag.split())
    if 'Max capacity' in frag or 'seated' in frag:
        print("  ...", frag[-560:])
        print("  ---")

print("\n=== TEC Dubai phone/amenities ===")
for m in re.finditer(r'\+971[ 0-9]{8,13}', p):
    print("  PHONE:", m.group(0))

print("\n=== UNBOX ===")
p = plain('unbox-meeting-spaces.html')
m = re.search(r'Book meeting rooms.{0,130}', p)
print("  meta:", ' '.join(m.group(0).split())[:160] if m else "NOT FOUND")
for pat in [r'[Ll]ecture [Rr]oom.{0,120}', r'[Bb]oardown.{0,80}', r'by the hour.{0,60}']:
    m = re.search(pat, p)
    print("  *", ' '.join(m.group(0).split())[:150] if m else f"NOT FOUND: {pat}")
p2 = plain('unbox-home.html')
for pat in [r'Dubai: Bay Square.{0,70}', r'\+971[\s0-9]{9,13}', r'WhatsApp.{0,40}']:
    m = re.search(pat, p2)
    print("  home *", ' '.join(m.group(0).split())[:110] if m else f"NOT FOUND: {pat}")

print("\n=== PARK REGIS ===")
p = plain('park-regis-meetings.html')
m = re.search(r'4 individual conference rooms.{0,170}', p)
print("  ", ' '.join(m.group(0).split())[:230] if m else "NOT FOUND")
for pat in [r"streetAddress[^,]{0,70}", r'[Ff]ree Wi-?[Ff]i.{0,60}', r'audio[ -]?visual.{0,60}', r'alcohol|wine|bar', r'AED[^a-zA-Z]{0,20}[0-9,]{3,}']:
    m = re.search(pat, p)
    print("  *", ' '.join(m.group(0).split())[:130] if m else f"NOT FOUND: {pat}")