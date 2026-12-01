import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
p = BASE / 'reviewed-inputs.json'
d = json.loads(p.read_text())

d['notes'] = ('Research-only bundle. No store build, page render, publish, git operation or '
              'memory_bank edit was performed. Venue records 23, communities 11, calendar rows 6. '
              'Every count in evidence_summary.md is recomputed from these JSON files.')

gaps = d['declared_gaps']
coords_old = 'Coordinates are geocoder matches, not doors: 21 of 23 are Photon address or venue points and two are street centroids (Patmou 14 Marousi; Ag. Dimitriou 41 Piraeus).'
coords_new = ('Coordinates are geocoder matches, not doors: 20 of the 23 records resolved to a Photon '
              'address or venue point and three records across two addresses to a street centroid '
              '(Patmou 14 Marousi; Ag. Dimitriou 41 Piraeus, which carries two rooms).')
assert coords_old in gaps
gaps[gaps.index(coords_old)] = coords_new

exarchia = ('Exarchia has no venue record: no Exarchia operator prints a headcount at ~50. Checked '
            '2026-12-01 - PreLab (Tzortz 11) prints two ~80 m2 event rooms and "Event hosting from EUR 400" '
            'with free Wi-Fi and a 9-minute walk from Omonia metro but no capacity; Stone Soup '
            '(Charilaou Trikoupi 18) prints Zefyros at "up to 30 people", below the brief, and a rooftop '
            'with no figure; The Cube Athens and Seed Athens do not resolve. Declared gap, not an omission.')
suihub = ('SuiHub Athens is a community record, not a room: suihubathens.io prints a free coworking lounge '
          'open Monday-Friday 10:00-19:00 and a bookable "Launchpad" meeting room in 30-minute to 2-hour '
          'slots, but no headcount and no room-day rate, and its hours do not cover 09:00-21:00.')
idx = next(i for i, g in enumerate(gaps) if g.startswith('Five operator lanes are blocked'))
gaps[idx + 1:idx + 1] = [exarchia, suihub]

label_old = 'Communities — Meetup, Luma, AI Tinkerers, Mindstone, GDG and Startup Grind pages (10 URLs listed in captures/INDEX.md)'
for s in d['sources']:
    if s['label'] == label_old:
        s['label'] = ('Communities — Meetup, Luma, AI Tinkerers, Mindstone, GDG, Startup Grind and '
                      'SuiHub pages (11 URLs listed in captures/INDEX.md)')
d['sources'].append({'label': 'SuiHub Athens — hub site, events calendar, coworking and Launchpad room',
                     'url': 'https://suihubathens.io/events'})
d['sources'].append({'label': 'Exarchia lane (declared gap) — PreLab and Stone Soup operator pages',
                     'url': 'https://www.prelab.gr/'})

p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
print('gaps', len(gaps), 'sources', len(d['sources']))
