# Evidence summary — Toronto 2027, Run A

Access date for every source: **2026-12-02**. Work root `~/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no registry edit, no memory-bank edit. Currency CAD, with a dated ECB cross-rate to USD.

## 1. What was produced

- `venues.raw.json` — **24 live venue records across 15 operator organisations**, schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **24 of 24 with a numeric coordinate** traceable to a saved OpenStreetMap Nominatim response under `captures/geo/` (18 building/amenity tier, 6 street tier).
- `venues.shortlist.json` — scorer output: **0 eligible / 20 shortlist_ready / 4 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **0 records**: no captured operator page announced a closure, so the file is an empty array rather than an invented closed venue.
- `communities.raw.json` — **9 records**: 4 active, 4 intermittent, 1 dormant; **9 of 9 carry a public contact route**; no record claims co-host openness.
- `calendar_conflicts.json` — **5 organiser-dated 2027 rows**: four `related` (IEEE ICBC, Canadian AI, Big Data & Analytics Summit, AI & Defence Innovation Summit) and one `major_other` logistics row (Toronto Tech Week).
- `photos.raw.json` — inventory for all 24 rooms: **19 operator images across 19 rooms**, one per room, all HTTP 200 image responses checked on 2026-12-02; 5 rooms are listed in `rooms_without_image`.
- `city_input.json`, `reviewed-inputs.json`, `fx_evidence_2026-12-02.md`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.
- `captures/` — every cited page plus 20 Nominatim JSON responses for 17 unique addresses (14 direct hits and 3 empty responses re-queried by building name or without the unit number) and `INDEX.md` mapping file, query and URL, including the refused lanes.

Cluster spread: **Downtown/Financial District 10** (St. Lawrence Hall Great Hall, Third Floor Package, East Room and Room C; Toronto City Hall Committee Room 1; Metro Hall Room 309; Startuptive; One King West Chairman's Boardroom; Legends Lounge; Holiday Inn Wellesley Room), **King West/Entertainment District 3** (The Social 460 Grand Hall; SoHo Greenwich and Tribeca), **Queen West/Spadina 9** (CSI Atrium, Suite 101 and Lounge; Theatre Passe Muraille Mainspace and Backspace; The Great Hall Conversation Room; TacoTaco; Bellwoods Kitchen Studio; Factory Theatre Studio), **Liberty Village 1** (OEB Liberty Village), **Midtown 1** (Address Venue).

## 2. Real yield, and why it looks like this

Toronto is a **civic-rate plus platform-listing market**. The City of Toronto prints prices for St. Lawrence Hall and capacities for its civic centres; Tagvenue listings print prices for private rooms; the theatres print capacities and, at Theatre Passe Muraille, weekly rates. Hotel and heritage venues mostly route price to an enquiry.

- **Price is mostly printed.** 19 of 24 rooms carry a price or a printed rate: 11 publish a day/event/package rate and 8 are eight-hour estimates from a printed hourly rate. The priced set runs from **CAD 200** (Theatre Passe Muraille Backspace daily rehearsal rate) to **CAD 5,500** (Theatre Passe Muraille Mainspace weekly package) — **USD 140.28 to USD 3,857.78**. Five rooms publish none: Toronto City Hall Committee Room 1, Metro Hall Room 309, One King West Chairman's Boardroom, The Great Hall Conversation Room and Factory Theatre Studio Theatre. **Nothing in the set exceeds the USD 5,000 soft budget**, but the CAD 5,500 figure is a week, not a day.
- **Capacity clusters just above the brief.** 21 of 24 rooms are at 40 or more; 8 sit between 45 and 60. The smallest is SoHo Tribeca at 35 (a lead); the largest is the St. Lawrence Hall package at 200.
- **The 09:00 start is the real constraint, not the budget.** 15 records print a window that supports a finish at or after 18:00, 2 support a 17:00 finish only, 3 cannot support a 17:00 weekday finish (Startuptive and the CSI Atrium and Lounge open at 4:30-5:00 p.m.), and 4 print no window at all.
- **Alcohol is a licensing question and the pages know it.** Eleven listings print an alcohol route: eight name a venue licence or bar (the Holiday Inn function room, The Social 460, SoHo x2, TacoTaco, OEB, Bellwoods, Theatre Passe Muraille); two print a BYO route free of charge with corkage marked "Unavailable" (Legends and Address, both "No alcohol provided by the venue" / "BYO alcohol allowed" / "You can bring your own alcohol free of charge"); and Startuptive prints the same BYO-free terms while adding "Please submit a permit prior to the event if you're serving alcohol." Three print an explicit no (all three CSI rooms: "No alcohol provided by the venue" and "No BYO alcohol allowed"); ten print nothing. **Theatre Passe Muraille's Mainspace page says "all seating areas are fully licensed by the AGCO for your patrons’ enjoyment", but no captured page names the licence holder or says that an outside hirer may serve alcohol under the venue's licence.**
- **Food delivery is a blind spot.** All 24 records are `unknown`: no captured page prints a delivery rule. Catering is answered on 13 (8 `outside_allowed`, 5 `in_house_only`).
- **Technical readiness is carried by the Tagvenue pages.** Screen is confirmed on 13 rooms and wifi on 13; the Holiday Inn Wellesley page marks its screen "Unavailable: Flatscreen TV" and "Unavailable: Projector", so screen is recorded `no` there. Recording is confirmed nowhere and judged `likely_good` nowhere, because no captured page prints a recording or streaming package or confirms recording suitability — though Bellwoods prints "Camera and photography equipment available on site", "Video equipment" and "Equipment for video or phone conferencing", and Legends prints that "photography/video, podcast recording, livestreaming ... can be arranged separately", both as add-ons rather than a package.
- **Transit is the weakest field.** Three records print transit evidence and two name a station: One King West prints King Subway Station ("just a few steps from our door") and Startuptive prints "2 minutes walk from St Patrick Subway" and "Streetcar access". The Great Hall prints "a TTC streetcar stop right outside our doors" without naming it. The other 21 records carry an explicit unknown and no stop is inferred from an address.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 20
lead: 4
top selectable: Address Venue — The Address (score 0.8298, tier shortlist_ready)
```

