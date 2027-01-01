#!/usr/bin/env python3
"""Gate checks for the Shenzhen 2027 events folder (run from research/shenzhen/2027/).

Rio/Sao Paulu precedent shape, adapted to this city's manager-verified untouched state:
  - city_input.json is the light run-a shape (no events / excluded_candidates_count /
    conflicts_summary / gap_disclosure / timezone keys), so those comparisons are
    reported as NOTEs, not asserts.
  - calendar_conflicts.json carries one untouched record (CITE 2027, kind=related +
    relevance=other) which validate_schema.py calendar_conflict flags under the
    kind_relevance rule; that is reported as a NOTE, not a gate failure.

  GATE 1  included/excluded counts by kind and relevance class
  GATE 2  every event carries source_url + accessed_on + quoted_spans with capture
          paths that exist; dates inside the 2027 window; every excluded candidate
          carries name + listed_dates + reason
  GATE 2b calendar_conflicts field presence + kind rules + evidence shape;
          communities: every record carries a contact route + evidence
  GATE 2c city_input brief fields + window + null target_date/recommendation
  GATE 3  no date recommendation in prose (ranking terms scanned in the discovery logs)
"""
import json, sys, os
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
fails = []
notes = []

ev = json.load(open(os.path.join(BASE, 'events.json')))
cc = json.load(open(os.path.join(BASE, 'calendar_conflicts.json')))
ci = json.load(open(os.path.join(BASE, 'city_input.json')))
com = json.load(open(os.path.join(BASE, 'communities.raw.json')))

# ---- GATE 1 counts
kinds = Counter(e['kind'] for e in ev['events'])
rels = Counter(e['relevance_class'].split(' ')[0] for e in ev['events'])
print('GATE1 included:', len(ev['events']), '| by kind:', dict(kinds), '| by relevance:', dict(rels))
print('GATE1 excluded candidates:', len(ev['excluded_candidates']),
      '| excluded sources:', len(ev.get('excluded_sources', [])))
if 'excluded_candidates_count' in ci:
    assert len(ev['excluded_candidates']) == ci['excluded_candidates_count'], 'excluded count mismatch'
else:
    notes.append('city_input.json carries no excluded_candidates_count (light run-a shape, '
                 'untouched); the excluded count is reported from events.json only.')

# ---- GATE 2 events field checks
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
        if not os.path.exists(os.path.join(BASE, q.get('capture', ''))):
            fails.append(f"{e['event_id']}: capture path missing on disk: {q.get('capture')}")
    for d in (e.get('start_date'), e.get('end_date')):
        if not (d and '2027-01-01' <= d <= '2027-12-31'):
            fails.append(f"{e['event_id']}: date {d!r} outside the 2027 window")
for x in ev['excluded_candidates']:
    for f in ('name', 'listed_dates', 'reason'):
        if not x.get(f):
            fails.append(f"excluded candidate '{x.get('name','?')}': missing {f}")

# ---- GATE 2b calendar_conflicts (field presence; full validation via validate_schema.py)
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
        notes.append(f"{r['event_name']}: kind=related with relevance=other — validate_schema.py "
                     "calendar_conflict kind_relevance reserves 'other' for major_other; the record "
                     "is manager-verified untouched state, so this is a NOTE, not a gate failure.")
    ev_ = r.get('evidence', {})
    if not ev_.get('observed_facts') or not ev_.get('inference'):
        fails.append(f"{r['event_name']}: evidence.observed_facts/inference missing")

# ---- GATE 2b communities: every record carries a contact route + evidence
for c in com:
    label = c.get('group_name', '?')
    for f in ('group_name', 'city_slug', 'contact_info', 'evidence', 'needs_human_verify'):
        if f not in c:
            fails.append(f"community '{label}': missing {f}")
    ci_ = c.get('contact_info') or {}
    if not (ci_.get('url') or ci_.get('label')):
        fails.append(f"community '{label}': contact_info without url/label")
    if c.get('city_slug') != 'shenzhen-cn':
        fails.append(f"community '{label}': city_slug {c.get('city_slug')!r} != 'shenzhen-cn'")
    ev_ = c.get('evidence') or {}
    if not ev_.get('observed_facts') or not ev_.get('inference'):
        fails.append(f"community '{label}': evidence.observed_facts/inference missing")

# ---- GATE 2c city_input brief fields (this city's light shape)
for f in ('city_slug', 'city_name', 'country', 'currency', 'currency_assumptions',
          'budget_usd', 'target_attendance', 'target_date', 'date_window',
          'workflow_phase', 'research_completed_on', 'recommendation',
          'holiday_and_school_context_note', 'open_questions'):
    if f not in ci:
        fails.append(f"city_input: missing {f}")
assert ci['city_slug'] == 'shenzhen-cn', 'city_slug mismatch'
dw = ci['date_window']
assert dw.get('start') == '2027-01-01' and dw.get('end') == '2027-12-31', 'date_window mismatch'
assert ci['currency'] == 'CNY', 'currency mismatch'
assert ci['budget_usd'] == 5000.0 and ci['target_attendance'] == 50, 'brief numbers mismatch'
assert ci['target_date'] is None, 'target_date must stay null (never recommend a date)'
assert ci['recommendation'] is None, 'recommendation must stay null (no date is recommended)'

# ---- GATE 3 no date recommendation in prose
RANK_TERMS = ['most useful', 'best week', 'ideal window', 'should target', 'recommend',
              'recommendation:', 'pick this date', 'choose this week']
for pf in ('venue_discovery_log.md', 'community_discovery_log.md'):
    p = os.path.join(BASE, pf)
    if not os.path.exists(p):
        continue
    txt = open(p, encoding='utf-8').read().lower()
    for t in RANK_TERMS:
        if t in txt:
            fails.append(f"{pf}: contains ranking term {t!r}")

print('GATE2/3 field checks:', 'PASS (0 missing)' if not fails else 'FAIL')
for f in fails:
    print('  -', f)
for n in notes:
    print('  NOTE:', n)
sys.exit(1 if fails else 0)
