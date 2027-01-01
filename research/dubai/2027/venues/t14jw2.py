#!/usr/bin/env python3
"""T14: JW Marriott — setup-table rows for 50-pax rooms, Wi-Fi evidence, booking route."""
import re, os, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
data = open(os.path.join(ROOT, 'captures/venues/jw-marriott-marquis-dubai/events.html'),
             encoding='utf-8', errors='replace').read()
txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
plain = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', txt)).split())

# setup table rows: find 'Marquis Lounge', 'Majlis', 'Al Safa', 'Salon 8' contexts with numbers
for room in ['Marquis Lounge', 'Majlis 1', 'Majlis 2', 'Majlis 3', 'Al Safa 1 & 2', 'Salon 8A', 'Salon 7']:
    for m in re.finditer(re.escape(room) + r'[^A-Za-z]{0,3}?\s', plain):
        frag = plain[m.start():m.start()+320]
        if re.search(r'\d', frag):
            print(f"== {room}: {frag[:300]}")
            break

print("\n== WIFI/INTERNET:")
for m in re.finditer(r'[^.]*(?:Wi-?Fi|high-speed internet|wireless)[^.]*\.', plain, re.I):
    print("   *", m.group(0).strip()[:220])

print("\n== BOOKING/RFP:")
for m in re.finditer(r'[^.]*(?:event-profile\.mi|Request for Proposal|rfp|Submit RFP|Plan an Event)[^.]*', plain, re.I):
    print("   *", m.group(0).strip()[:200])
    if m.start() > 0 and len(plain) > 0:
        pass