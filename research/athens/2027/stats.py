import json
from pathlib import Path
from collections import Counter, OrderedDict

BASE = Path(__file__).resolve().parent
V = json.loads((BASE / 'venues.raw.json').read_text())
S = json.loads((BASE / 'venues.shortlist.json').read_text())
C = json.loads((BASE / 'communities.raw.json').read_text())
K = json.loads((BASE / 'calendar_conflicts.json').read_text())
P = json.loads((BASE / 'photos.raw.json').read_text())

CLUSTER = OrderedDict([
 ('Koukaki / Acropolis', ['MEROPION (COCO-MAT Athens BC) — Event Venue', 'This is Loco — Ground Floor']),
 ('Syntagma / Kolonaki', ['Museum of Cycladic Art — Auditorium', 'Museum of Cycladic Art — Private Gallery',
                          'Museum of Cycladic Art — Cycladic Café', 'Museum of Cycladic Art — Educational Lab',
                          'B & M Theocharakis Foundation — Auditorium', 'B & M Theocharakis Foundation — Reception Hall']),
 ('Ilisia (Vas. Sofias axis)', ['Golden Age Hotel — Sapfo', 'Golden Age Hotel — Erato']),
 ('Psirri / Omonia / Patission', ['Impact Hub Athens — Open Space', 'Impact Hub Athens — Hub Deck',
      'Impact Hub Athens — Garden', 'Impact Hub Athens — Workshop Room', 'Athens Meeting Rooms — Agora Lounge',
      'Athens Meeting Rooms — Halls 2 & 3', 'Athens Capital Business Center — Conference Hall (3rd Septemvriou)']),
 ('Gazi / Kerameikos', ['Technopolis City of Athens — INNOVATHENS Ground Floor',
                        'Technopolis City of Athens — Gasholder 1 Auditorium "Miltiadis Evert"']),
 ('Marousi', ['ViOS — Lounge, Autograph Marousi', 'ViOS — Green Rooftop, Autograph Marousi']),
 ('Piraeus', ['Piraeus Business Center — Orange Conference Hall']),
])
# ViOS Downtown Hall sits in the centre but belongs to the Marousi operator set; record it separately.
CLUSTER_LABEL = {}
for k, names in CLUSTER.items():
    for n in names:
        CLUSTER_LABEL[n] = k
CLUSTER_LABEL['ViOS — Downtown Hall'] = 'Syntagma / Kolonaki (Fidiou St)'

def tier_of(name):
    for t in ('eligible', 'shortlist_ready', 'lead'):
        for v in S[t]:
            if v['name'] == name:
                return t
    return '?'

print('venues', len(V), 'shortlist', len(S['shortlist_ready']), 'lead', len(S['lead']), 'eligible', len(S['eligible']))
per = Counter()
for v in V:
    per[(CLUSTER_LABEL.get(v['name'], 'unmapped'), tier_of(v['name']))] += 1
for cl in CLUSTER:
    s = sum(per[(cl, t)] for t in ('shortlist_ready', 'lead', 'eligible'))
    print(f'{cl:32} total {s:2}  shortlist_ready {per[(cl,"shortlist_ready")]}  lead {per[(cl,"lead")]}')
print('downtown extra', per[('Syntagma / Kolonaki (Fidiou St)', 'shortlist_ready')])
print('priced', sum(1 for v in V if v['estimated_cost_usd'] is not None), 'unpriced', sum(1 for v in V if v['estimated_cost_usd'] is None))
print('cost_basis', Counter(v['cost_basis'] for v in V))
print('window', Counter(v['event_window_status'] for v in V))
print('hours printed', sum(1 for v in V if v['opening_hours']))
print('transit sources', sum(1 for v in V if 'minutes' in v['evidence']['observed_facts'] or 'Metro stations' in v['evidence']['observed_facts']))
print('transit named', sum(1 for v in V if 'Panepistimiou' in v['evidence']['observed_facts'] or 'Panepistimio' in v['evidence']['observed_facts']))
print('screen', Counter(v['screen_status'] for v in V))
print('wifi', Counter(v['wifi_status'] for v in V))
print('recording', Counter(v['recording_suitability'] for v in V))
print('catering', Counter(v['catering_policy'] for v in V))
print('delivery', Counter(v['evidence']['decision_checks']['food_delivery']['state'] for v in V))
print('alcohol', Counter(v['evidence']['decision_checks']['alcohol']['state'] for v in V))
cap = [v['capacity_comfortable'] for v in V]
print('capacity min/max', min(cap), max(cap), 'at or near 50 (40-60)', sum(1 for c in cap if 40 <= c <= 60))
print('communities', len(C), Counter(c['activity_status'] for c in C), 'with contact', sum(1 for c in C if c['contact_info']))
print('calendar rows', len(K), Counter(k['kind'] for k in K))
print('photos imaged', len(P['venues']), sum(len(x) for x in P['venues'].values()), 'without', len(P['rooms_without_image']))
print('coords', sum(1 for v in V if v['latitude'] is not None), '/', len(V))
