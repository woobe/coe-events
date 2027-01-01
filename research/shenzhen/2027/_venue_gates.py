#!/usr/bin/env python3
"""Gate checks for the Shenzhen 2027 venue bundle (run from research/shenzhen/2027/).

Sao Paulu precedent shape, adapted to this city's venue evidence schema
(evidence.coordinate / transit / decision_checks / access_status — no
field_coverage / geo_detail blocks). Writes _gates_result.json.

  GATE 1  venue count (20-30) + cluster split recomputed
  GATE 2  schema validation of venues.raw.json (validate_schema.py venue) — PASS or exact errors
  GATE 3  coordinate provenance: every non-null pin is status 'sourced' with an existing geo
          capture whose returned features contain the pin; null pins are 'unsourced' + note
  GATE 4  per-record evidence: transit (station + capture or unknown + question),
          accessibility (unknown + kind + question), foreign-guest policy question,
          three food/drink decision checks, capacity convention, cost-unknown convention,
          event_window_evidence claim replay, source_capture exists
  GATE 5  scorer reproduction: tiers recomputed via score_venues.classify_venue +
          score_venues.py re-run md5 == on-disk shortlist md5 (venues untouched)
"""
import json, os, re, subprocess, sys, tempfile, hashlib

BASE = os.path.dirname(os.path.abspath(__file__))
SKILL_SCRIPTS = os.path.expanduser('~/.hermes/skills/plan-event/scripts')
fails = []
notes = []

recs = json.load(open(os.path.join(BASE, 'venues.raw.json')))
sl = json.load(open(os.path.join(BASE, 'venues.shortlist.json')))

# ---- GATE 1 count + clusters
print(f"GATE1 venue count: {len(recs)} (20-30 required)")
if not (20 <= len(recs) <= 30):
    fails.append(f"venue count {len(recs)} outside 20-30")
clusters = {}
for r in recs:
    c = (r.get('evidence') or {}).get('cluster')
    clusters[c] = clusters.get(c, 0) + 1
print("GATE1 cluster split:", json.dumps(clusters, ensure_ascii=False))

# ---- GATE 2 schema validation
v = subprocess.run([sys.executable, os.path.join(SKILL_SCRIPTS, 'validate_schema.py'),
                    'venue', os.path.join(BASE, 'venues.raw.json')],
                   capture_output=True, text=True, timeout=120)
print(f"GATE2 schema validation: exit {v.returncode} | {(v.stdout or v.stderr).strip()[:200]}")
if v.returncode != 0:
    fails.append('schema validation failed')

# ---- capture replay helpers
def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

import html as _h
cap_cache = {}
def capture_blob(path):
    if path not in cap_cache:
        p = os.path.join(BASE, path)
        if not os.path.exists(p):
            cap_cache[path] = None
        else:
            raw = open(p, encoding='utf-8', errors='replace').read()
            stripped = re.sub(r'<script[^>]*>.*?</script>', ' ', raw, flags=re.S | re.I)
            stripped = re.sub(r'<[^>]+>', ' ', stripped)
            stripped = _h.unescape(stripped)
            cap_cache[path] = norm(stripped) + '\n' + norm(raw)
    return cap_cache[path]

ALL_CAPS = []
for root, _, files in os.walk(os.path.join(BASE, 'captures')):
    for f in files:
        ALL_CAPS.append(os.path.relpath(os.path.join(root, f), BASE))

def replay(quote, where):
    nq = norm(quote)
    for cap in ALL_CAPS:
        blob = capture_blob(cap)
        if blob and nq in blob:
            return True
    fails.append(f"{where}: quote not found in any capture: {nq[:80]}")
    return False

