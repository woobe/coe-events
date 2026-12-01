"""Data check (no render): the US tab's calendar model now carries the NYCPS rows."""
import json
import sys

sys.path.insert(0, '/home/joe/.hermes/skills/plan-event/scripts')
import city_calendar as cc  # noqa: E402

store = json.load(open('/home/joe/repo_dev/coe-events/research/new-york/city/city.json'))
countries = cc.spans_countries(store)
print('countries', [c['id'] for c in countries])
for config in countries:
    if config['id'] != 'us':
        continue
    entries = cc._spans_entries(store, config)
    school = [e for e in entries if e.get('class') == 'school']
    print('US entries', len(entries), 'school', len(school))
    for e in sorted(school, key=lambda x: x['start']):
        print(' ', e['start'], e['end'], e['name'], '|', e.get('detail'),
              '| flagged', e.get('flagged'), '| keys', sorted(e))
    summer = [e for e in school if 'Summer' in e['name']]
    if not summer:
        raise SystemExit('FAIL: no summer entry on the US tab')
    entry = summer[0]
    assert str(entry['start']) == '2027-06-29' and str(entry['end']) == '2027-09-06', entry
    print('summer OK', entry['start'], entry['end'])
