#!/usr/bin/env python3
"""BRB3 final validation: 29 records parse, 62 keys, keyset == Chicago T04, capture-existence
(T14 reviewer fix), food_drink_checks x3 + transit, open/closed counts, coordinate derivation,
candidate 1:1 mapping, and quote-existence probes (cited lines contain the claimed values)."""
import json, os, glob, re, html, sys

BASE = '/home/joe/repo_dev/coe-events/research/brisbane/2027'
V = os.path.join(BASE, 'venues')
C = '/home/joe/repo_dev/coe-events/research/chicago/2027/venues'

def strip_html(path):
    raw = open(path, 'rb').read()
    if raw[:4] == b'%PDF':
        from pypdf import PdfReader
        t = '\n'.join((pg.extract_text() or '') for pg in PdfReader(path).pages)
    else:
        t = raw.decode('utf-8', 'replace')
        metas = re.findall(r'<meta[^>]+content=["\']([^"\']+)["\']', t, re.I)
        scripts = re.findall(r'<script[^>]*>(.*?)</script>', t, re.S | re.I)
        script_text = ' '.join(scripts).replace('\\', '')
        t = re.sub(r'<script[^>]*>.*?</script>', ' ', t, flags=re.S | re.I)
        t = re.sub(r'<style[^>]*>.*?</style>', ' ', t, flags=re.S | re.I)
        t = re.sub(r'<[^>]+>', ' ', t)
        t = html.unescape(t)
        t = t + ' ' + ' '.join(html.unescape(m) for m in metas) + ' ' + script_text
    t = re.sub(r'\s+', ' ', t)
    return t

CAPTEXT = {}
def captext(rel):
    if rel not in CAPTEXT:
        p = os.path.join(BASE, rel)
        CAPTEXT[rel] = strip_html(p) if os.path.exists(p) else None
    return CAPTEXT[rel]

files = sorted(glob.glob(os.path.join(V, '*.json')))
print(f"BRISBANE RECORDS: {len(files)}")

ref = None
for cf in sorted(glob.glob(os.path.join(C, '*.json'))):
    ref = set(json.load(open(cf)).keys())
    break
print(f"reference keyset (Chicago): {len(ref)} keys")

def all_strings(o):
    if isinstance(o, dict):
        for v in o.values(): yield from all_strings(v)
    elif isinstance(o, list):
        for v in o: yield from all_strings(v)
    elif isinstance(o, str):
        yield o

bad = []
open_n = closed_n = 0
missing_captures = set()
quote_fail = []
quote_total = 0
cand_names = set()
for c in json.load(open(os.path.join(BASE, 'candidates.json')))['candidates']:
    cand_names.add(c['name'])
matched = 0

