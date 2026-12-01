# Evidence summary — Athens 2027, Run A (deep, from scratch)

Access date for every source: **2026-12-01**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no memory-bank edit. Prices are quoted in EUR exactly as the operator prints them; because no operator publishes a room-day rate, nothing is converted to USD and no venue carries an estimated cost.

## 1. What was produced

- `venues.raw.json` — **23 venue records from 11 operator organisations** (Museum of Cycladic Art, B & M Theocharakis Foundation, Impact Hub Athens, Athens Meeting Rooms, Athens Capital Business Center, Technopolis City of Athens, ViOS, Piraeus Business Center, MEROPION/COCO-MAT Athens BC, The Golden Age Hotel, This is Loco), schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **23 of 23 with a numeric coordinate** from a saved Photon (OpenStreetMap) response under `captures/geo/`.
- `venues.shortlist.json` — scorer output: **0 eligible / 20 shortlist_ready / 3 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date 2026-12-01).
- `communities.raw.json` — **11 records, all `intermittent`**, **11 of 11 with a stored public contact route**; three of them (Athens Python Meetup, GDG Athens, SuiHub Athens) have dated in-person events on 2026-12-02, 2026-12-12 and across December 2026, i.e. days *after* the access date, so the schema's backward-looking activity rule cannot grade them active.
- `calendar_conflicts.json` — **6 organiser-dated 2027 rows**: 5 `related` (ECAI 2027, Devoxx Greece 2027, EACL 2027, Athens SEO 2027, HAICAI 2027) and 1 `major_other` (Panathēnea 2027).
- `photos.raw.json` — inventory for all 23 rooms: **3 operator images across 3 rooms** (2 interiors, 1 with an unstated view kind); 20 rooms have no image that identifies the room, each listed with its name.
- `city_input.json`, `reviewed-inputs.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.
- `captures/` — every cited page plus the 13 Photon geocoder responses, the blocked-lane bodies that close the refused sites, and `INDEX.md` mapping file to URL and status.

Cluster spread:

- **Koukaki / Acropolis 2** — MEROPION event venue, This is Loco ground floor.
- **Syntagma / Kolonaki 6** — four Cycladic rooms, two Theocharakis rooms.
- **Ilisia (Vas. Sofias axis) 2** — Golden Age Hotel Sapfo and Erato.
- **Psirri / Omonia / Patission 7** — four Impact Hub rooms, Athens Meeting Rooms Agora Lounge and Halls 2 & 3, Athens Capital Business Center conference hall.
- **Gazi / Kerameikos 2** — Technopolis INNOVATHENS ground floor and Gasholder 1 auditorium.
- **Marousi 2** — ViOS Lounge and ViOS Green Rooftop (Autograph Marousi).
- **Piraeus 1** — Piraeus Business Center Orange Conference Hall.
- **Centre (Fidiou St) 1** — ViOS Downtown Hall.
- **Exarchia 0** — the brief names the cluster but no room at ~50 could be captured; the operators checked and their blockers are gap 7 below.

## 2. Real yield, and why it looks like this

Athens is a **quote-only venue market with a strong equipment layer and almost no published pricing**. The city's museums, foundations, hotels and conference centres publish capacities, layouts and AV inventories in detail; they do not publish a room rate. The only printed money in the captured set is hourly meeting-room floor pricing, which is not the rate for a 50-person room.

- **Price is unpublished on all 23 records.** No captured operator prints a day rate, a half-day rate or a package price for a 50-person room. Three publish a *basis*: Athens Meeting Rooms advertises spaces "from 20€/hr", ViOS prints meeting-room rates of 20€/hr (Downtown) and 25€/hr (Marousi) with a four-hour billing cap, and Athens Capital Business Center prints "Ενοικίαση χώρων meeting – € + ΦΠΑ / την ώρα" with no amount. Piraeus Business Center prints "Rental cost — By arrangement ... Rental duration — From 4 hours". Every record therefore carries a `cost_unknown` question and a written-quote question. **This is the single biggest gap in the package.**
- **The 09:00–21:00 window is published by two operators only.** Athens Meeting Rooms prints "Monday-Sunday 08:00 - 24:00", which covers the full 12-hour day (`allows_to_6` on both its rooms). Piraeus Business Center prints "M-F: 09.00 – 17.00 GMT+2", which covers the 8-hour fallback only (`allows_to_5`). This is Loco prints a 16:00 weekday close (`cannot_to_5`). **19 of 23 records print no hire window at all** — the museum, foundation, co-working and hotel pages keep hours behind the enquiry.
- **Capacity is usually above the brief.** The set runs from 40 (three rooms) to 306 (Technopolis Gasholder 1). **14 rooms sit in the 40–60 band**; the strongest exact fits are Piraeus Orange Hall (50 theatre), MEROPION (50 cabaret/classroom with desks), ViOS Lounge Marousi (up to 50), Golden Age Erato (50 theatre), This is Loco (50–60 seated) and Technopolis INNOVATHENS (50 with tables, 120 seated).
- **Technical readiness is the city's strength.** Screen is confirmed on **16 rooms** and Wi-Fi on **13**. Five rooms state recording or streaming capability: Theocharakis Auditorium ("livestreaming, recording, and video facilities"), Cycladic Auditorium ("cameras and microphones"), Technopolis INNOVATHENS and Gasholder 1 ("live streaming available upon request", stage cameras), Piraeus Orange Hall ("Live Streaming" service).
- **Accessibility is printed on 7 records** — the four Cycladic rooms ("All Museum areas are friendly and accessible to people with mobility disabilities"), Impact Hub's Hub Deck and Workshop Room ("accessible and friendly for people with mobility disabilities") and Technopolis ("accessibility for the disabled persons" in the venue equipment list). The other 16 records print no accessibility statement; that is an unprinted field, not a negative one, and it is carried in `reviewed-inputs.json local_requirements.access`.
- **Catering is answered on 17 records** — 12 `in_house_available` (co-working, conference and hotel rooms that list catering as an option), 5 `in_house_only` (the Cycladic Museum's exclusive Begnis Catering, This is Loco's own kitchen). **Food delivery is unknown on all 23 and alcohol is unknown on all 23**: no Athens venue page captured here publishes an alcohol rule, and the Greek licensing route was not captured, so no permission is claimed.
- **Transit is thin.** Three records name a station on their own page: Athens Meeting Rooms Agora Lounge and Halls 2 & 3 ("Neaby Metro Stations: Panepistimiou - 6 minutes / Monastiraki - 8 minutes") and ViOS Downtown ("5 minutes away from the Panepistimio or Omonia stop"). The other 20 carry an explicit per-record unknown; no stop is inferred from an address, even where the address is beside a known station.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 20
lead: 3
top selectable: Piraeus Business Center — Orange Conference Hall (score 0.7875, tier shortlist_ready)
```

