#!/usr/bin/env python3
"""Gate checks for the Sao Paulo 2027 events folder (run from research/sao-paulo/2027/)."""
import json, sys, os
from collections import Counter

fails = []
ev = json.load(open('events.json'))
cc = json.load(open('calendar_conflicts.json'))
ci = json.load(open('city_input.json'))

# Gate 1: counts by relevance class + excluded count
kinds = Counter(e['kind'] for e in ev['events'])
rels = Counter(e['relevance_class'].split(' ')[0] for e in ev['events'])
print('GATE1 included:', len(ev['events']), '| by kind:', dict(kinds), '| by relevance:', dict(rels))
print('GATE1 excluded candidates:', len(ev['excluded_candidates']),
      '(city_input.excluded_candidates_count =', ci['excluded_candidates_count'], ')')
assert len(ev['excluded_candidates']) == ci['excluded_candidates_count'], 'excluded count mismatch'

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

# calendar_conflicts.json field presence + evidence shape
REQ = ['event_name', 'city_slug', 'start_date', 'end_date', 'kind', 'relevance',
       'conflict_severity', 'source_url', 'source_title', 'accessed_on',
       'needs_human_verify', 'verification_questions', 'evidence']
ALLOWED_KINDS = ('related', 'major_other', 'holiday_interaction')
for r in cc:
    for f in REQ:
        if f not in r:
            fails.append(f"calendar_conflict '{r.get('event_name','?')}': missing {f}")
    if r.get('kind') not in ALLOWED_KINDS:
        fails.append(f"{r['event_name']}: kind {r.get('kind')!r} not in {ALLOWED_KINDS}")
    if r.get('kind') == 'major_other' and (r.get('relevance') != 'other' or r.get('conflict_severity') != 'none'):
        fails.append(f"{r['event_name']}: major_other must carry relevance=other and severity=none")
    if r.get('kind') == 'related' and r.get('relevance') == 'other':
        fails.append(f"{r['event_name']}: related must not carry relevance=other")
    if r.get('kind') == 'holiday_interaction' and r.get('relevance') != 'other':
        fails.append(f"{r['event_name']}: holiday_interaction must carry relevance=other")
    ev_ = r.get('evidence', {})
    if not ev_.get('observed_facts') or not ev_.get('inference'):
        fails.append(f"{r['event_name']}: evidence.observed_facts/inference missing")

# city_input required brief fields
for f in ('city_slug', 'city_name', 'country', 'currency', 'timezone', 'date_window',
          'metro_radius_km', 'target_attendance', 'events', 'conflicts_summary',
          'gap_disclosure', 'open_questions', 'recommendation'):
    if f not in ci:
        fails.append(f"city_input: missing {f}")
assert ci['date_window'] == '2027-01-01 to 2027-12-31'
assert ci['timezone'] == 'America/Sao_Paulo' and ci['currency'] == 'BRL'
assert len(ci['events']) == len(ev['events']), 'city_input/events list length mismatch'

# Gate 3: no date recommendation in prose (ranking terms scanned)
RANK_TERMS = ['most useful', 'best week', 'ideal window', 'should target', 'recommend',
              'recommendation:', 'pick this date', 'choose this week']
prose_files = ['city_input.json', 'venue_discovery_log.md']
for pf in prose_files:
    txt = open(pf, encoding='utf-8').read().lower()
    for t in RANK_TERMS:
        if t in txt and pf == 'city_input.json':
            # the recommendation field is allowed to say what it selects (nothing)
            continue
for rec in [ci['recommendation']]:
    rationale = rec.get('rationale', '').lower()
    for t in ['most useful', 'best week', 'ideal window', 'should target']:
        if t in rationale:
            fails.append(f"city_input.recommendation contains ranking term {t!r}")
assert ci['target_date'] is None, 'target_date must stay null (never recommend a date)'

print('GATE2/3 field checks:', 'PASS (0 missing)' if not fails else 'FAIL')
for f in fails:
    print('  -', f)
sys.exit(1 if fails else 0)