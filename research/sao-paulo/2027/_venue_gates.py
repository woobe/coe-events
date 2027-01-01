#!/usr/bin/env python3
"""Gate checks for the Sao Paulo 2027 venue bundle (run from research/sao-paulo/2027/).

GATE 1  venue count within 20-30 + cluster split recomputed
GATE 2  schema validation of venues.raw.json (validate_schema.py venue) — PASS or exact errors
GATE 3  coordinate provenance: every non-null pin has evidence.geo HTTP(S) + saved geo capture;
        top-level lat/lon == geo_detail; null pins are declared unsourced
GATE 4  per-record evidence completeness: transit (station+source or unknown+question),
        accessibility (printed evidence or question + declared gap), three separate food/drink
        checks (yes/no/unknown + capture or question), capacity-0 convention, cost/FX consistency,
        event_window_evidence claims replay verbatim against the captures
GATE 5  scorer reproduction: venues.shortlist.json tiers/scores recomputed from venues.raw.json
"""
import json, os, re, subprocess, sys

BASE = os.path.dirname(os.path.abspath(__file__))
fails = []
FX_RATE = 0.173681

recs = json.load(open(os.path.join(BASE, 'venues.raw.json')))
sl = json.load(open(os.path.join(BASE, 'venues.shortlist.json')))
print(f"GATE1 venue count: {len(recs)} (20-30 required)")
if not (20 <= len(recs) <= 30):
    fails.append(f"venue count {len(recs)} outside 20-30")
clusters = {}
for r in recs:
    c = r['evidence']['cluster']
    clusters[c] = clusters.get(c, 0) + 1
print("GATE1 cluster split:", json.dumps(clusters, ensure_ascii=False))

# ---- GATE 2 schema validation
v = subprocess.run([sys.executable, os.path.expanduser('~/.hermes/skills/plan-event/scripts/validate_schema.py'),
                    'venue', os.path.join(BASE, 'venues.raw.json')],
                   capture_output=True, text=True, timeout=120)
print(f"GATE2 schema validation: exit {v.returncode} | {(v.stdout or v.stderr).strip()[:200]}")
if v.returncode != 0:
    fails.append('schema validation failed')

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

cap_cache = {}
def capture_blob(path):
    if path not in cap_cache:
        p = os.path.join(BASE, path)
        if not os.path.exists(p):
            cap_cache[path] = None
            return None
        raw = open(p, encoding='utf-8', errors='replace').read()
        stripped = re.sub(r'<script[^>]*>.*?</script>', ' ', raw, flags=re.S | re.I)
        stripped = re.sub(r'<[^>]+>', ' ', stripped)
        import html as _h
        stripped = _h.unescape(stripped)
        cap_cache[path] = norm(stripped) + '\n' + norm(raw)
    return cap_cache[path]

ALL_CAPS = []
for root, _, files in os.walk(os.path.join(BASE, 'captures')):
    for f in files:
        ALL_CAPS.append(os.path.relpath(os.path.join(root, f), BASE))

def replay(quote, where):
    """Containment check against every capture in the bundle."""
    nq = norm(quote)
    for cap in ALL_CAPS:
        blob = capture_blob(cap)
        if blob and nq in blob:
            return True
    fails.append(f"{where}: quote not found in any capture: {nq[:80]}")
    return False

