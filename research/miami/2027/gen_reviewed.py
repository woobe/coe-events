import json
from pathlib import Path

base = Path('.')
venues = json.loads((base / 'venues.raw.json').read_text())
coords = {}
geofile = {
    '101 West Flagler Street, Miami, FL 33130': ('flagler_main_census.json', '101 W FLAGLER ST, MIAMI, FL, 33130'),
    '800 Brickell Avenue, 4th Floor, Miami, FL 33131': ('brickell_800_census.json', '800 BRICKELL AVE, MIAMI, FL, 33131'),
    '115 SW 8th Street, Miami, FL 33130': ('element_8st_census.json', '115 8TH ST SW, MIAMI, FL, 33130'),
    '111 NE 1st Street, Floor 8, Miami, FL 33132': ('mind_1st_census.json', '111 NE 1ST ST, MIAMI, FL, 33132'),
    '150 SE 2nd Avenue, 3rd Floor, Miami, FL 33131': ('iconic_2ave_census.json', '150 SE 2ND AVE, MIAMI, FL, 33131'),
    '1101 Biscayne Boulevard, Miami, FL 33132': ('frost_biscayne_census.json', '1101 BISCAYNE BLVD, MIAMI, FL, 33132'),
    '2750 NW 3rd Avenue, Suite 24, Miami, FL 33127': ('lab_3ave_census.json', '2750 NW 3RD AVE, MIAMI, FL, 33127'),
    '400 NW 26th Street, Miami, FL 33127': ('dock_26st_census.json', '400 NW 26TH ST, MIAMI, FL, 33127'),
    '1100 NW 23rd Street, Miami, FL 33127': ('rubell_23st_census.json', '1100 NW 23RD ST, MIAMI, FL, 33127'),
    '1101 NW 23rd Street, Miami, FL 33127': ('superblue_23st_census.json', '1101 NW 23RD ST, MIAMI, FL, 33127'),
    '500 17th Street, Miami Beach, FL 33139': ('nws_17st_census.json', '500 17TH ST, MIAMI BEACH, FL, 33139'),
    '1111 Lincoln Road, Floor 7, Miami Beach, FL 33139': ('lincoln_1111_census.json', '1111 LINCOLN RD, MIAMI BEACH, FL, 33139'),
    '227 22nd Street, Miami Beach, FL 33139': ('mdpls_mb_22st_census.json', '227 22ND ST, MIAMI BEACH, FL, 33139'),
    '6200 San Amaro Drive, Suite 200, Coral Gables, FL 33146': ('newman_sanamaro_census.json', '6200 SAN AMARO DR, CORAL GABLES, FL, 33146'),
}
for v in venues:
    f, matched = geofile[v['address']]
    coords[v['name']] = {
        'latitude': v['latitude'],
        'longitude': v['longitude'],
        'tier': 'address_range_interpolation',
        'tier_note': 'US Census Geocoder Public_AR_Current address-range interpolation on the printed street address; not a building or door pin.',
        'matched_address': matched,
        'query': v['address'],
        'geocoder': 'US Census Geocoder (https://geocoding.geo.census.gov)',
        'response': f'captures/geo/{f}',
        'confidence': 'street'
    }

