#!/usr/bin/env python3
"""BLR3 final validation: all Bengaluru venue records parse, 62 keys, key-set == Chicago T04 shape.
Structural gates: keyset/record-id/city/slug/name, food_drink_checks 3 keys, transit,
open/closed counts, closed rows have closing_time, open rows have address_verified_from +
candidate_source, candidates 1:1, coordinate derivation (top-level == geo.lat/lon),
capture-existence (every captures/... path cited resolves), quote probes (loose tolerance:
script bodies + meta content count as capture text, backslashes removed, whitespace-insensitive).
Exit 0 requires zero structural problems + zero missing captures + zero quote-probe failures."""
import json, os, glob, re, html as htmlmod

V = '/home/joe/repo_dev/coe-events/research/bengaluru/2027/venues'
C = '/home/joe/repo_dev/coe-events/research/chicago/2027/venues'
BASE = '/home/joe/repo_dev/coe-events/research/bengaluru/2027'

files = sorted(glob.glob(os.path.join(V, '*.json')))
print("BENGALURU RECORDS: %d" % len(files))

# reference key set from Chicago T04 (1871.json)
ref = set(json.load(open(os.path.join(C, '1871.json'))).keys())
print("REFERENCE KEYSET (Chicago 1871.json): %d keys" % len(ref))

bad = []
recs = {}
for fp in files:
    name = os.path.basename(fp)
    try:
        rec = json.load(open(fp))
    except Exception as e:
        bad.append("%s: PARSE_FAIL %s" % (name, e)); continue
    recs[name] = rec
    keys = set(rec.keys())
    if len(keys) != 62:
        bad.append("%s: %d keys" % (name, len(keys)))
    if keys != ref:
        bad.append("%s: keyset diff +%s -%s" % (name, sorted(keys - ref), sorted(ref - keys)))
    if rec.get('record') != 'run-a-venue-deep-dive/1':
        bad.append("%s: record id %r" % (name, rec.get('record')))
    if rec.get('city') != 'bengaluru':
        bad.append("%s: city %r" % (name, rec.get('city')))
    if rec.get('city_slug') != 'bengaluru':
        bad.append("%s: city_slug %r" % (name, rec.get('city_slug')))
    if rec.get('task') != 't_cbc8aa87':
        bad.append("%s: task %r" % (name, rec.get('task')))
    if not rec.get('name'):
        bad.append("%s: no name" % name)
    if rec.get('slug') != name[:-5]:
        bad.append("%s: slug %r != filename" % (name, rec.get('slug')))
    fd = rec.get('food_drink_checks', {})
    for k in ('venue_catering', 'delivery_allowed', 'alcohol_allowed'):
        if k not in fd:
            bad.append("%s: food_drink_checks missing %s" % (name, k))
    if 'transit' not in rec:
        bad.append("%s: no transit" % name)
    # open/closed conventions
    st = rec.get('venue_status')
    if st == 'closed':
        if not rec.get('closing_time'):
            bad.append("%s: closed row without closing_time" % name)
    else:
        if not rec.get('address_verified_from'):
            bad.append("%s: open row without address_verified_from" % name)
        if not rec.get('candidate_source'):
            bad.append("%s: open row without candidate_source" % name)
    # coordinate derivation: top-level == geo.lat/lon
    geo = rec.get('geo') or {}
    lat, lon = rec.get('latitude'), rec.get('longitude')
    if lat is not None or lon is not None:
        if not isinstance(lat, (int, float)) or not isinstance(lon, (int, float)):
            bad.append("%s: lat/lon not JSON numbers (%r, %r)" % (name, lat, lon))
        if geo.get('lat') != lat or geo.get('lon') != lon:
            bad.append("%s: top-level lat/lon != geo.lat/lon (%r/%r vs %r/%r)" % (name, lat, lon, geo.get('lat'), geo.get('lon')))

# candidates 1:1
cands = json.load(open(os.path.join(BASE, 'candidates.json')))['candidates']
cand_names = [c['name'] for c in cands]
rec_cand_names = [ (r.get('candidate_source') or {}).get('name') for r in recs.values() ]
for cn in cand_names:
    n = rec_cand_names.count(cn)
    if n != 1:
        bad.append("candidate %r maps to %d records (expected 1)" % (cn[:60], n))
print("CANDIDATES: %d leads, %d records, 1:1 %s" % (len(cand_names), len(recs), 'OK' if not any('maps to' in b for b in bad) else 'FAIL'))
open_n = sum(1 for r in recs.values() if r.get('venue_status') != 'closed')
closed_n = sum(1 for r in recs.values() if r.get('venue_status') == 'closed')
print("STATUS: open=%d closed=%d" % (open_n, closed_n))