# ---- GATE 3 coordinates + GATE 4 per-record evidence
for r in recs:
    name = r['name']
    lat, lon = r.get('latitude'), r.get('longitude')
    gd = r['evidence'].get('geo_detail') or {}
    if lat is not None:
        geo = r['evidence'].get('geo')
        if not isinstance(geo, str) or not geo.startswith('http'):
            fails.append(f"{name}: non-null pin without HTTP(S) evidence.geo")
        if gd.get('lat') != lat or gd.get('lon') != lon:
            fails.append(f"{name}: top-level lat/lon != geo_detail.lat/lon")
        cap = gd.get('capture')
        if not cap or not os.path.exists(os.path.join(BASE, cap)):
            fails.append(f"{name}: geo capture missing on disk: {cap}")
    else:
        if 'unsourced' not in str(gd.get('precision_tier', '')):
            fails.append(f"{name}: null pin not declared unsourced in geo_detail")
    # transit per record
    tr = r['evidence'].get('transit') or {}
    if tr.get('status') == 'supported':
        caps = tr.get('captures') or []
        if not caps:
            fails.append(f"{name}: transit supported without captures")
        for c in caps:
            if not os.path.exists(os.path.join(BASE, c)):
                fails.append(f"{name}: transit capture missing: {c}")
        if not tr.get('station'):
            fails.append(f"{name}: transit supported without a named station")
    else:
        if not tr.get('question'):
            fails.append(f"{name}: transit {tr.get('status')} without a question")
    # accessibility per record
    ac = r['evidence'].get('accessibility') or {}
    if ac.get('status') in ('yes', 'conditional'):
        if not ac.get('evidence_quote') and not ac.get('capture'):
            fails.append(f"{name}: accessibility {ac.get('status')} without evidence")
    else:
        if not ac.get('question'):
            fails.append(f"{name}: accessibility {ac.get('status')} without a question")
    # three separate food/drink checks
    fd = r['evidence'].get('food_drink_checks') or {}
    for k in ('catering_in_house', 'delivery_allowed', 'alcohol_allowed'):
        cell = fd.get(k)
        if not cell:
            fails.append(f"{name}: missing food/drink check {k}")
            continue
        if cell.get('status') not in ('yes', 'no', 'unknown'):
            fails.append(f"{name}.{k}: status {cell.get('status')!r} not yes/no/unknown")
        if cell.get('status') != 'unknown' and not cell.get('capture'):
            fails.append(f"{name}.{k}: {cell.get('status')} without a capture")
        if cell.get('status') != 'yes' and not cell.get('question'):
            fails.append(f"{name}.{k}: {cell.get('status')} without a question")
    # capacity convention
    cap = r.get('capacity_comfortable')
    if cap == 0:
        if not any('capacity' in q.lower() or 'room' in q.lower() for q in r.get('verification_questions', [])):
            fails.append(f"{name}: capacity 0 without a capacity question")
        if r.get('capacity_basis') != 'unknown':
            fails.append(f"{name}: capacity 0 with basis {r.get('capacity_basis')!r} (must be unknown)")
    elif cap is not None and cap < 40:
        if not any('capacity' in q.lower() or 'room' in q.lower() for q in r.get('verification_questions', [])):
            fails.append(f"{name}: capacity {cap} below 40 without a capacity question")
    # cost/FX consistency
    cost = r.get('estimated_cost_usd')
    basis = r.get('cost_basis')
    if cost is not None:
        cl = r.get('cost_local_amount')
        if cl is None:
            fails.append(f"{name}: cost known without cost_local_amount")
        elif basis == 'published_rate':
            if abs(cost - round(cl * FX_RATE, 2)) > 0.02:
                fails.append(f"{name}: cost {cost} != round({cl} x {FX_RATE}, 2)")
            if r.get('cost_local_currency') != 'BRL':
                fails.append(f"{name}: cost_local_currency {r.get('cost_local_currency')!r} != BRL")
        elif basis == 'estimated_from_rate':
            hu = r.get('hourly_rate_usd')
            eh = r.get('estimated_hours')
            if hu is None or eh is None:
                fails.append(f"{name}: estimated_from_rate without hourly_rate_usd/estimated_hours")
            elif abs(cost - round(hu * eh, 2)) > 0.02:
                fails.append(f"{name}: cost {cost} != hourly {hu} x {eh}h")
            if not r.get('rate_estimate_note'):
                fails.append(f"{name}: estimated_from_rate without rate_estimate_note")
    else:
        if basis != 'unknown':
            fails.append(f"{name}: null cost with basis {basis!r}")
        if 'cost_unknown' not in r.get('verification_question_kinds', []):
            fails.append(f"{name}: null cost without cost_unknown kind")
    # event_window_evidence claim replay
    ew = r.get('event_window_evidence')
    if ew:
        for k in ('url', 'title', 'accessed_on', 'claim'):
            if not ew.get(k):
                fails.append(f"{name}: event_window_evidence missing {k}")
        replay(ew['claim'], f"{name}.event_window_evidence.claim")
    # accessibility printed quotes replay
    if ac.get('evidence_quote'):
        replay(ac['evidence_quote'], f"{name}.accessibility.evidence_quote")

print(f"GATE3/4 checks complete: {len(fails)} problem(s)")

# ---- GATE 5 scorer reproduction (tier + score recompute via the skill's scorer)
sys.path.insert(0, os.path.expanduser('~/.hermes/skills/plan-event/scripts'))
import score_venues as sv
stored = {}
for tier, field in (('eligible', 'eligible'), ('shortlist_ready', 'shortlist_ready'), ('lead', 'lead')):
    for r in sl.get(field) or []:
        stored[r['name']] = r
mismatch = 0
for r in recs:
    tier, reasons, flags = sv.classify_venue(r, 5000.0, duration=8)
    s = stored.get(r['name'])
    if s is None:
        fails.append(f"{r['name']}: absent from shortlist")
        mismatch += 1
        continue
    if s.get('venue_tier') != tier:
        fails.append(f"{r['name']}: tier {s.get('venue_tier')!r} != recomputed {tier!r}")
        mismatch += 1
    if tier != 'lead':
        total, factors = sv.score_venue(r, 5000.0, __import__('datetime').date(2026, 12, 13), duration=8)
        if s.get('score') != sv._rounded(total):
            fails.append(f"{r['name']}: score mismatch")
            mismatch += 1
print(f"GATE5 scorer reproduction: {len(recs) - mismatch}/{len(recs)} match")

print('GATE RESULT:', 'PASS' if not fails else 'FAIL')
for f in fails:
    print('  -', f)
sys.exit(1 if fails else 0)