import json
from pathlib import Path
p = Path(__file__).resolve().parent / 'city_input.json'
d = json.loads(p.read_text())
qs = d['open_questions']
def repl(i, prefix, new):
    qs[i] = new

for i, q in enumerate(qs):
    if q.startswith('Catering is answered on'):
        qs[i] = ('Catering is answered on 17 of 23 records (12 in_house_available, 5 in_house_only): the museum and hotel records by an '
                 'explicit operator rule or banquet route, the co-working and conference rooms by a listed catering option. Food delivery is '
                 'unknown on all 23. Alcohol is unknown on all 23: no Athens venue page captured here publishes an alcohol rule for a rented room.')
    if q.startswith('Screen is confirmed'):
        qs[i] = ('Screen is confirmed on 16 rooms and Wi-Fi on 13. Recording suitability is confirmed_good on one room (Theocharakis Auditorium: '
                 '"livestreaming, recording, and video facilities") and likely_good on four (Cycladic Auditorium, Technopolis INNOVATHENS, '
                 'Technopolis Gasholder 1, Piraeus Orange Hall); it is unknown on the other 18.')
p.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print('patched', len(qs))