# ---- GATE 3 coordinates
for r in recs:
    name = r['name']
    lat, lon = r.get('latitude'), r.get('longitude')
    ev = r.get('evidence') or {}
    coord = ev.get('coordinate') or {}
    geo = ev.get('geo')
    if not isinstance(geo, str) or not geo.startswith('http'):
        fails.append(f"{name}: evidence.geo not an HTTP(S) URL")
    if lat is not None:
        if coord.get('status') != 'sourced':
            fails.append(f"{name}: non-null pin without coordinate.status 'sourced'")
            continue
        cap = coord.get('capture')
        if not cap or not os.path.exists(os.path.join(BASE, cap)):
            fails.append(f"{name}: geo capture missing on disk: {cap}")
            continue
        g = json.load(open(os.path.join(BASE, cap)))
        feats = (g.get('response') or {}).get('features') or []
        if not any((f.get('geometry', {}).get('coordinates') or [None, None])[:2] == [lon, lat]
                   for f in feats):
            fails.append(f"{name}: pin ({lat}, {lon}) not among the geo capture's returned features")
    else:
        if coord.get('status') != 'unsourced':
            fails.append(f"{name}: null pin without coordinate.status 'unsourced'")
        if not coord.get('note'):
            fails.append(f"{name}: null pin without an unsourced note")

# ---- GATE 4 per-record evidence
for r in recs:
    name = r['name']
    ev = r.get('evidence') or {}
    qs = r.get('verification_questions') or []
    kinds = r.get('verification_question_kinds') or []
    # transit
    tr = ev.get('transit') or {}
    if tr.get('status') == 'sourced':
        if not tr.get('station'):
            fails.append(f"{name}: transit sourced without a named station")
        src = tr.get('source')
        if src:
            cap_rel = os.path.join('captures', src)
        else:
            sc = ev.get('source_capture')
            cap_rel = sc
            if sc:
                notes.append(f"{name}: transit carries no .source field; the station claim is "
                             f"replayed against evidence.source_capture ({sc}).")
        if not cap_rel or not os.path.exists(os.path.join(BASE, cap_rel)):
            fails.append(f"{name}: transit capture missing: {src or ev.get('source_capture')}")
        else:
            blob = capture_blob(cap_rel)
            for phrase in re.findall(r"'([^']+)'", tr.get('note') or ''):
                if norm(phrase) not in blob:
                    fails.append(f"{name}: transit note phrase {phrase[:60]!r} not in {cap_rel}")
    else:
        if not any('transit' in q.lower() or 'metro' in q.lower() or 'station' in q.lower() for q in qs):
            fails.append(f"{name}: transit {tr.get('status')!r} without a question")
    # accessibility
    if ev.get('access_status') in ('yes', 'conditional'):
        fails.append(f"{name}: access {ev.get('access_status')!r} — this bundle declares all "
                     "accessibility unknown (GAP-2); review the record")
    else:
        if 'accessibility' not in kinds:
            fails.append(f"{name}: access_status {ev.get('access_status')!r} without accessibility kind")
        if not any('access' in q.lower() or 'step-free' in q.lower() or 'wheelchair' in q.lower()
                   or 'lift' in q.lower() for q in qs):
            fails.append(f"{name}: access_status {ev.get('access_status')!r} without an accessibility question")
    # foreign-guest policy
    if ev.get('foreign_guest_policy') == 'unknown':
        if not any('foreign' in q.lower() or 'guest' in q.lower() or 'registration' in q.lower()
                   for q in qs):
            fails.append(f"{name}: foreign_guest_policy unknown without a question")
    # three separate food/drink checks
    dc = ev.get('decision_checks') or {}
    for k in ('catering', 'food_delivery', 'alcohol'):
        cell = dc.get(k)
        if not cell:
            fails.append(f"{name}: missing decision check {k}")
            continue
        if cell.get('state') not in ('yes', 'no', 'unknown'):
            fails.append(f"{name}.{k}: state {cell.get('state')!r} not yes/no/unknown")
        if not cell.get('basis'):
            fails.append(f"{name}.{k}: missing basis")
    # capacity convention
    cap = r.get('capacity_comfortable')
    if cap == 0:
        if not any('capacity' in q.lower() or 'room' in q.lower() for q in qs):
            fails.append(f"{name}: capacity 0 without a capacity question")
        if r.get('capacity_basis') != 'unknown':
            fails.append(f"{name}: capacity 0 with basis {r.get('capacity_basis')!r} (must be unknown)")
    elif cap is not None and cap < 40:
        if not any('capacity' in q.lower() or 'room' in q.lower() for q in qs):
            fails.append(f"{name}: capacity {cap} below 40 without a capacity question")
    # cost convention
    if r.get('estimated_cost_usd') is None:
        if r.get('cost_basis') != 'unknown':
            fails.append(f"{name}: null cost with basis {r.get('cost_basis')!r}")
        if 'cost_unknown' not in kinds:
            fails.append(f"{name}: null cost without cost_unknown kind")
    # event window evidence claim replay (if any)
    ew = r.get('event_window_evidence')
    if ew:
        for k in ('url', 'title', 'accessed_on', 'claim'):
            if not ew.get(k):
                fails.append(f"{name}: event_window_evidence missing {k}")
        replay(ew['claim'], f"{name}.event_window_evidence.claim")
    # source capture exists
    sc = ev.get('source_capture')
    if not sc or not os.path.exists(os.path.join(BASE, sc)):
        fails.append(f"{name}: source_capture missing on disk: {sc}")