for fp in files:
    name = os.path.basename(fp)
    slug = name[:-5]
    try:
        rec = json.load(open(fp))
    except Exception as e:
        bad.append(f"{name}: PARSE_FAIL {e}")
        continue
    keys = set(rec.keys())
    if len(keys) != 62: bad.append(f"{name}: {len(keys)} keys")
    if keys != ref: bad.append(f"{name}: keyset diff +{sorted(keys-ref)} -{sorted(ref-keys)}")
    if rec.get('record') != 'run-a-venue-deep-dive/1': bad.append(f"{name}: record id {rec.get('record')}")
    if rec.get('city') != 'brisbane': bad.append(f"{name}: city {rec.get('city')}")
    if rec.get('slug') != slug: bad.append(f"{name}: slug mismatch {rec.get('slug')}")
    if not rec.get('name'): bad.append(f"{name}: no name")
    fd = rec.get('food_drink_checks', {})
    for k in ('venue_catering', 'delivery_allowed', 'alcohol_allowed'):
        if k not in fd: bad.append(f"{name}: food_drink_checks missing {k}")
    if 'transit' not in rec: bad.append(f"{name}: no transit")
    cs = rec.get('candidate_source') or {}
    if cs.get('name') in cand_names: matched += 1
    if rec.get('venue_status') == 'open':
        open_n += 1
        if not rec.get('address_verified_from'): bad.append(f"{name}: open but no address_verified_from")
        if not cs: bad.append(f"{name}: open but no candidate_source")
    elif rec.get('venue_status') == 'closed':
        closed_n += 1
        if not rec.get('closing_time'): bad.append(f"{name}: closed but no closing_time")
    else:
        bad.append(f"{name}: venue_status {rec.get('venue_status')!r}")
    # coordinate derivation
    g = rec.get('geo') or {}
    lat, lon = rec.get('latitude'), rec.get('longitude')
    if g.get('lat') is not None:
        if not (isinstance(lat, (int, float)) and isinstance(lon, (int, float))):
            bad.append(f"{name}: geo has lat/lon but top-level not numbers ({lat}, {lon})")
        elif abs(lat - g['lat']) > 1e-9 or abs(lon - g['lon']) > 1e-9:
            bad.append(f"{name}: top-level coords != geo.lat/lon ({lat},{lon}) vs ({g['lat']},{g['lon']})")
    else:
        if lat is not None or lon is not None:
            bad.append(f"{name}: no geo pin but top-level coords set")
    # capture-existence (T14 reviewer M1 fix)
    rec_captures = set()
    for s in all_strings(rec):
        for m in re.finditer(r'captures/[A-Za-z0-9_\-/\.]+', s):
            rel = m.group(0).rstrip('.')
            rec_captures.add(rel)
            if not os.path.exists(os.path.join(BASE, rel)):
                missing_captures.add(f"{name}: {rel}")
    # quote-existence probes: capacity locators + cost/booking quotes
    for entry in rec.get('capacity_public_stated', []):
        loc = entry.get('locator', '')
        cap = entry.get('capture')
        for frag in re.findall(r"'([^']{12,})'", loc):
            quote_total += 1
            ok = False
            if cap:
                t = captext(cap)
                if t and frag in t: ok = True
            if not ok:
                for rel in rec_captures:
                    t = captext(rel)
                    if t and frag in t: ok = True; break
            if not ok:
                quote_fail.append(f"{name} [{entry.get('space')}]: '{frag[:70]}' NOT FOUND in cited/record captures")
    ce = rec.get('cost_evidence') or {}
    for q in (ce.get('quotes') or []):
        quote_total += 1
        cap = ce.get('capture')
        ok = (cap and (captext(cap) or '') and q in captext(cap)) or any(q in (captext(r) or '') for r in rec_captures)
        if not ok:
            quote_fail.append(f"{name} [cost_evidence]: '{q[:70]}' NOT FOUND")
    for side in ('official', 'agency'):
        bp = (rec.get('booking_path') or {}).get(side) or {}
        for q in (bp.get('quotes') or []):
            quote_total += 1
            cap = bp.get('capture')
            ok = (cap and (captext(cap) or '') and q in captext(cap)) or any(q in (captext(r) or '') for r in rec_captures)
            if not ok:
                quote_fail.append(f"{name} [booking_path.{side}]: '{q[:70]}' NOT FOUND")

print(f"open={open_n} closed={closed_n} (expect 28/1)")
print(f"candidate_source.name exact-matches: {matched}/{len(files)} (candidates: {len(cand_names)})")
if matched != len(files):
    for fp in files:
        rec = json.load(open(fp))
        if (rec.get('candidate_source') or {}).get('name') not in cand_names:
            bad.append(f"{os.path.basename(fp)}: candidate_source.name not in candidates: {(rec.get('candidate_source') or {}).get('name')!r}")
print(f"missing capture files: {len(missing_captures)}")
for m in sorted(missing_captures): print('  MISS', m)
print(f"quote probes: {quote_total} run, {len(quote_fail)} failed")
for q in quote_fail[:50]: print('  QFAIL', q)
print()
print('BAD:' if bad else 'ALL STRUCTURAL CHECKS PASS')
for b in bad: print('  ', b)
sys.exit(1 if (bad or missing_captures) else 0)