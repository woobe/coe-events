#!/usr/bin/env python3
"""T14 photo candidate extractor: <img> tags from captured HTML -> JSON list.
Usage: python3 t14photos.py <relfile-under-captures> [--head]
Outputs JSON: [{file, url, alt, view_kind}] ; --head adds http_status via HEAD.
"""
import re, html, json, os, sys, subprocess
from urllib.parse import urljoin

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
UA = 'coe-events-research/1.0 (venue deep-dive research)'

KIND_TOKENS = [
    ('auditorium', 'auditorium'), ('theatre', 'theatre'), ('theater', 'theatre'),
    ('ballroom', 'ballroom'), ('conference', 'conference-room'), ('meeting', 'meeting-room'),
    ('boardroom', 'boardroom'), ('classroom', 'classroom'), ('lounge', 'lounge'),
    ('courtyard', 'outdoor-courtyard'), ('outdoor', 'outdoor'), ('terrace', 'outdoor-terrace'),
    ('garden', 'outdoor-garden'), ('pool', 'poolside'), ('bar', 'bar'),
    ('gallery', 'gallery'), ('exhibition', 'exhibition-space'), ('warehouse', 'industrial-space'),
    ('studio', 'studio'), ('hall', 'hall'), ('foyer', 'foyer'), ('banquet', 'banquet-room'),
    ('dining', 'dining'), ('workspace', 'workspace'), ('coworking', 'workspace'),
    ('event', 'event-space'), ('venue', 'venue-view'), ('space', 'space'),
]

def view_kind(fname, alt):
    hay = (fname + ' ' + alt).lower()
    for tok, kind in KIND_TOKENS:
        if tok in hay:
            return f'{kind} (filename/alt-derived; not visually verified)'
    return 'venue-view (filename/alt-derived; not visually verified)'

def extract(relpath, base_url=None, do_head=False):
    path = os.path.join(ROOT, 'captures/venues', relpath)
    data = open(path, encoding='utf-8', errors='replace').read()
    out = []
    seen = set()
    for m in re.finditer(r'<img\b[^>]*>', data, re.I):
        tag = m.group(0)
        src = re.search(r'\bsrc="([^"]+)"', tag) or re.search(r'\bdata-src="([^"]+)"', tag)
        alt = re.search(r'\balt="([^"]*)"', tag)
        if not src:
            continue
        u = html.unescape(src.group(1))
        if u.startswith('data:'):
            continue
        if base_url:
            u = urljoin(base_url, u)
        fname = os.path.basename(u.split('?')[0])
        # skip tracking pixels, social icons, logos, and non-photo formats
        low = u.lower()
        if ('facebook.com/tr' in low or '/tr?' in low or 'pixel' in low
                or low.endswith('.svg') or 'icon' in fname.lower() or 'logo' in fname.lower()):
            continue
        if u in seen:
            continue
        seen.add(u)
        a = html.unescape(alt.group(1)) if alt else ''
        e = {'file': fname, 'url': u, 'alt': a[:120], 'view_kind': view_kind(fname, a)}
        if do_head:
            r = subprocess.run(['curl', '-sS', '-I', '-A', UA, '--max-time', '20', '-o', '/dev/null', '-w', '%{http_code}', u],
                               capture_output=True, text=True)
            e['http_status'] = r.stdout.strip()[-3:] or 'FAIL'
        out.append(e)
    return out

if __name__ == '__main__':
    do_head = '--head' in sys.argv
    rel = [a for a in sys.argv[1:] if not a.startswith('--')][0]
    base = None
    for m in re.finditer(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', open(os.path.join(ROOT, 'captures/venues', rel), encoding='utf-8', errors='replace').read(), re.I):
        base = m.group(1)
    res = extract(rel, base_url=base, do_head=do_head)
    print(json.dumps(res, indent=1))