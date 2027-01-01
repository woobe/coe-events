#!/usr/bin/env python3
"""T14 fact extractor: tag-stripped text lines matching keyword groups.
Usage: python3 t14x.py <relfile-under-captures/venues> [group1 group2 ...]
Groups: addr cap price food alc av wifi transit hours contact all
"""
import re, sys, html, os

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
GROUPS = {
    'addr':    r'address|street|road|building|floor|suite|P\.?O\.? Box|al quoz|downtown|business bay|difc|sheikh zayed|jumeira|alserkal|warehouse city|goshi',
    'cap':     r'\b\d[\d,\.]*\s*(pax|guests?|seats?|people|delegates|persons?|attendees?|theatre|standing|sqm|sq ?m\b|sq ft|square)|capacity|seating|theatre style|cocktail|classroom|banquet|up to \d',
    'price':   r'AED|USD|\$|price|rate|from \d|per hour|hourly|package|quote',
    'food':    r'catering|cater|food|beverage|\bF&B\b|coffee break|tea|outside (caterer|food)|in-house (catering|kitchen)|halal|vegetarian',
    'alc':     r'alcohol|beer|wine|spirit|licence|license|bar\b|drinks',
    'av':      r'\bscreen\b|projector|projection|\bLED\b|video wall|audio|sound system|microphone|\bAV\b|recording|streaming|livestream|video conferenc|hybrid',
    'wifi':    r'\bwi-?fi\b|internet',
    'transit': r'metro|station|tram|monorail|parking|taxi|bus\b|walk',
    'hours':   r'opening hours|open 24|24[- ]hour|access|hours|until|midnight|checkout|check-in',
    'contact': r'@\w|tel:|phone|\+971|book|enquir|inquir|contact',
}

def main():
    path = os.path.join(ROOT, 'captures/venues', sys.argv[1])
    groups = sys.argv[2:] or ['all']
    data = open(path, encoding='utf-8', errors='replace').read()
    # drop script/style blocks
    data = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
    text = re.sub(r'<[^>]+>', '\n', data)
    text = html.unescape(text)
    lines = []
    seen = set()
    for raw in text.splitlines():
        ln = ' '.join(raw.split())
        if len(ln) < 4 or ln in seen:
            continue
        seen.add(ln)
        lines.append(ln)
    pats = [GROUPS[g] for g in groups if g in GROUPS] or [GROUPS['all']]
    if 'all' in groups:
        pats = list(GROUPS.values())
    out = 0
    for ln in lines:
        for p in pats:
            if re.search(p, ln, re.I):
                print(ln[:240])
                out += 1
                break
        if out >= int(os.environ.get('XCAP', '70')):
            print(f'... capped at {out} lines')
            break
    print(f'-- {sys.argv[1]}: {out} matched lines')

if __name__ == '__main__':
    main()