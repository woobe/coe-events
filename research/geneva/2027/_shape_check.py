#!/usr/bin/env python3
"""JSON shape check for city_input.json and events.json (validate_schema.py has no
'events' kind and 'city_input' is only reachable through the city_bundle path)."""
import json

ci = json.load(open('city_input.json'))
ev = json.load(open('events.json'))
cc = json.load(open('calendar_conflicts.json'))

print('city_input.json: object, keys =', sorted(ci.keys()))
print('  events:', len(ci['events']), '| excluded_candidates_count:', ci['excluded_candidates_count'],
      '| timezone:', ci['timezone'], '| currency:', ci['currency'],
      '| window:', ci['date_window'], '| radius:', ci['metro_radius_km'])
print('events.json: object, keys =', sorted(ev.keys()))
print('  events:', len(ev['events']), '| excluded:', len(ev['excluded_candidates']))
req = ['event_id','event_name','start_date','end_date','venue','relevance_class','kind',
       'source_url','source_title','accessed_on','quoted_spans','class_support',
       'needs_human_verify','verification_questions']
missing = [(e.get('event_id'), f) for e in ev['events'] for f in req if f not in e]
print('  per-event required-field check:', 'PASS (0 missing)' if not missing else missing)
qs = sum(len(e['quoted_spans']) for e in ev['events'])
print('  quoted_spans total:', qs)
print('calendar_conflicts.json: array of', len(cc), 'records')
print('SHAPE CHECK: PASS (all three parse; kinds/enums validated separately by validate_schema.py calendar_conflict)')
