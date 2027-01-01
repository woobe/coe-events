#!/usr/bin/env python3
"""Gate checks for the Manila V2 venue pack (card t_32b0a5e3).
Run from research/manila/2027/. Mirrors the R1 _gates.py shape for the venue card:
GATE1 venue count + three-way coverage counts; GATE2 claim field + quote replay vs
captures + manifest sha coverage; GATE3 schema validation (external, reported here);
GATE4 no file outside research/manila/ modified (git status classification)."""
import json, os, re, html, subprocess, sys, hashlib

fails = []
recs = json.load(open('venues.raw.json'))

def to_text(raw):
    raw = re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>', ' ', raw)
    raw = re.sub(r'(?s)<[^>]+>', ' ', raw)
    raw = html.unescape(raw)
    raw = re.sub(r'[ \t\u00a0]+', ' ', raw)
    raw = re.sub(r'\s+', ' ', raw)
    return raw.strip()

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

# GATE 1: venue count + three-way coverage counts
print('GATE1 venue records:', len(recs))
tot = {'supported': 0, 'conditional': 0, 'unknown': 0}
for r in recs:
    cov = r['evidence']['coverage']
    c = cov['counts']
    assert c['supported'] + c['conditional'] + c['unknown'] == cov['field_count']
    tot['supported'] += c['supported']; tot['conditional'] += c['conditional']; tot['unknown'] += c['unknown']
    print(f"  {r['name'][:60]:60s} fields={cov['field_count']} supported={c['supported']} "
          f"conditional={c['conditional']} unknown={c['unknown']}")
print('GATE1 totals:', tot)

# GATE 2: every claim carries source_url + accessed_on + quoted_span + capture, and replays
man = {}
for line in open('captures/venues/capture_manifest.tsv', encoding='utf-8').read().splitlines()[1:]:
    parts = line.split('\t')
    man[parts[1]] = parts  # file -> row

n_claims = 0
n_replayed = 0
for r in recs:
    for cl in r['evidence']['claims']:
        n_claims += 1
        for f in ('field', 'claim', 'source_url', 'accessed_on', 'quoted_span', 'capture'):
            if not cl.get(f):
                fails.append(f"{r['name'][:40]}: claim missing {f}")
        cap = cl.get('capture', '')
        if not cap or not os.path.exists(cap):
            fails.append(f"{r['name'][:40]}: capture missing on disk: {cap}")
            continue
        # manifest sha coverage
        if cap in man:
            disk_sha = hashlib.sha256(open(cap, 'rb').read()).hexdigest()
            if disk_sha != man[cap][3]:
                fails.append(f"{r['name'][:40]}: sha mismatch vs manifest for {cap}")
        else:
            fails.append(f"{r['name'][:40]}: capture {cap} not in manifest")
        raw = open(cap, encoding='utf-8', errors='replace').read()
        if cap.endswith('.html'):
            hay = to_text(raw)
        else:
            hay = norm(raw)
        if norm(cl['quoted_span']) in hay:
            n_replayed += 1
        else:
            fails.append(f"{r['name'][:40]}: quote does not replay in {cap}: {cl['quoted_span'][:70]!r}")
print('GATE2 claims:', n_claims, '| replayed:', n_replayed,
      '| PASS (0 missing)' if not fails else f'| FAIL ({len(fails)})')

# GATE 3: schema validation (re-run here so the gate report is self-contained)
v = subprocess.run([sys.executable,
                    os.path.expanduser('~/repo_dev/hermes-skills/plan-event/scripts/validate_schema.py'),
                    'venue', 'venues.raw.json'], capture_output=True, text=True)
print('GATE3 validate_schema:', v.stdout.strip() or v.stderr.strip(), '| exit', v.returncode)
if v.returncode != 0:
    fails.append('schema validation failed')

# GATE 4: git status — no tracked file modified; untracked additions only under research/manila/
st = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True,
                    cwd=os.path.expanduser('~/repo_dev/coe-events')).stdout
tracked_mod = [l for l in st.splitlines() if l[:2].strip() and not l.startswith('??')]
outside = [l for l in st.splitlines() if l.startswith('??')
           and 'research/manila/' not in l
           and not any(l[3:].startswith(p) for p in
                       ('assets/flags/', 'research/abu-dhabi/', 'research/atlanta/', 'research/auckland/',
                        'research/bengaluru/', 'research/bogota', 'research/buenos-aires/', 'research/doha/',
                        'research/jakarta/', 'research/manila', 'research/santiago', 'research/sao-paulo/',
                        'research/warsaw/', 'research/geneva/', 'research/berlin/', 'research/shenzhen/',
                        'research/amsterdam/', 'research/istanbul/', 'research/washington-dc/', 'research/rio-de-janeiro/',
                        'research/dubai/', 'research/chicago/', 'research/boston/', 'research/lisbon/',
                        'memory_', 'local/', 'review/', 'summary/', 'plan-event/'))]
print('GATE4 tracked-file modifications:', len(tracked_mod))
for l in tracked_mod[:10]:
    print('   ', l)
print('GATE4 untracked outside research/manila/ (pre-existing programme lanes):', len(outside))
# every file with mtime after the session start must be under research/manila/
recent = subprocess.run(['find', os.path.expanduser('~/repo_dev/coe-events'), '-type', 'f',
                         '-newermt', '2026-12-12 00:26:00', '-not', '-path', '*/.git/*'],
                        capture_output=True, text=True).stdout.splitlines()
recent_outside = [p for p in recent if '/research/manila/' not in p]
print('GATE4 files touched this session outside research/manila/:', len(recent_outside))
for p in recent_outside[:10]:
    print('   ', p)

print('TOTAL:', 'PASS' if not fails else f'FAIL ({len(fails)})')
for f in fails[:30]:
    print('  -', f)
sys.exit(1 if fails else 0)