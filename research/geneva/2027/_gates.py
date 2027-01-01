#!/usr/bin/env python3
"""Gate checks for the Geneva 2027 events folder (run from research/geneva/2027/)."""
import json, sys, os
from collections import Counter

fails = []
ev = json.load(open('events.json'))
cc = json.load(open('calendar_conflicts.json'))
ci = json.load(open('city_input.json'))

# Gate 1: counts by relevance class + excluded count
kinds = Counter(e['kind'] for e in ev['events'])
rels = Counter(e['relevance_class'] for e in ev['events'])
print('GATE1 included:', len(ev['events']), '| by kind:', dict(kinds), '| by relevance:', dict(rels))
print('GATE1 excluded candidates:', len(ev['excluded_candidates']), '(city_input.excluded_candidates_count =', ci['excluded_candidates_count'], ')')
assert len(ev['excluded_candidates']) == ci['excluded_candidates_count'], 'excluded count mismatch'
assert all(e.get('reason') for e in ev['excluded_candidates']), 'excluded candidate without a one-line reason'

# Gate 2: every event has source_url + accessed_on + quoted_spans with capture paths that exist
for e in ev['events']:
    for f in ('event_id', 'event_name', 'start_date', 'end_date', 'venue',
              'relevance_class', 'kind', 'source_url', 'source_title', 'accessed_on'):
        if not e.get(f):
            fails.append(f"{e.get('event_id','?')}: missing {f}")
    qs = e.get('quoted_spans') or []
    if not qs:
        fails.append(f"{e['event_id']}: no quoted_spans")
    for q in qs:
        if not q.get('quote'):
            fails.append(f"{e['event_id']}: empty quote in {q.get('capture')}")
        if not os.path.exists(q.get('capture', '')):
            fails.append(f"{e['event_id']}: capture path missing on disk: {q.get('capture')}")

# calendar_conflicts.json schema-2.4 field presence (full validation via validate_schema.py)
REQ = ['event_name', 'city_slug', 'start_date', 'end_date', 'kind', 'relevance',
       'conflict_severity', 'source_url', 'source_title', 'accessed_on',
       'needs_human_verify', 'verification_questions', 'evidence']
for r in cc:
    for f in REQ:
        if f not in r:
            fails.append(f"calendar_conflict '{r.get('event_name','?')}': missing {f}")
    if r.get('kind') == 'major_other' and (r.get('relevance') != 'other' or r.get('conflict_severity') != 'none'):
        fails.append(f"{r['event_name']}: major_other must carry relevance=other and severity=none")
    if r.get('kind') == 'related' and r.get('relevance') == 'other':
        fails.append(f"{r['event_name']}: related must not carry relevance=other")
    ev_ = r.get('evidence', {})
    if not ev_.get('observed_facts') or not ev_.get('inference'):
        fails.append(f"{r['event_name']}: evidence.observed_facts/inference missing")

# cc/events consistency: same event sets
ev_ids = {e['event_id']: e for e in ev['events']}
cc_names = {r['event_name'] for r in cc}
ev_names = {e['event_name'] for e in ev['events']}
if ev_names != cc_names:
    fails.append('calendar_conflicts and events name sets differ: %s' % (ev_names ^ cc_names))
for r in cc:
    e = next((x for x in ev['events'] if x['event_name'] == r['event_name']), None)
    if e and (e['start_date'] != r['start_date'] or e['end_date'] != r['end_date']
              or e['kind'] != r['kind'] or e['source_url'] != r['source_url']):
        fails.append(f"{r['event_name']}: cc record disagrees with events record (dates/kind/source)")

# city_input required brief fields
for f in ('city_slug', 'city_name', 'country', 'currency', 'timezone', 'date_window',
          'metro_radius_km', 'target_attendance', 'events', 'conflicts_summary',
          'gap_disclosure', 'open_questions', 'recommendation'):
    if f not in ci:
        fails.append(f"city_input: missing {f}")
assert ci['date_window'] == '2027-01-01 to 2027-12-31'
assert ci['timezone'] == 'Europe/Zurich' and ci['currency'] == 'CHF'
assert ci['city_slug'] == 'geneva-ch'
assert len(ci['events']) == len(ev['events']), 'city_input/events list length mismatch'
ci_ids = {x['event_id'] for x in ci['events']}
if ci_ids != set(ev_ids):
    fails.append('city_input/events and events.json event_id sets differ')

print('GATE2 field checks:', 'PASS (0 missing)' if not fails else 'FAIL')
for f in fails:
    print('  -', f)
sys.exit(1 if fails else 0)