photos = json.loads((base / 'photos.raw.json').read_text())
declared_gaps = [
    "No 2027 availability, hold or quote exists anywhere in this package. Every record carries an availability question; nothing is a booking.",
    "Fifteen of 24 rooms publish no price. Their cost is unknown, not zero, and each carries a cost_unknown question. The nine priced or estimable records are the two library auditoriums, mindwarehouse, ICONIC Workspaces, 1111 Lincoln Road and the four Newman Alumni Center rooms.",
    "Only three rooms name a transit stop on their own captured page: HistoryMiami's theater and North Lobby name the Government Center Metrorail and Metromover, and mindwarehouse names Metrorail Government Center and Metromover First Street. The other 21 records carry an explicit per-record unknown ('the nearest stop is unknown, not inferred'): 10 from the first pass and 11 added in review round 2 (three LAB rooms, Rubell, Superblue, two New World Center rooms and four Newman rooms). No stop is inferred from an address. The library pages, which sit beside Government Center, do not print the station and are therefore recorded unknown.",
    "Coordinates are Census address-range interpolations on the printed street address, not doors: all 24 records are at the same address_range_interpolation tier and no exact-venue or building pin is claimed. Nominatim returned 403 in prior runs and Photon was unreachable, so no building-tier geocoder was used.",
    "The 09:00 start is unsupported in most rooms. The two library auditoriums open at 09:30 on Saturday and are graded cannot_to_5; eighteen records print no hire window at all (opening_hours null). Mindwarehouse (Saturday 08:30-18:00) and ICONIC Workspaces (Monday-Friday 09:00-17:00, weekends by appointment) support the 09:00-17:00 fallback on their printed windows, and only 1111 Lincoln Road (08:00-23:59) supports the preferred 09:00-21:00 window.",
    "1111 Lincoln Road is three times the soft budget at the USD 15,000 peak-season fee for 1-250 guests; the off-season fee is USD 20,000. It is kept as a market reference and graded a lead because the applicable 2027 rate is unresolved.",
    "Alcohol is a route rather than a permission on 1 of 24 records (mindwarehouse) and unknown on 23. No venue page publishes an alcohol permission for a rented room. The Florida DBPR/ABT licence pages were not captured, so no state licence fee or filing window is cited.",
    "Food delivery is answered on 1 of 24 records only (mindwarehouse). Catering is answered on 17 (2 outside_allowed, 6 in_house_available, 9 in_house_only) and unknown on 7.",
    "Screen is confirmed on 2 rooms and Wi-Fi on 10; 22 records publish no screen statement and 14 no Wi-Fi statement.",
    "No closed venue is scored. Two closed or former locations are kept in venues.closed.json: the de la Cruz Collection (officially 'closed', permanently closed after the founder's death) and O Cinema Wynwood (the operator's current site lists South Beach and Little River only, and its Wynwood page says the location is closed). Neither is a 2027 room.",
    "The Coral Gables Museum, Perez Art Museum Miami, Miami Beach Convention Center, Books & Books, Olympia Theater and The Moore could not be read: each returned a Cloudflare/bot challenge or a dead host on both curl and headless-browser attempts. They are missing from the scored set rather than recorded from a snippet.",
    "The registry's MDCPS lane is the 2026-2027 school calendar: Winter Recess to 1 January 2027 and Spring Recess 22-26 March 2027 are printed; the 2027-28 Thanksgiving, winter and spring breaks are pending and 2027-07-01..2028-01-07 is an audited unpublished unknown. No February recess is printed (15 February is All Presidents Day only).",
    "Florida's legal-holiday lane is broader than the state-agency paid-holiday list: it includes Confederate Memorial Day, Robert E. Lee's birthday, Lincoln's birthday, Pascua Florida Day and a county-limited Shrove Tuesday. The state-agency observance dates (18 January, 26 November, 24 December) are separate rows suffixed '(state agencies)'.",
    "There is no City of Miami municipal holiday row in the registry, so no city holiday is asserted. Only US federal, US-FL and US-FL:mdcps rows are used.",
    "The calendar has eight organiser-dated 2027 rows, all major_other logistics flags. No AI or Web3 community date is published by the 13 captured groups. Miami AI Week advertises 20-22 August 2027 but its site was Cloudflare-blocked on every capture attempt, so no row is asserted; Art Basel Miami Beach 2027 and Miami Book Fair 2027 have not announced dates.",
    "Photos are thin but real: 5 unique operator images across 6 rooms (3 exteriors, 3 interiors; Element's two Biscayne Bay rooms share one 'Meeting Space' image). Eighteen rooms have no image that identifies the room.",
    "No aggregator evidence is used as a record source. Every record cites an operator page, a university rate sheet, a library fee schedule or an official Miami DDA venues guide saved in captures/."
]
sources = [
    {"label": "Miami-Dade Public Library System — room reservation and branch pages", "url": "https://mdpls.org/miami-dade-public-library-system/room-reservation"},
    {"label": "HistoryMiami Museum — corporate and non-profit rentals", "url": "https://temp.historymiami.org/corporate-non-profit/"},
    {"label": "Miami Downtown Development Authority — Downtown Miami Venues (January 2025)", "url": "https://www.miamidda.com/files/assets/miamidda/v/1/business-development/documents/data-amp-research/research-amp-reports/downtown_venues_jan2025.pdf"},
    {"label": "CoSuite Brickell-Miami — event space", "url": "https://cosuite.com/event-space"},
    {"label": "Element by Marriott Miami Brickell — event and meeting spaces", "url": "https://www.marriott.com/en-us/hotels/miaek-element-miami-brickell/events/"},
    {"label": "mindwarehouse — hourly floor and space details", "url": "https://mindwarehouse.com/office-floor-hourly-use"},
    {"label": "ICONIC Workspaces — meeting rooms", "url": "https://connect.iconicworkspaces.com/meeting-rooms"},
    {"label": "Frost Science — meetings and event rentals", "url": "https://www.frostscience.org/meetings-and-event-rentals/"},
    {"label": "The LAB Miami — host an event", "url": "https://thelabmiami.com/host"},
    {"label": "Rubell Museum — plan your private event", "url": "https://rubellmuseum.org/plan-your-private-event"},
    {"label": "Superblue Miami — private events", "url": "https://www.superblue.com/private-events"},
    {"label": "New World Center — rent overview", "url": "https://www.nws.edu/rent-nws/rent-overview/"},
    {"label": "1111 Lincoln Road — event space and rate card", "url": "https://1111lincolnrd.com/event-space"},
    {"label": "Newman Alumni Center — capacity and rate sheet", "url": "https://www.alumni.miami.edu/_assets/pdf/new-capacity-and-rate-sheet-060125.pdf"},
    {"label": "Holidays — plan-event registry edition school_holidays-6fa2f1a3 (read-only; US, US-FL and US-FL:mdcps rows only)", "url": "https://github.com/woobe/hermes-skills"}
]
reviewed = {
    "city_slug": "miami-fl-us",
    "schema_version": "2.4",
    "holiday_registry": {
        "host_jurisdiction_id": "US-FL:mdcps",
        "public_jurisdiction_id": "US-FL",
        "federal_jurisdiction_id": "US",
        "edition_note": "plan-event holiday registry edition school_holidays-6fa2f1a3 (current on 2026-12-01), read-only; US federal, US-FL state and US-FL:mdcps school rows only. US and US-FL each attest 2027-01-01..2028-01-07 in one coverage row. The MDCPS lane is the 2026-2027 district calendar; 2027-07-01..2028-01-07 is an audited unpublished unknown."
    },
    "venue_coordinates": coords,
    "photos": photos["venues"],
    "declared_gaps": declared_gaps,
    "sources": sources,
    "local_requirements": {
        "access": "Most rooms publish no accessibility statement; where a page names step-free access or an accessible facility it is quoted in evidence, otherwise accessibility is a verification question.",
        "alcohol": "Alcohol is an event-licence question. No venue page publishes a room-level alcohol permission; only mindwarehouse prints a serve-but-do-not-sell rule and a Florida liquor-licence requirement for the caterer.",
        "food": "Catering rules are operator-specific (outside allowed, preferred, or mandatory list). Food delivery is almost never printed and is recorded unknown.",
        "insurance": "mindwarehouse requires a $1M/$2M general liability certificate or an onsite waiver; 1111 Lincoln Road requires liability insurance for the licensee and all vendors; the libraries and museums did not publish an insurance rule in the captures."
    },
    "event_context": {
        "dated_2027_rows": 8,
        "related_rows": 0,
        "major_other_rows": 8,
        "note": "Eight organiser-dated logistics rows; no related AI/Web3 community date. Miami AI Week 2027 and Art Basel Miami Beach 2027 are declared unverified or unannounced rather than recorded."
    },
    "notes": "Research-only bundle. No store build, page render, publish, git operation or memory_bank edit was performed. Every count in evidence_summary.md is recomputed from these JSON files."
}
with open(base / 'reviewed-inputs.json', 'w') as f:
    json.dump(reviewed, f, indent=1, ensure_ascii=False)
    f.write('\n')
print('written reviewed-inputs.json with', len(coords), 'coordinates and', len(declared_gaps), 'gaps')
