import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
V = json.loads((BASE / 'venues.raw.json').read_text())
P = json.loads((BASE / 'photos.raw.json').read_text())
K = json.loads((BASE / 'calendar_conflicts.json').read_text())
C = json.loads((BASE / 'communities.raw.json').read_text())
G = json.loads((BASE / 'captures/geo/summary.json').read_text())

KEY = {
 'Museum of Cycladic Art — Auditorium': 'cycladic', 'Museum of Cycladic Art — Private Gallery': 'cycladic',
 'Museum of Cycladic Art — Cycladic Café': 'cycladic', 'Museum of Cycladic Art — Educational Lab': 'cycladic',
 'B & M Theocharakis Foundation — Auditorium': 'thf', 'B & M Theocharakis Foundation — Reception Hall': 'thf',
 'Impact Hub Athens — Open Space': 'impacthub', 'Impact Hub Athens — Hub Deck': 'impacthub',
 'Impact Hub Athens — Garden': 'impacthub', 'Impact Hub Athens — Workshop Room': 'impacthub',
 'Athens Meeting Rooms — Agora Lounge': 'amr_athinas', 'Athens Meeting Rooms — Halls 2 & 3': 'amr_athinas',
 'Athens Capital Business Center — Conference Hall (3rd Septemvriou)': 'capital_bc',
 'Technopolis City of Athens — INNOVATHENS Ground Floor': 'technopolis',
 'Technopolis City of Athens — Gasholder 1 Auditorium "Miltiadis Evert"': 'technopolis',
 'ViOS — Downtown Hall': 'vios_downtown', 'ViOS — Lounge, Autograph Marousi': 'vios_marousi',
 'ViOS — Green Rooftop, Autograph Marousi': 'vios_marousi',
 'Piraeus Business Center — Orange Conference Hall': 'piraeus_bc',
 'MEROPION (COCO-MAT Athens BC) — Event Venue': 'meropion', 'This is Loco — Ground Floor': 'loco',
 'Golden Age Hotel — Sapfo': 'golden_age', 'Golden Age Hotel — Erato': 'golden_age',
}

coords = {}
for v in V:
    g = G[KEY[v['name']]]
    coords[v['name']] = {
        'latitude': v['latitude'], 'longitude': v['longitude'],
        'tier': g.get('tier'),
        'tier_note': ('Photon (OpenStreetMap) geocoder match on the printed address. address_point = house-number/venue match; '
                      'street_centroid = street match with no house number. Never a building or door pin.'),
        'matched_address': g.get('matched'),
        'query': g.get('query'),
        'geocoder': 'Photon (https://photon.komoot.io)',
        'response': f"captures/geo/{KEY[v['name']]}.json",
        'confidence': 'address' if g.get('tier') == 'address_point' else 'street',
    }

