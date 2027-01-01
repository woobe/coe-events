#!/usr/bin/env python3
"""T14: geo batch for the remaining 8 leads."""
import json, os, subprocess, time, urllib.parse

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
UA = 'coe-events-research/1.0 (venue geo verification)'
LAST = [0.0]

QUERIES = [
    ('etihad-museum', 'Etihad Museum, Dubai'),
    ('the-executive-centre-dubai', 'One Central, Dubai World Trade Centre, Sheikh Zayed Road'),
    ('dwtc-meeting-rooms', 'Dubai World Trade Centre, Sheikh Zayed Road, Dubai'),
    ('unbox-community-bay-square', 'Bay Square, Business Bay, Dubai'),
    ('renaissance-business-bay', 'Renaissance Business Bay Hotel, Al Abraj Street, Dubai'),
    ('park-regis-business-bay', "Park Regis Business Bay, Al A'amal Street, Dubai"),
    ('anantara-downtown-dubai', 'Anantara Downtown Dubai Hotel'),
    ('delano-dubai', 'Delano Dubai hotel'),
]
for slug, q in QUERIES:
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': q, 'format': 'json', 'limit': '5'})
    time.sleep(max(0.0, 1.1 - (time.time() - LAST[0])))
    LAST[0] = time.time()
    r = subprocess.run(['curl', '-sS', '-A', UA, '--max-time', '30', url], capture_output=True, text=True)
    out = f'{ROOT}/captures/geo/{slug}-nominatim.json'
    with open(out, 'w') as f:
        f.write(r.stdout)
    try:
        data = json.loads(r.stdout)
    except Exception:
        print(f"{slug}: PARSE_FAIL")
        continue
    if not data:
        print(f"{slug}: NO_HITS")
        continue
    top = data[0]
    print(f"{slug}: HIT {top.get('lat')},{top.get('lon')} | {top.get('name')} | {top.get('display_name','')[:100]} | type={top.get('type')}")
    if len(data) > 1:
        for d in data[1:3]:
            print(f"    alt: {d.get('lat')},{d.get('lon')} | {d.get('name')} | {d.get('display_name','')[:80]}")