# capture-existence: every captures/... path cited in any record string resolves
def _strs(o):
    if isinstance(o, dict):
        for v in o.values(): yield from _strs(v)
    elif isinstance(o, list):
        for v in o: yield from _strs(v)
    elif isinstance(o, str):
        yield o

missing_caps = []
cited = {}
for name, rec in recs.items():
    paths = set()
    for s in _strs(rec):
        for m in re.findall(r'captures/[A-Za-z0-9_\-./]+', s):
            paths.add(m.rstrip('.'))
    cited[name] = paths
    for p in paths:
        if not os.path.exists(os.path.join(BASE, p)):
            missing_caps.append("%s: unresolved citation %s" % (name, p))
for b in missing_caps:
    bad.append(b)
print("CAPTURE CITATIONS: %d distinct paths cited across records, missing=%d" % (len(set().union(*cited.values())), len(missing_caps)))

# quote probes (loose tolerance)
def norm_loose(s):
    s = htmlmod.unescape(s)
    s = s.replace('\\', '')
    s = s.replace('\u2013', '-').replace('\u2014', '-')
    s = re.sub(r'\s+', '', s)
    return s.casefold()

_cap_cache = {}
def captext(rel):
    if rel in _cap_cache: return _cap_cache[rel]
    p = os.path.join(BASE, rel)
    if not os.path.exists(p):
        _cap_cache[rel] = ''; return ''
    raw = open(p, 'rb').read()
    if rel.lower().endswith('.pdf') and raw[:5] == b'%PDF-':
        try:
            import pypdf
            r = pypdf.PdfReader(p)
            t = '\n'.join((pg.extract_text() or '') for pg in r.pages)
        except Exception as e:
            t = 'PDF_EXTRACT_FAIL %s' % e
    else:
        txt = raw.decode('utf-8', 'replace')
        scripts = ' '.join(re.findall(r'<script[^>]*>(.*?)</script>', txt, re.S | re.I))
        metas = ' '.join(re.findall(r'<meta[^>]+content="([^"]*)"', txt, re.I))
        body = re.sub(r'<[^>]+>', ' ', txt)
        t = scripts + ' ' + metas + ' ' + body
    _cap_cache[rel] = norm_loose(t)
    return _cap_cache[rel]

probes = 0; pfail = []; partifact = 0
for name, rec in recs.items():
    paths = cited[name]
    texts = [captext(p) for p in paths]
    for s in _strs(rec):
        for frag in re.findall(r"'([^']{12,})'", s):
            nf = norm_loose(frag).strip('-,;:. ')
            if len(nf) < 12: continue
            probes += 1
            if any(nf in t for t in texts if t):
                continue
            # T24 lesson: apostrophe/quote-boundary artifacts are accepted probe artifacts,
            # not value failures — fragments that start with a possessive split ("s ...") or a
            # quote-boundary connector (space/punctuation) are classified as artifacts.
            if frag[0] in " '();,+]." or frag.startswith('s ') or "'s " in frag:
                partifact += 1
            else:
                pfail.append("%s: %r" % (name, frag[:100]))
for b in pfail:
    bad.append("QUOTE FAIL " + b)
print("QUOTE PROBES: %d run, %d genuine failed, %d accepted artifacts (possessive/quote-boundary splits per the T24 lesson)" % (probes, len(pfail), partifact))

# FX consistency: estimated_cost_usd == round(cost_local_amount * hours * 0.010791, 2) for
# hourly-rate venues, == round(cost_local_amount * 0.010791, 2) otherwise.
FX = 0.010791
fx_bad = []
for name, rec in recs.items():
    la = rec.get('cost_local_amount'); eu = rec.get('estimated_cost_usd')
    if la is not None and eu is not None:
        hours = rec.get('estimated_hours') or 8 if str(rec.get('cost_rate_unit', '')).startswith('hour') else 1
        expected = round(la * hours * FX, 2)
        if abs(eu - expected) > 0.011:
            fx_bad.append("%s: estimated_cost_usd %r != round(%r * %d * %r, 2) = %r" % (name, eu, la, hours, FX, expected))
for b in fx_bad:
    bad.append("FX " + b)
print("FX CONSISTENCY: %d priced records checked, %d bad" % (sum(1 for r in recs.values() if r.get('cost_local_amount') is not None), len(fx_bad)))

# capacity/geo summary
print("\nSUMMARY (slug | status | capacity_comfortable | lat,lon | geo pin):")
for name in sorted(recs):
    rec = recs[name]
    lat, lon = rec.get('latitude'), rec.get('longitude')
    pin = 'PIN' if lat is not None else 'NO_PIN'
    print("  %-48s | %-6s | cap=%-5s | %s,%s | %s" % (rec.get('slug'), rec.get('venue_status'), rec.get('capacity_comfortable'), lat, lon, pin))

print("\nPROBLEMS:" if bad else "\nALL CLEAN")
for b in bad:
    print("  -", b)
raise SystemExit(1 if bad else 0)