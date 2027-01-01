#!/usr/bin/env python3
"""T14: dig Sofitel sub-pages (board-rooms, ballroom, corporate-social) for facts."""
import re, os, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
for rel in ['sofitel-dubai-downtown/board-rooms.html', 'sofitel-dubai-downtown/ballroom.html',
            'sofitel-dubai-downtown/corporate-social.html']:
    data = open(os.path.join(ROOT, 'captures/venues', rel), encoding='utf-8', errors='replace').read()
    txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
    txt = html.unescape(txt)
    plain = ' '.join(re.sub(r'<[^>]+>', ' ', txt).split())
    print(f"\n########## {rel} ({len(plain)} chars) ##########")
    # find the main content between the nav and the footer — print keyword contexts
    for pat in [r'[^.]*?(?:boardroom|board room)[^.]*\.', r'[^.]*?(?:ballroom)[^.]*\.',
                r'[^.]*?(?:sqm|square metres|seated|theatre|classroom|cocktail|standing|delegates|guests)[^.]*\.',
                r'[^.]*?(?:catering|cater|alcohol|wine|bar|licence|license)[^.]*\.',
                r'[^.]*?(?:Wi-Fi|wifi|audio-visual|audio visual|screen|projector)[^.]*\.',
                r'[^.]*?(?:AED|price|rate|package|from \d)[^.]*\.']:
        seen = set()
        for m in re.finditer(pat, plain, re.I):
            frag = m.group(0).strip()
            if len(frag) < 25 or frag[:50] in seen:
                continue
            seen.add(frag[:50])
            print("  *", frag[:260])
            if len(seen) >= 8:
                break