Top ten by score (from `venues.shortlist.json`):

```
0.7875  Piraeus Business Center — Orange Conference Hall        cost_unknown,availability_unconfirmed,final_quote_required
0.7625  Technopolis City of Athens — INNOVATHENS Ground Floor   cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6950  Museum of Cycladic Art — Auditorium                     cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6800  Athens Meeting Rooms — Agora Lounge                     cost_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.6800  Athens Meeting Rooms — Halls 2 & 3                       cost_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.6800  Golden Age Hotel — Erato                                cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6800  Impact Hub Athens — Hub Deck                            cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6550  Athens Capital Business Center — Conference Hall        cost_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6450  B & M Theocharakis Foundation — Auditorium              cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6300  Impact Hub Athens — Garden                              cost_unknown,screen_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
```

The three leads are the rooms whose own page tops out at **40 seats** — Cycladic Educational Lab (40 theatre), Impact Hub Workshop Room (30–40 chairs) and ViOS Green Rooftop (up to 40). Each carries a material `capacity` question because the brief is 50.

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has a sourced cost, and every record carries an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 23
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 23/23 (Photon/OSM; 20 records resolved to an address or venue point, 3 records to a street centroid — Patmou 14 Marousi and Ag. Dimitriou 41 Piraeus, the latter carrying two rooms; 13 geocode queries in captures/geo/, one of them a discarded candidate)
geo responses saved: 13 queries in captures/geo/ plus summary.json
records with a printed price or rate: 0   unpriced: 23
records naming a transit stop on their own page: 3   explicit unknown: 20
event-window status sourced: 4 (2 allows_to_6, 1 allows_to_5, 1 cannot_to_5)   unknown: 19
screen confirmed: 16   Wi-Fi confirmed: 13   recording confirmed_good: 1 / likely_good: 4
alcohol yes: 0/23   alcohol unknown: 23/23
food-delivery delivery_allowed: 0/23   delivery unknown: 23/23
catering: in_house_available 12 / in_house_only 5 / unknown 6
decision_checks present (catering, food_delivery, alcohol): 23/23
over soft budget: 0 known (nothing priced)
capacity basis: venue_claim 23
capacity range: 40-306   rooms in the 40-60 band: 14
communities: 11 (0 active, 11 intermittent) with 11 stored contact routes
calendar rows: 6 (5 related, 1 major_other)
photos: 3 operator images over 3 rooms; 20 rooms without an image
closed venues: 0 recorded
```

## 5. Calendar yield

Six organiser-dated 2027 rows, each read from the organiser's own page:

- **EACL 2027** — 2027-03-09..14, Athens (venue building not printed). `related`, `ml`, `medium`.
- **Devoxx Greece 2027** — 2027-04-15..17, Megaron Athens International Conference Centre. `related`, `ai`, `high`; the page prints "1200+ Attendees" and an "Agentic Engineering & Tooling" track.
- **HAICAI 2027** — 2027-04-15..16, University of West Attica, Egaleo. `related`, `ai`, `low`; hybrid.
- **Athens SEO 2027** — 2027-05-12..15, The Ellinikon Experience Centre. `related`, `ai`, `low`.
- **Panathēnea 2027** — 2027-05-26..28, Athens (venue not printed). `major_other`, `other`, `none` — a logistics and audience-saturation flag only.
- **ECAI 2027** — 2027-10-02..07, Megaron Athens International Conference Centre (main) and NKUA School of Science (pre-conference). `related`, `ai`, `high`.

The shape, recorded without ranking any week: March carries EACL; April carries Devoxx Greece and HAICAI in the same week; May carries Athens SEO in the second week and Panathēnea at the end; October carries ECAI, the largest AI-research gathering of the year. **No date is recommended here.** The Athens Authentic Marathon is widely reported for 13–14 November 2027, but the race organiser's own page printed no 2027 date at access, so no row is asserted.

## 6. Community yield

Eleven groups, all graded `intermittent`, all with a public contact route:

- **Dated in-person activity exists but falls after the access date.** Athens Python Meetup prints "🗓 Wednesday 2 December, 19:00" at City Unity College (amphitheatre), Thiseos 15-17, with 238 registered; GDG Athens prints "DevFest 2026 is happening on December 12th at egg – enter grow go in Moschato"; SuiHub Athens prints "December 2026 — 22 events happening this month" with dated rows (2, 4, 7, 10 December and more). All are days after 2026-12-01, so the schema rule that counts only dates on or before `accessed_on` prevents an `active` grade.
- **Scale, where published:** Startup Grind Athens 4,682 members; Bitcoin & Blockchain Tech Meetup (Athens) 3,346; Open Coffee Athens 2,841; Athens AI/ML/CV Meetup 1,482; GDG Athens 380; Web3 Greece 225; AI Community Athens 51. SuiHub publishes no member count (its "288 registered" is coworking registrations, not membership) and AI Tinkerers Athens and Mindstone Athens publish no local figure.
- **The AI layer is the Meetup-and-network layer.** The Athens AI, ML and Computer Vision group prints 1,482 members but its listed events are network-wide and marked "Online"; AI Tinkerers Athens exists as a chapter shell with an organiser and no next date; Mindstone Athens runs a monthly practical-AI meetup at Epignosis HQ, Likourgou 1, but the captured page prints no calendar date.
- **The builder layer has a real weekly-to-monthly cadence.** Athens Python Meetup and GDG Athens are the two groups with a dated room; Open Coffee Athens describes itself as meeting monthly since 2007. SuiHub Athens runs a dense hub calendar (22 dated events in December 2026) on Agiou Markou 22.
- **The Web3 layer is a 225-member Meetup, a large but undated Bitcoin group, and a working Sui hub.** No captured group publishes a 2027 crypto date; SuiHub's dated programme is December 2026.

## 7. Holiday interaction (from the registry, not invented)

Source: the plan-event holiday registry (installed copy, sha256 `a76f6ff1c13ce486ffcb1a6f61daf586644cb318e23c22835b0648a0c2ae9aa5`, read 2026-12-01) — the **GR** and **GR:attica** rows only, read-only. The 32 comparison IDs for the US, UK, Canada, Germany and Ireland layers exist in the registry but are not read in this research card; they belong to the store-build and page cards. 2027 has **52 Saturdays**; the first is 2027-01-02 and the last is 2027-12-25.

Greek public holidays in 2027 and their weekdays, as held in the registry:

- 2027-01-01 Πρωτοχρονιά — Friday
- 2027-01-06 Θεοφάνεια — Wednesday
- 2027-03-25 Εικοστή Πέμπτη Μαρτίου — Thursday
- 2027-05-01 Εργατική Πρωτομαγιά — Saturday
- 2027-05-03 Δευτέρα του Πάσχα — Monday (Orthodox Easter Monday; Easter Sunday is 2 May)
- 2027-08-15 Κοίμηση της Θεοτόκου — Sunday
- 2027-10-28 Ημέρα του Όχι — Thursday
- 2027-12-25 Χριστούγεννα — Saturday
- 2027-12-26 Δεύτερη ημέρα Χριστουγέννων — Sunday

Attica school calendar (GR:attica) breaks touching 2027:

- **Διακοπές Χριστουγέννων 2026-12-24..2027-01-07** — Thursday 24 December to Thursday 7 January; 2027 is touched on 1–7 January.
- **Διακοπές Πάσχα 2027-04-26..2027-05-07** — Monday 26 April to Friday 7 May (from Holy Monday to the Friday of Easter week).
- **Θερινές διακοπές 2027-06-22..2027-08-31** — Tuesday 22 June to Tuesday 31 August.
- **Unknown:** 2027-09-01..2028-01-07 is an audited `unpublished` unknown because the 2027/28 school-operation circular was not published at access.

What that means for candidate weekdays, stated without recommending any: the national holidays land on Friday, Wednesday, Thursday, Saturday, Monday, Sunday, Thursday, Saturday and Sunday, so the working weekdays affected are 1 January, 6 January, 25 March, 3 May, 28 October and the Christmas cluster. **Orthodox Easter moves the whole April–May risk window:** Easter Monday falls on 3 May, Labour Day on Saturday 1 May, and the Attica school Easter break covers 26 April – 7 May, so the last week of April and the first week of May are simultaneously a holiday cluster and a two-week school closure. The Christmas school break runs to 7 January, so the first week of the year is a school holiday week even though only 1 and 6 January are public holidays. August is entirely inside the summer school break and contains 15 August; December closes with a Saturday Christmas and a Sunday 26th.

## 8. Every gap, stated

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **Not one venue publishes a room-day price.** All 23 records are `cost_basis: unknown`. The package therefore cannot say whether a 50-person Athens day fits the USD 5,000 soft budget; only three published hourly *floors* and one "by arrangement, from 4 hours" basis exist.
3. **Only four records print a hire window.** Athens Meeting Rooms (both rooms) prints 08:00–24:00 and covers the 09:00–21:00 preference; Piraeus Business Center prints Monday–Friday 09:00–17:00 and covers the 8-hour fallback only; This is Loco prints a 16:00 weekday close. The other 19 are unknown.
4. **Only three records name a transit stop.** The other 20 carry an explicit per-record unknown and no stop is inferred from an address — including Technopolis, whose Pireos 100 site sits beside Kerameikos metro but whose page does not print it.
5. **Alcohol is unanswered on all 23 records and food delivery on all 23.** No captured page publishes either rule. The Greek licensing route for a hired room was not captured, so no licence, fee or filing window is cited.
6. **Five operator lanes are blocked and missing from the set.** `theacropolismuseum.gr` returned a Cloudflare "Just a moment" challenge on curl and on the Playwright headless shell; `benaki.org`, `onassis.org`, `snfcc.org` and `zappeion.gr` returned HTTP 403. The Acropolis Museum auditorium (204 seats) and the Benaki Pireos 138 amphitheatre (300 seats) are declared gaps, not records, because neither page could be captured.
7. **Exarchia has no venue record, and the lane is declared rather than silently dropped.** The brief names Exarchia among the practical clusters, but no Exarchia operator prints a headcount at ~50. Checked on 2026-12-01: PreLab (Tzortz 11) publishes two ~80 m² event rooms and "Event hosting from €400" with free Wi-Fi and a 9-minute walk from Omonia metro, but no capacity for either room; Stone Soup (Charilaou Trikoupi 18) publishes its largest indoor room, Zefyros, at "up to 30 people", below the brief, and a rooftop with no figure; The Cube Athens and Seed Athens do not resolve. So Exarchia is a declared gap with named operators, not an omission.
8. **SuiHub Athens is a community, not a room record.** Its real site (suihubathens.io, HTTP 200) prints a free coworking lounge open Monday–Friday 10:00–19:00 and a bookable "Launchpad" meeting room in 30-minute to 2-hour slots, but no headcount and no room-day rate; a 09:00–21:00 hire is outside its printed hours. It is recorded as the eleventh community and left out of the venue set for missing capacity, price and window.
9. **Coordinates are geocoder matches, not doors.** 20 of the 23 records resolved to a Photon address or venue point; three records across two addresses resolve to a street centroid (Patmou 14, Marousi and Ag. Dimitriou 41, Piraeus — the latter carrying two rooms). No building or door pin is claimed.
10. **Photos are thin but real.** Three operator images across three rooms (2 interiors, 1 unstated); 20 rooms have no image that identifies the room. No image is labelled from a visual inspection.
11. **Communities: no `active` grade is possible from this capture.** Eight of the eleven pages expose no dated event row in the saved HTML — the five Meetup pages (Athens AI/ML, AI Community, Open Coffee, Web3 Greece, Bitcoin & Blockchain), AI Tinkerers, Startup Grind and Mindstone (Meetup renders its lists client-side); the three pages that do carry dated rows (Athens Python Meetup via Luma, 2 December 2026; GDG Athens DevFest, 12 December 2026; SuiHub Athens, December 2026 rows) are dated after the access date. All eleven are therefore `intermittent` with a precise in-person question.
12. **Calendar: six rows, and the city's signature race is missing.** The Athens Authentic Marathon 2027 is widely reported for 13–14 November but the organiser page printed no 2027 date, so it is a declared gap. No 2027 WordCamp, no Athens Jazz or Release Athens date, and no Web3 conference date was captured from an organiser page.
13. **The registry's Attica lane is the 2026/27 school year.** The 2027/28 breaks are `pending`/`unpublished`, so September–December 2027 school closure effects are unknown.
14. **No closed venue was recorded.** No captured Athens operator page announced a closure; the absence is not evidence that none exists.
15. **No aggregator evidence is used as a record source.** Marketplace pages (Hire Space, Cvent, myvenue) were used only to discover operator domains; every record cites the operator's own page or its own PDF, saved in `captures/`.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- Museum of Cycladic Art — https://cycladic.gr/en/diathesi-choron/ ; brochure https://cycladic.gr/wp-content/uploads/2025/12/CORPORATE-EVENTS-BROCHURE-2025_ENG.pdf ; AV annex https://cycladic.gr/wp-content/uploads/2025/12/MCA_AUDIOVISUAL-EQUIPMENT-OF-SPACES.pdf
- B & M Theocharakis Foundation — https://thf.gr/en/venue-hire
- Impact Hub Athens — https://athens.impacthub.net/our-spaces?lang=en ; https://athens.impacthub.net/_event-spaces?lang=en ; https://athens.impacthub.net/book-a-space?lang=en
- Athens Meeting Rooms — https://www.athensmeetingrooms.com/agora ; .../hall2-3 ; .../booknow ; homepage https://www.athensmeetingrooms.com/
- Athens Capital Business Center — https://capitalbusinesscenter.gr/meeting-rooms/
- Technopolis City of Athens — catalogue https://athens-technopolis.gr/images/etairikos_katalogos/ETAIRIKOS_105X210_ENG_2024.pdf ; https://athens-technopolis.gr/index.php/en/event-space-rental ; https://athens-technopolis.gr/index.php/en/gasholder-1-auditorium-miltiadis-evert
- ViOS — https://vios.gr/event-spaces/ ; https://vios.gr/el/meeting-rooms/
- Piraeus Business Center — https://serviced-office.gr/services/conference-hall/?lang=en
- MEROPION / COCO-MAT Athens BC — https://www.meropion.com/services ; https://www.meropion.com/
- The Golden Age Hotel — https://hotelgoldenage.com/el/athens-synedria-ekdiloseis/
- This is Loco — https://www.thisisloco.gr/events-page/
- Communities — https://www.meetup.com/athens-ai-machine-learning-data-science/ ; https://www.meetup.com/ai-community-athens-meetup/ ; https://athens.aitinkerers.org/ ; https://community.mindstone.com/events/mindstone-athens-october-ai-meetup-2026 ; https://luma.com/7i0fc499 ; https://gdg.community.dev/gdg-athens/ ; https://www.startupgrind.com/athens/ ; https://www.meetup.com/open-coffee-athens/ ; https://www.meetup.com/web3-greece/ ; https://www.meetup.com/blockchaingreece-0/ ; https://suihubathens.io/ ; https://suihubathens.io/events
- Exarchia lane (declared gap, no records) — https://www.prelab.gr/ ; https://www.stonesoup.io/event-space/ ; `thecubeathens.com` and `seedathens.com` do not resolve
- Calendar — https://2027.eacl.org/ ; https://devoxx.gr/ ; https://haicai2027.uniwa.gr/ ; https://athenseo.com/ ; https://www.panathenea.org/ ; https://ecai2027.org/
- Coordinates — https://photon.komoot.io/api/ (per-address queries in `captures/geo/`)
- Holidays — plan-event registry, sha256 `a76f6ff1c13ce486ffcb1a6f61daf586644cb318e23c22835b0648a0c2ae9aa5` (read-only; GR and GR:attica rows only)