Top ten by score (from `venues.shortlist.json`):

```
0.8298  Address Venue — The Address                          availability_unconfirmed,final_quote_required
0.8276  Legends Lounge by Studio Of Legends — Upscale Downtown Event Lounge availability_unconfirmed,final_quote_required
0.8213  OEB Liberty Village — Event Space                    availability_unconfirmed,final_quote_required
0.8163  Bellwoods Kitchen Studio — Location A                availability_unconfirmed,final_quote_required
0.7625  Centre for Social Innovation — Suite 101             availability_unconfirmed,final_quote_required
0.7582  Startuptive — Versatile Event Space                  availability_unconfirmed,final_quote_required,duration_window_not_supported
0.7349  Centre for Social Innovation — Atrium                availability_unconfirmed,final_quote_required,duration_window_not_supported
0.7285  TacoTaco — Tropical Themed Space                     availability_unconfirmed,final_quote_required
0.6814  SoHo Hotel Toronto — Greenwich Room                  availability_unconfirmed
0.6674  The Social 460 — Grand Hall                          availability_unconfirmed,final_quote_required
```

The four leads are **material-gap** records, not price records: the St. Lawrence Hall East Room and Room C (price printed, capacity not printed), SoHo Tribeca (35 seats) and the Passe Muraille Backspace (40-45 seats). Each stays visible with `score: null` and is never selectable.

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 24
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 24/24 (18 building/amenity, 6 street, OpenStreetMap Nominatim)
geo responses saved: 20 JSON responses for 17 unique addresses (14 direct hits + 3 empty responses re-queried, 3 retry files)
records with a printed price or rate: 19   unpriced: 5
records with printed transit evidence: 3 (One King West names King Subway Station; Startuptive names St Patrick Subway and streetcar access; Great Hall prints an unnamed streetcar stop)
event-window status sourced: 20 (15 allows_to_6, 2 allows_to_5, 3 cannot_to_5)   unknown: 4
screen confirmed: 13   screen unavailable: 1   Wi-Fi confirmed: 13   recording confirmed_good: 0   likely_good: 0
alcohol yes: 11   route_only: 0   no: 3   unknown: 10
food-delivery delivery_allowed: 0/24   delivery unknown: 24/24
catering: outside_allowed 8 / in_house_only 5 / unknown 11
decision_checks present (catering, food_delivery, alcohol): 24/24
over soft budget: 0
capacity basis: venue_claim 19 / standing 3 / unknown 2
communities: 9 (4 active, 4 intermittent, 1 dormant) with 9 stored contact routes
calendar rows: 5 (4 related, 1 major_other)
closed venues: 0
```

Photos (`photos.raw.json`):

```
rooms inventoried: 24
unique operator images kept: 19 (19 rooms)
rooms with >=1 verified image: 19
rooms with 0: 5
view_kind: 18 interior / 1 exterior
```

`view_kind` is asserted only where the operator's own alt text or filename names the room and the room type; nothing is labelled from a visual inspection.

## 5. Calendar yield

Five organiser-dated 2027 rows, each read from the organiser's own page:

- **Toronto Tech Week 2027** — 2027-05-31..06-04, citywide. The organiser prints "Toronto Tech Week returns" and "May 31 – June 4, 2027".
- **IEEE ICBC 2027** — 2027-05-31..06-04, Toronto. The organiser prints "Toronto, Canada" and "31 May - 4 June 2027"; the venue page did not render, so no venue is asserted.
- **Canadian AI 2027** — 2027-06-14..18, MaRS Discovery District. The organiser prints "from Monday to Friday, 14 June 2027 to 18 June 2027".
- **Big Data & Analytics Summit Canada 2027** — 2027-06-08..09, Sheraton Toronto Airport Hotel & Conference Centre. The organiser prints "Tuesday, June 8 & Wednesday, June 9, 2027".
- **AI & Defence Innovation Summit 2027** — 2027-06-08..09, Toronto. The organiser page metadata prints "June 8-9, 2027, Toronto, Canada"; no venue is printed.

The shape, recorded without ranking any week: **all five rows touch June 2027**, with Toronto Tech Week and ICBC running from 31 May into 4 June, two events on 8-9 June and Canadian AI on 14-18 June. **No date is recommended here.**

Not recorded, and why:

- **Blockchain Futurist Conference 2027** — the organiser's Toronto page still prints "Blockchain Futurist Conference 2026 | Toronto, CA" and "JULY 21-22, 2026", so the 2027 dates are unknown and no 2027 row is recorded.
- **Collision Toronto 2027** — a dated third-party page (19 September 2026) states that the organiser is not renewing the Toronto edition and that Web Summit Vancouver succeeds it on 25-28 May 2027; no organiser page prints a 2027 Toronto edition.
- **TMLS 2027** — the organiser prints only "See you in June 2027", not a date, so no calendar row exists.

## 6. Community yield

Four active groups. **TorontoAI** (7,029 on Meetup) lists past events on 12 and 17 November 2026 and upcoming December dates, and its own site prints "Join 5,000+ members". **AI Tinkerers Toronto** lists December 2026 meetups and a past October 2026 meetup. **GDG Toronto** (1,936 members) lists a December 2026 event and November 2026 past events including NASA Space Apps Challenge Toronto 2026. **Bitcoin Bay** (6,711 members) lists a 26 November 2026 meetup and a 21 September 2026 Toronto meetup. The largest exact membership in the set is Toronto AI Developers Group at 8,356, which is graded intermittent because its visible programming is virtual.

Four intermittent. **Toronto AI Developers Group** (8,356 members) is currently programming a virtual AI Deep Dive series, so it is not presented as an in-person meetup. **TMLS** prints a June 2027 conference but no exact date in the captured text. **Startup Grind Toronto** (7,829 members) prints a monthly founder programme but no 2027 date. **PyData Toronto** (1,871 members) shows PyData London and Global events rather than a Toronto in-person date.

One dormant. **Toronto AI (legacy Meetup)** (5,018 members) last met on 8 January 2020; it is kept so its name is not mistaken for the active TorontoAI group.

The honest shape: **the AI layer is organised around one large active Meetup, a builder chapter and a developer group, the Web3 layer is a single active Bitcoin meetup, and the co-host route is unproven** — no captured group publishes venue-partnership language, so no co-host badge is claimed.

## 7. Holiday interaction

The registry carries the approved **CA**, **CA-ON**, **CA-ON:tdsb** and province-wide **CA-ON** school layers. The 2027 rows used here, read from the registry rather than from memory:

```
CA federal public holidays
2027-01-01  New Year's Day
2027-03-26  Good Friday
2027-05-24  Victoria Day
2027-07-01  Canada Day
2027-09-06  Labour Day
2027-09-30  National Day for Truth and Reconciliation
2027-11-11  Remembrance Day
2027-12-25  Christmas Day
2027-12-26  Boxing Day

