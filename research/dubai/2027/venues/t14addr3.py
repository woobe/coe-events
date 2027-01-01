#!/usr/bin/env python3
"""T14: keyword pass over Address trio captures — capacity numbers, alcohol, AV, wifi, transit, hours."""
import re, os, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
PATS = {
    'CAP': r'(seating|standing|delegates|guests|pax|capacity)[^.<"]{0,60}?\d|\d[^.<"]{0,40}(seating|delegates|guests)',
    'ALC': r'alcohol|liquor|wine list|champagne|bar service|licensed',
    'AV': r'audio-visual|audio visual|projector|screen|LED|microphone|sound system|AV equipment|wi-?fi|internet',
    'TRANSIT': r'metro|station|tram|parking|taxi|shuttle|directions',
    'HOURS': r'opening hours|24 hours|24/7|check-in time|reception',
}
for rel in ['address-downtown/events.html', 'address-sky-view/events.html', 'palace-downtown/events.html']:
    data = open(os.path.join(ROOT, 'captures/venues', rel), encoding='utf-8', errors='replace').read()
    # strip scripts/styles, unescape RSC
    txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
    txt = html.unescape(txt)
    txt = txt.replace('\\"', '"').replace('\\n', ' ')
    plain = ' '.join(re.sub(r'<[^>]+>', ' ', txt).split())
    print(f"\n########## {rel} ({len(plain)} chars plain) ##########")
    for name, pat in PATS.items():
        hits, seen = [], set()
        for m in re.finditer(pat, plain, re.I):
            frag = plain[max(0, m.start()-90):m.end()+110]
            key = frag[:60]
            if key in seen:
                continue
            seen.add(key)
            hits.append(frag)
            if len(hits) >= 6:
                break
        print(f"--- {name}: {len(hits)} hits")
        for h in hits:
            print("   *", h[:210])