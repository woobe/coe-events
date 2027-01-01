import json
for f in ('city_input.json', 'events.json', 'calendar_conflicts.json'):
    json.load(open(f))
print('JSON parse: all 3 OK')