CA-ON provincial public holidays (additional)
2027-02-15  Family Day
2027-10-11  Thanksgiving Day

CA-ON school breaks (province-wide)
2026-12-21 .. 2027-01-01  Winter Break
2027-03-15 .. 2027-03-19  March Break
2027-03-29               Easter Monday
2027-07-01 .. 2027-08-31  Summer Break
2027-12-20 .. 2028-01-02  Winter Break

CA-ON:tdsb board school breaks
2026-12-21 .. 2027-01-01  Winter Break
2027-03-15 .. 2027-03-19  Mid-Winter Break
2027-03-26               Good Friday
2027-03-29               Easter Monday
2027-06-30 .. 2027-09-06  Summer Break
2027-12-20 .. 2028-01-02  Winter Break
```

What that means for candidate weekdays, stated without recommending any: **Family Day is Monday 15 February**, so that long weekend removes a Monday. **Good Friday is Friday 26 March and Easter Monday 29 March**, bracketing a four-day weekend that overlaps the March Break (15-19 March) for both the provincial and TDSB layers. **Victoria Day is Monday 24 May**, the week before Toronto Tech Week. **Canada Day is Thursday 1 July**, and the provincial summer break starts that same day (the TDSB summer break starts 30 June). **Labour Day is Monday 6 September** and the TDSB summer break ends the same day. **Thanksgiving is Monday 11 October**. **Christmas Day 2027 is a Saturday and Boxing Day a Sunday**; the registry lists those two dates only, so no weekday substitute is recorded. The 20 December - 2 January winter break is the other two-week closure.

## 8. Declared gaps for a reader

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **Five of 24 rooms publish no price**: Toronto City Hall Committee Room 1, Metro Hall Room 309, One King West Chairman's Boardroom, The Great Hall Conversation Room and Factory Theatre Studio Theatre.
3. **Eight of the 19 priced records are eight-hour estimates** from a printed hourly rate rather than a day rate, and the Theatre Passe Muraille Mainspace figure is a **weekly package** (CAD 5,500), not a day.
4. **Fifteen records print a window that supports a finish at or after 18:00** and could host the 09:00-21:00 brief only if their opening time allows it; two finish at 17:00 only, three cannot finish at 17:00 on a weekday, and four print no window at all.
5. **Three rooms cannot support a 09:00-17:00 weekday hire** because they open at 4:30-5:00 p.m. (Startuptive, CSI Atrium, CSI Lounge); CSI Suite 101 opens at 9:30 a.m., a half-hour gap on the 09:00 start, and The Great Hall Conversation Room prints no hours at all.
6. **Alcohol is unanswered on 10 records**, an explicit no on 3, a venue licence or bar on 8, and BYO free of charge with corkage marked unavailable on 3 (Legends and Address, plus Startuptive, which also prints "Please submit a permit prior to the event if you're serving alcohol"). The Ontario route is a **Special Occasion Permit from the AGCO** (private-event permit for invited guests) or a licensed caterer; no page names the licence holder or says an outside hirer may serve alcohol under the venue's licence.
7. **Food delivery is unanswered on all 24 records** and catering on 11.
8. **Screen is unknown on 10 records and marked unavailable on 1 (Holiday Inn Wellesley); wifi is unknown on 11.** Recording is confirmed nowhere.
9. **Twenty-one records have an explicit transit unknown**, including every City of Toronto room (the civic pages print no station) and every Tagvenue room except Startuptive. No stop is inferred from an address.
10. **Six coordinates are street-level, not building pins** (Legends, The Social 460, the three CSI rooms and OEB Liberty Village); the other 18 are building or amenity matches.
11. **Photos are good but not complete**: 19 operator images across 19 rooms, 5 rooms with none.
12. **Three blocks of lanes are blocked or dead** (Toronto Public Library WAF, MaRS 403, Artscape/socialinnovation/2nd Floor/Berkeley/Burroughes TLS failure) and contributed no record; the attempts are listed in `captures/INDEX.md`.
13. **The TorontoAI member count conflicts** (7,029 on Meetup vs "5,000+" on its own site), and the TacoTaco postcode differs between the listing and the geocoder.
14. **Blockchain Futurist Conference 2027 and Collision Toronto 2027 are not recorded**: the Blockchain Futurist organiser page still prints 2026 dates, and Collision's Toronto edition is described on a dated third-party page as not renewed.
15. **Access is printed for 16 records and absent for 8.** Bellwoods answers "Is the venue accessible from the street? No, the unit has a few steps to get in, so it is not considered accessible" and marks wheelchair access, accessible toilets and lift "Unavailable"; Legends marks wheelchair access, ground level and lift "Unavailable" but prints accessible toilets; the other Tagvenue rooms print wheelchair access, step-free access and accessible toilets. The four St. Lawrence Hall rooms, Metro Hall Room 309, the two Theatre Passe Muraille rooms and The Great Hall Conversation Room print no step-free, lift or entrance statement.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- City of Toronto — https://www.toronto.ca/services-payments/venues-facilities-bookings/booking-city-facilities/st-lawrence-rentals/st-lawrence-hall/ and https://www.toronto.ca/services-payments/venues-facilities-bookings/booking-city-facilities/civic-centres/
- One King West — https://www.onekingwest.com/meeting-venues/ and https://www.onekingwest.com/location/
- Theatre Passe Muraille — https://www.passemuraille.ca/venue-rental/mainspace-theatre/ and https://www.passemuraille.ca/venue-rental/backspace-theatre/
- The Great Hall — https://thegreathall.ca/conversation-room/ and https://thegreathall.ca/contact-us/
- Factory Theatre — https://www.factorytheatre.ca/for-artists/rent-our-theatre/
- Tagvenue listings — Startuptive (27252), Legends Lounge (114811), Holiday Inn Wellesley (65627), The Social 460 Grand Hall (98671), SoHo Greenwich (84780) and Tribeca (84779), CSI Atrium (112316), Suite 101 (112315) and Lounge (112317), TacoTaco (27158), Bellwoods Kitchen Studio (104625), OEB Liberty Village (88090), Address Venue (115201), under https://www.tagvenue.com/ca/rooms/toronto/
- Communities — https://toronto-ai.org/events; https://www.meetup.com/torontoai/; https://toronto.aitinkerers.org/; https://www.meetup.com/aittg-toronto/; https://www.torontomachinelearning.com/; https://gdg.community.dev/gdg-toronto/; https://www.startupgrind.com/toronto/; https://www.meetup.com/bitcoin-bay/; https://www.meetup.com/pydata-toronto/; https://www.meetup.com/toronto-ai/
- Calendar — https://torontotechweek.com/; https://icbc2027.ieee-icbc.org/; https://www.caiac.ca/en/conferences/canadianai-2027/home; https://bigdatasummitcanada.com/; https://aianddefencesummit.ca/
- Holidays — installed plan-event registry `references/school_holidays.json` (CA, CA-ON, CA-ON:tdsb), read 2026-12-02
- Liquor route — https://www.agco.ca/alcohol/special-occasion-permits
- FX — https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist-90d.xml (reference date 2026-12-01)
- Coordinates — https://nominatim.openstreetmap.org/search (per-address queries in `captures/geo/`)
