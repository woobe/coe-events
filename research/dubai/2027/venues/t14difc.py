#!/usr/bin/env python3
"""T14: DIFC Venues portal capture facts."""
import re, os, html
ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
for rel in ['venues/difc-venues-portal/portal.html', 'discovery/difc-venues.html',
            'discovery/difc-host-an-event.html', 'discovery/difc-host-an-event3.html']:
    p = os.path.join(ROOT, 'captures', rel)
    if not os.path.exists(p):
        print(f"== {rel}: ABSENT"); continue
    data = open(p, encoding='utf-8', errors='replace').read()
    print(f"== {rel} ({len(data)} bytes)")
    m = re.search(r'<title[^>]*>([^<]+)</title>', data, re.I)
    print("  title:", html.unescape(m.group(1)).strip()[:120] if m else None)
    m = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]+)"', data, re.I)
    print("  meta:", html.unescape(m.group(1))[:200] if m else None)
    txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
    txt = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', txt)).split())
    for pat in [r'[^.]*(?:venues\.difc\.com|DIFC Venues)[^.]{0,120}',
                r'[^.]*(?:book|enquir|contact|submit)[^.]{0,80}(?:RFP|proposal|venue)[^.]{0,60}',
                r'[^.]*(?:The Line|Gate Village|Emirates Hills|DIFC[^.]{0,40}(?:Square|Avenue|Boulevard))[^.]{0,80}']:
        for mm in list(re.finditer(pat, txt, re.I))[:2]:
            print("  *", ' '.join(mm.group(0).split())[:170])