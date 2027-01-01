#!/usr/bin/env python3
"""Gate checks for the Santiago 2027 events folder (run from research/santiago/2027/)."""
import json, sys, os
from collections import Counter

fails = []
ev = json.load(open('events.json'))
cc = json.load(open('calendar_conflicts.json'))
ci = json.load(open('city_input.json'))

# Gate 1: counts by relevance class + excluded count
kinds = Counter(e['kind'] for e in ev['events'])
rels = Counter(e['relevance_class'].split(' (')[0] for e in ev['events'])
print('GATE1 included:', len(ev['events']), '| by kind:', dict(kinds), '| by relevance:', dict(rels))
print('GATE1 excluded candidates:', len(ev['excluded_candidates']), '(city_input.excluded_candidates_count =', ci['excluded_candidates_count'], ')')
assert len(ev['excluded_candidates']) == ci['excluded_candidates_count'], 'excluded count mismatch'

# Gate 2: every event has source_url + accessed_on + quoted_spans with capture paths that exist
for e in ev['events']:
    for f in ('event_id', 'event_name', 'start_date', 'end_date', 'venue',
              'relevance_class', 'kind', 'source_url', 'source_title', 'accessed_on'):
        if not e.get(f):
            fails.append("%s: missing %s" % (e.get('event_id', '?'), f))
    qs = e.get('quoted_spans') or []
    if not qs:
        fails.append("%s: no quoted_spans" % e['event_id'])
    for q in qs:
        if not q.get('quote'):
            fails.append("%s: empty quote in %s" % (e['event_id'], q.get('capture')))
        if not os.path.exists(q.get('capture', '')):
            fails.append("%s: capture path missing on disk: %s" % (e['event_id'], q.get('capture')))
    for f in ('source_url', 'source_title', 'accessed_on'):
        if f not in e:
            fails.append("%s: calendar record lacks %s" % (e['event_id'], f))

# calendar_conflicts.json schema-2.4 field presence (full validation via validate_schema.py)
REQ = ['event_name', 'city_slug', 'start_date', 'end_date', 'kind', 'relevance',
       'conflict_severity', 'source_url', 'source_title', 'accessed_on',
       'needs_human_verify', 'verification_questions', 'evidence']
for r in cc:
    for f in REQ:
        if f not in r:
            fails.append("calendar_conflict '%s': missing %s" % (r.get('event_name', '?'), f))
    if r.get('kind') == 'major_other' and (r.get('relevance') != 'other' or r.get('conflict_severity') != 'none'):
        fails.append("%s: major_other must carry relevance=other and severity=none" % r['event_name'])
    if r.get('kind') == 'related' and r.get('relevance') == 'other':
        fails.append("%s: related must not carry relevance=other" % r['event_name'])
    ev_ = r.get('evidence', {})
    if not ev_.get('observed_facts') or not ev_.get('inference'):
        fails.append("%s: evidence.observed_facts/inference missing" % r['event_name'])

# city_input required brief fields
for f in ('city_slug', 'city_name', 'country', 'currency', 'timezone', 'date_window',
          'metro_radius_km', 'target_attendance', 'events', 'conflicts_summary',
          'gap_disclosure', 'open_questions', 'recommendation'):
    if f not in ci:
        fails.append('city_input: missing %s' % f)
assert ci['date_window'] == '2027-01-01 to 2027-12-31'
assert ci['timezone'] == 'America/Santiago' and ci['currency'] == 'CLP'
assert ci['city_slug'] == 'santiago-cl'
assert len(ci['events']) == len(ev['events']), 'city_input/events list length mismatch'

# Gap disclosure must exist and name the empty periods
gd = ev['gap_disclosure']
for f in ('searched_on', 'period_gaps', 'crypto_lane_gap', 'searches_performed', 'sites_fetched'):
    if f not in gd:
        fails.append('gap_disclosure: missing %s' % f)
assert gd['period_gaps'].get('2027-02-01..28'), 'February gap not disclosed'
assert gd['period_gaps'].get('2027-08-01..31'), 'August gap not disclosed'
assert gd['period_gaps'].get('2027-10-01..31'), 'October gap not disclosed'
assert gd['period_gaps'].get('2027-12-01..31'), 'December gap not disclosed'

print('GATE2 field checks:', 'PASS (0 missing)' if not fails else 'FAIL')
for f in fails:
    print('  -', f)
sys.exit(1 if fails else 0)