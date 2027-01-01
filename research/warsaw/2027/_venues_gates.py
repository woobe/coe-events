#!/usr/bin/env python3
"""Rebuild captures/venues manifest from disk (sha256 + bytes), then run the venue-card gates."""
import hashlib, json, os, subprocess, sys

BASE = '/home/joe/repo_dev/coe-events/research/warsaw/2027'
D = os.path.join(BASE, 'captures', 'venues')
REPO = '/home/joe/repo_dev/coe-events'

# ---- manifest ----
files = {}
for root, dirs, fnames in os.walk(D):
    dirs.sort()
    for name in sorted(fnames):
        if name in ('MANIFEST_venues.json',):
            continue
        p = os.path.join(root, name)
        rel = os.path.relpath(p, D)
        files[rel] = {'sha256': hashlib.sha256(open(p, 'rb').read()).hexdigest(),
                      'bytes': os.path.getsize(p)}
man = {'manifest': 'captures/venues/1', 'generated_on': '2026-12-11',
       'note': 'SHA-256 + byte size of every live source captured for the WARSAW V2 venue card t_bd201fde (research/warsaw/2027/captures/venues/). .txt files are tag-stripped derivatives of the .html captures; .txt beside .pdf captures is the pypdf text layer (~/repo_dev/hermes-skills/.venv). URL audit trail: _fetchlog_venues.json (all batches). geo/nominatim_warsaw.json holds every Nominatim query with its URL, results and failed lookups. fx-pln-usd-2026-12-11.json is the dated PLN->USD rate (open.er-api.com, time_last_update_utc 2026-12-12T00:02:32Z, rate 0.241735 USD per PLN).',
       'files': files}
json.dump(man, open(os.path.join(D, 'MANIFEST_venues.json'), 'w'), indent=2, ensure_ascii=False)
print('MANIFEST entries:', len(files))

# ---- gate 2: claim completeness + quote containment ----
def norm(s):
    import re
    return re.sub(r'\s+', ' ', s).strip()

vs = json.load(open(os.path.join(BASE, 'venues.raw.json')))
missing = []
checked = 0
for r in vs:
    for c in r['evidence']['claims']:
        for f in ('field', 'value', 'quote', 'source_url', 'source_title', 'accessed_on', 'capture'):
            if not c.get(f):
                missing.append((r['name'], c.get('field', '?'), f'missing {f}'))
        cap = c['capture']
        if cap.startswith('captures/') or cap == 'city_input.json':
            p = os.path.join(BASE, cap)
        elif cap.startswith('research/'):
            p = os.path.join(REPO, cap)
        else:
            p = os.path.join(BASE, cap)
        if not os.path.exists(p):
            missing.append((r['name'], c['field'], f'capture path missing: {cap}'))
            continue
        text = norm(open(p, encoding='utf-8', errors='replace').read())
        checked += 1
        if norm(c['quote']) not in text:
            missing.append((r['name'], c['field'], f'quote not in capture: {c["quote"][:80]}'))
print(f'GATE2 claims: {sum(len(r["evidence"]["claims"]) for r in vs)} total, {checked} containment-checked, {len(missing)} missing')
for m in missing:
    print('  MISSING:', m)

# ---- gate 1: three-way field counts ----
tot = {'supported': 0, 'conditional': 0, 'unknown': 0}
print('GATE1 venue count:', len(vs))
for r in vs:
    a = r['evidence']['field_audit']
    counts = {'supported': 0, 'conditional': 0, 'unknown': 0}
    for v in a.values():
        counts[v] = counts.get(v, 0) + 1
    for k in tot:
        tot[k] += counts[k]
    print(f'  {r["name"]}: fields={len(a)} supported={counts["supported"]} conditional={counts["conditional"]} unknown={counts["unknown"]}')
print('GATE1 totals:', tot)

# ---- gate 3: schema validation ----
p = subprocess.run([sys.executable, '/home/joe/repo_dev/hermes-skills/plan-event/scripts/validate_schema.py',
                    'venue', os.path.join(BASE, 'venues.raw.json')], capture_output=True, text=True)
print('GATE3 validator exit:', p.returncode)
print(p.stdout.strip() or p.stderr.strip())

# ---- gate 4: git status scope (modified/staged lines only; pre-existing ?? untracked dirs from sibling cards are not modifications) ----
g = subprocess.run(['git', 'status', '--porcelain'], cwd=REPO, capture_output=True, text=True)
modified_outside = [ln for ln in g.stdout.splitlines()
                    if not ln.startswith('??') and 'research/warsaw/' not in ln]
untracked_warsaw = [ln for ln in g.stdout.splitlines() if ln.startswith('??') and 'research/warsaw/' in ln]
print('GATE4 modified/staged lines outside research/warsaw/:', len(modified_outside))
for ln in modified_outside[:20]:
    print('  ', ln)
print('GATE4 untracked research/warsaw/ entries:', len(untracked_warsaw))
for ln in untracked_warsaw[:5]:
    print('  ', ln)

sys.exit(1 if (missing or p.returncode != 0 or modified_outside) else 0)