gaps = [
 'No 2027 availability, hold or quote exists anywhere in this package. Every record carries an availability question; nothing is a booking.',
 'No venue publishes a room-day price. All 23 records are cost_basis unknown, so the package cannot test the USD 5,000 soft budget against a real rate. The only printed money is hourly meeting-room floor pricing (Athens Meeting Rooms "from 20€/hr"; ViOS 20€/hr Downtown and 25€/hr Marousi with a four-hour billing cap) and a per-hour basis without an amount at Athens Capital Business Center ("€ + ΦΠΑ / την ώρα"). Piraeus Business Center prints "By arrangement ... From 4 hours".',
 'Only four records print a hire window: Athens Meeting Rooms (both rooms) prints 08:00-24:00 and covers 09:00-21:00; Piraeus Business Center prints Monday-Friday 09:00-17:00 and covers the 8-hour fallback only; This is Loco prints a 16:00 weekday close. The other 19 are unknown.',
 'Only three records name a transit stop on their own page: Athens Meeting Rooms Agora Lounge and Halls 2 & 3 ("Panepistimiou - 6 minutes / Monastiraki - 8 minutes") and ViOS Downtown ("5 minutes away from the Panepistimio or Omonia stop"). The other 20 carry an explicit per-record unknown; no stop is inferred from an address, including Technopolis beside Kerameikos.',
 'Alcohol is unknown on all 23 records and food delivery on all 23: no captured page publishes either rule for a rented room. The Greek licensing route was not captured, so no licence, fee or filing window is cited.',
 'Five operator lanes are blocked: the Acropolis Museum (Cloudflare "Just a moment" on curl and on the headless shell), Benaki Museum Pireos 138, Onassis Stegi, SNFCC and Zappeion (HTTP 403). The Acropolis Museum auditorium (204 seats) and Benaki Pireos amphitheatre (300 seats) are declared gaps rather than records.',
 'Exarchia has no venue record: no Exarchia operator prints a headcount at ~50. Checked 2026-12-01 - PreLab (Tzortz 11) prints two ~80 m2 event rooms and "Event hosting from EUR 400" with free Wi-Fi and a 9-minute walk from Omonia metro but no capacity; Stone Soup (Charilaou Trikoupi 18) prints Zefyros at "up to 30 people", below the brief, and a rooftop with no figure; The Cube Athens and Seed Athens do not resolve. Declared gap, not an omission.',
 'SuiHub Athens is a community record, not a room: suihubathens.io prints a free coworking lounge open Monday-Friday 10:00-19:00 and a bookable "Launchpad" meeting room in 30-minute to 2-hour slots, but no headcount and no room-day rate, and its hours do not cover 09:00-21:00.',
 'Coordinates are geocoder matches, not doors: 20 of the 23 records resolved to a Photon address or venue point and three records across two addresses to a street centroid (Patmou 14 Marousi; Ag. Dimitriou 41 Piraeus, which carries two rooms).',
 'Photos are thin: 3 operator images across 3 rooms (2 interiors, 1 unstated view kind); 20 rooms have no image that identifies the room.',
 'No community is graded active: eight of the eleven saved pages expose no dated event row in the saved HTML (the five Meetup pages, AI Tinkerers, Startup Grind and Mindstone), and the three pages that do carry dated rows (Athens Python Meetup 2026-12-02 via Luma; GDG Athens DevFest 2026-12-12; SuiHub Athens December 2026) are dated after the research access date. All eleven are intermittent with a precise in-person question.',
 'Calendar: six organiser-dated 2027 rows. The Athens Authentic Marathon 2027 is widely reported for 13-14 November but the organiser page printed no 2027 date, so no row is asserted; no 2027 WordCamp, Athens Jazz or Release Athens date, and no 2027 Web3 conference date, was captured from an organiser page.',
 'The registry GR:attica lane is the 2026/27 school year; the 2027/28 breaks are unpublished, so September-December 2027 school effects are unknown.',
 'No closed venue was recorded: no captured Athens operator announced a closure, and that absence is not evidence that none exists.',
 'No aggregator evidence is used as a record source. Marketplace pages (Hire Space, Cvent, myvenue) were used only to discover operator domains; every record cites the operator page or its own PDF in captures/.',
]

sources = [
 {'label': 'Museum of Cycladic Art — venue hire, corporate-events brochure and AV annex', 'url': 'https://cycladic.gr/en/diathesi-choron/'},
 {'label': 'B & M Theocharakis Foundation — venue hire', 'url': 'https://thf.gr/en/venue-hire'},
 {'label': 'Impact Hub Athens — spaces, event spaces and booking', 'url': 'https://athens.impacthub.net/our-spaces?lang=en'},
 {'label': 'Athens Meeting Rooms — Agora Lounge, Halls 2 & 3 and booking page', 'url': 'https://www.athensmeetingrooms.com/agora'},
 {'label': 'Athens Capital Business Center — meeting rooms', 'url': 'https://capitalbusinesscenter.gr/meeting-rooms/'},
 {'label': 'Technopolis City of Athens — event venues for lease (catalogue)', 'url': 'https://athens-technopolis.gr/images/etairikos_katalogos/ETAIRIKOS_105X210_ENG_2024.pdf'},
 {'label': 'ViOS — event spaces', 'url': 'https://vios.gr/event-spaces/'},
 {'label': 'Piraeus Business Center — conference hall', 'url': 'https://serviced-office.gr/services/conference-hall/?lang=en'},
 {'label': 'MEROPION — details and services', 'url': 'https://www.meropion.com/services'},
 {'label': 'The Golden Age Hotel — conferences and events', 'url': 'https://hotelgoldenage.com/el/athens-synedria-ekdiloseis/'},
 {'label': 'This is Loco — events', 'url': 'https://www.thisisloco.gr/events-page/'},
 {'label': 'Communities — Meetup, Luma, AI Tinkerers, Mindstone, GDG, Startup Grind and SuiHub pages (11 URLs listed in captures/INDEX.md)', 'url': 'https://www.meetup.com/open-coffee-athens/'},
 {'label': 'Calendar — EACL 2027, Devoxx Greece 2027, HAICAI 2027, Athens SEO 2027, Panathēnea 2027, ECAI 2027', 'url': 'https://ecai2027.org/'},
 {'label': 'Coordinates — Photon (OpenStreetMap) geocoder, per-address queries in captures/geo/', 'url': 'https://photon.komoot.io/api/'},
 {'label': 'Holidays — plan-event registry sha256 a76f6ff1c13ce486ffcb1a6f61daf586644cb318e23c22835b0648a0c2ae9aa5 (read-only; GR and GR:attica rows only)', 'url': 'https://github.com/woobe/hermes-skills'},
 {'label': 'SuiHub Athens — hub site, events calendar, coworking and Launchpad room', 'url': 'https://suihubathens.io/events'},
 {'label': 'Exarchia lane (declared gap) — PreLab and Stone Soup operator pages', 'url': 'https://www.prelab.gr/'},
]