print(f"GATE3/4 checks complete: {len(fails)} problem(s)")

# ---- GATE 5 scorer reproduction
sys.path.insert(0, SKILL_SCRIPTS)
import score_venues as sv
stored = {}
for field in ('eligible', 'shortlist_ready', 'lead'):
    for row in sl.get(field) or []:
        stored[row['name']] = row
mismatch = 0
for r in recs:
    out = sv.classify_venue(r, 5000.0, duration=8)
    tier = out[0] if isinstance(out, tuple) else out
    s = stored.get(r['name'])
    if s is None:
        fails.append(f"{r['name']}: absent from shortlist")
        mismatch += 1
        continue
    if s.get('venue_tier') != tier:
        fails.append(f"{r['name']}: tier {s.get('venue_tier')!r} != recomputed {tier!r}")
        mismatch += 1
print(f"GATE5 scorer reproduction: {len(recs) - mismatch}/{len(recs)} match")

# score_venues.py re-run into a temp file: md5 must equal the on-disk shortlist
fd, tmp = tempfile.mkstemp(suffix='.json')
os.close(fd)
score_cmd = [sys.executable, os.path.join(SKILL_SCRIPTS, 'score_venues.py'),
             os.path.join(BASE, 'venues.raw.json'), '--output', tmp,
             '--budget-usd', '5000', '--target-attendance', '50',
             '--event-date', '2026-12-13', '--event-duration-hours', '8']
s = subprocess.run(score_cmd, capture_output=True, text=True, timeout=120)
print(f"GATE5 score_venues.py re-run: exit {s.returncode} | {(s.stdout or s.stderr).strip()[:200]}")
score_exit = s.returncode
new_md5 = None
if s.returncode != 0:
    fails.append('score_venues.py re-run failed')
else:
    new_md5 = hashlib.md5(open(tmp, 'rb').read()).hexdigest()
    os.unlink(tmp)
disk_md5 = hashlib.md5(open(os.path.join(BASE, 'venues.shortlist.json'), 'rb').read()).hexdigest()
print(f"GATE5 shortlist md5: re-run {new_md5} | on-disk {disk_md5}")
if new_md5 != disk_md5:
    fails.append(f"shortlist md5 changed on re-run: {new_md5} != {disk_md5}")

# ---- write _gates_result.json (Sao Paulu shape)
result = {
    "validate_exit": v.returncode,
    "score_exit": score_exit,
    "md5": disk_md5,
    "rows": {
        "eligible": len(sl.get('eligible') or []),
        "shortlist_ready": len(sl.get('shortlist_ready') or []),
        "lead": len(sl.get('lead') or []),
        "total": len(recs),
    },
    "event_date": "2026-12-13",
    "event_duration_hours": 8,
    "budget_usd": 5000,
}
with open(os.path.join(BASE, '_gates_result.json'), 'w', encoding='utf-8') as fh:
    json.dump(result, fh, indent=2, ensure_ascii=False)
    fh.write('\n')
print('WROTE _gates_result.json:', json.dumps(result, ensure_ascii=False))

print('GATE RESULT:', 'PASS' if not fails else 'FAIL')
for f in fails:
    print('  -', f)
for n in notes:
    print('  NOTE:', n)
sys.exit(1 if fails else 0)
