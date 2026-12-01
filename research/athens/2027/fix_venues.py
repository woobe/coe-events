import json
from pathlib import Path
p = Path(__file__).resolve().parent / 'venues.raw.json'
V = json.loads(p.read_text())
for v in V:
    if v['closing_time'] == '24:00':
        v['closing_time'] = '23:59'
    if v['cost_basis'] == 'unknown':
        v['cost_rate_unit'] = 'unknown'
    if v['name'] == 'ViOS — Green Rooftop, Autograph Marousi':
        v['verification_question_kinds'] = ['cost_unknown', 'capacity', 'screen', 'wifi', 'availability', 'event_window']
        v['verification_questions'] = [
            'Confirm the 2027 hire fee for the Green Rooftop.',
            'Confirm whether the Rooftop can hold 50 people; the page prints a capacity of up to 40.',
            'Confirm what screen and sound equipment is available outdoors on the Rooftop.',
            'Confirm whether guest Wi-Fi reaches the Rooftop.',
            'Confirm Saturday availability and a wet-weather alternative.',
            'Confirm whether a 09:00 start and a 21:00 finish are possible.']
p.write_text(json.dumps(V, ensure_ascii=False, indent=1))
print('fixed', len(V))