reviewed = {
 'city_slug': 'athens-gr',
 'schema_version': '2.4',
 'holiday_registry': {
   'host_jurisdiction_id': 'GR:attica',
   'public_jurisdiction_id': 'GR',
   'federal_jurisdiction_id': 'GR',
   'edition_note': ('plan-event holiday registry, installed copy read 2026-12-01, sha256 '
                    'a76f6ff1c13ce486ffcb1a6f61daf586644cb318e23c22835b0648a0c2ae9aa5, read-only; GR public and GR:attica school rows only. '
                    'GR attests 2027-01-01..2028-01-07 in one coverage row. GR:attica attests 2026-09-01..2027-06-21 and 2027-06-22..2027-08-31; '
                    '2027-09-01..2028-01-07 is an audited unpublished unknown (no 2027/28 operation circular at access).'),
 },
 'venue_coordinates': coords,
 'photos': P['venues'],
 'declared_gaps': gaps,
 'sources': sources,
 'local_requirements': {
   'access': 'Seven records print an accessibility statement (Cycladic Museum: "All Museum areas are friendly and accessible to people with mobility disabilities" across its four rooms; Impact Hub Athens Hub Deck and Workshop Room: "accessible and friendly for people with mobility disabilities"; Technopolis catalogue: "accessibility for the disabled persons"). The other 16 records print none; that is an unprinted field, not an assumed no, and it stays a verification question at booking.',
   'alcohol': 'Alcohol is an event-licence question. No captured Athens venue page publishes a room-level alcohol rule, so all 23 records are unknown; the Greek licensing authority route was not captured and no permission is claimed.',
   'food': 'Catering rules are operator-specific: 5 in_house_only records (Cycladic Museum exclusive Begnis Catering; This is Loco own kitchen) and 12 in_house_available records (co-working, conference and hotel rooms that list catering as an option). Food delivery is never printed and is unknown on all 23.',
   'insurance': 'No captured Athens operator published a liability-insurance or deposit rule for a room hire; that is an open question for the booking stage rather than a researched fact.',
 },
 'event_context': {
   'dated_2027_rows': len(K),
   'related_rows': sum(1 for k in K if k['kind'] == 'related'),
   'major_other_rows': sum(1 for k in K if k['kind'] == 'major_other'),
   'note': ('Five topic-and-audience rows (ECAI, Devoxx Greece, EACL, Athens SEO, HAICAI) and one logistics row (Panathēnea). '
            'The Athens Authentic Marathon 2027 is unasserted because the organiser page printed no 2027 date.'),
 },
 'notes': ('Research-only bundle. No store build, page render, publish, git operation or memory_bank edit was performed. '
           f'Venue records {len(V)}, communities {len(C)}, calendar rows {len(K)}. Every count in evidence_summary.md is recomputed from these JSON files.'),
}
(BASE / 'reviewed-inputs.json').write_text(json.dumps(reviewed, ensure_ascii=False, indent=1) + '\n')
print('reviewed-inputs written; coord keys', len(coords))
