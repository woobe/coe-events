# Evidence summary — Austin 2027, Run A

Access date for every source: **2026-12-02**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no memory-bank edit. Currency USD, sources read in English.

## 1. What was produced

- `venues.raw.json` — **22 venue records from 15 operator organisations** (Austin Public Library, Dwell Coworking, 800 Congress, Bullock Texas State History Museum, Emma S. Barrientos Mexican American Cultural Center, Distribution Hall, The Cathedral, George Washington Carver Museum, Alamo Drafthouse, Long Center, Asian American Resource Center, Archer Hotel, Aloft Austin at The Domain, The Commune, Thinkery), schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **22 of 22 with a numeric coordinate** traceable to a saved US Census Geocoder response under `captures/geo/` (all address-range interpolation tier).
- `venues.shortlist.json` — scorer output: **0 eligible / 19 shortlist_ready / 3 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **3 records**: Vuka Bouldin Creek and Vuka North Loop (operator closure letter) and the Austin Convention Center (closed for construction). None is scored.
- `communities.raw.json` — **12 records**: 6 active, 4 intermittent, 2 dormant; **12 of 12 carry a stored public contact route**. No record makes a co-host commitment.
- `calendar_conflicts.json` — **6 organiser-dated 2027 rows**: 1 `related` (AI Tinkerers Austin, 7 January) and 5 `major_other` logistics rows (SXSW EDU, SXSW, ATX TV Festival, Austin Film Festival, Formula 1 USGP).
- `photos.raw.json` — inventory for all 22 rooms: **5 operator images across 5 rooms** (4 MACC interiors and one Dwell reception image the operator marks as virtually staged); 17 rooms have no image that identifies the room, each with a listed reason.
- `city_input.json`, `reviewed-inputs.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`, `fx_evidence_2026-12-02.md`.
- `captures/` — every cited page plus the 21 Census geocoder responses and `INDEX.md` mapping file to URL.

Cluster spread: **Downtown/Congress 7** (three Central Library rooms, Dwell Waller House, 800 Congress, Bullock Austin Room and Boardroom), **East Austin 7** (four MACC rooms, Distribution Hall, The Cathedral, Carver Boyd Vance Theatre), **South Congress/South Lamar 2** (Alamo Drafthouse smallest screen, Long Center Rollins Studio Theatre), **Domain/North Austin 5** (AARC Ballroom and Conference Room, Archer Salon A, Aloft ex:change 1&2, The Commune), **Mueller 1** (Thinkery Spark Shop).

## 2. Real yield, and why it looks like this

Austin is a **public-institution rate market plus an inquiry-first private market**. The City of Austin publishes room-by-room hourly and block prices for its library and cultural centres; private venues, hotels and museums publish capacity and atmosphere and withhold the rate.

- **Price is published for half the set.** Eleven of 22 rooms print a rate: the three Central Library rooms, Dwell Waller House, the Bullock Austin Room and Boardroom, the four MACC rooms and The Commune. Eleven print no rate and carry a `cost_unknown` question.
- **The budget is not the constraint; the start time is.** The priced set runs from **USD 400** (MACC Black Box Theater, eight hours at USD 50/hour; Central Library Demonstration Area, two-hour block) to **USD 2,600** (Central Library Special Event Center, four-hour block, with each additional hour USD 650). No stored amount exceeds USD 5,000. Nine rooms print a window that runs past 21:00: the three library rooms (page prints 6 AM to midnight with events ending by 23:00, stored `closing_time` 23:00), the four MACC rooms (10:00–22:00) and the two AARC rooms (page prints to midnight; their `closing_time` is stored null and `event_window_status` is `unknown`). The MACC facility opens at 10:00, so the 09:00 hour is not covered there. Thinkery starts no earlier than 18:00. Thirteen records print no hire window at all (`opening_hours` null).
- **Capacity is usually above the brief.** The set runs from 18 (Bullock Boardroom) to 1,000 (Distribution Hall). Rooms at or near 50: MACC Black Box Theater (50), Dwell Waller House (50), The Commune (50), Thinkery Spark Shop (50), Alamo's smallest screen (46). Five records carry the `oversized_capacity` flag: the library Special Event Center (350), Distribution Hall (1,000), the AARC Ballroom (350), 800 Congress (300) and the Bullock Austin Room (350).
- **Alcohol is unanswered almost everywhere.** Only 800 Congress prints a route — all bar service is run by the venue's TABC-certified staff and clients may not supply their own alcohol. The other 21 records are unknown; no venue page publishes a room-level permission and the TABC licence lane was not captured.
- **Food delivery is a blind spot.** No record answers delivery. Catering is answered on 2 records, both `outside_allowed` (800 Congress and Distribution Hall); 20 are unknown.
- **Technical readiness is thin but uneven.** Screen is confirmed on 13 rooms (three Central Library rooms, four MACC rooms, Carver, Alamo, Long Center, AARC Conference Room, Aloft, The Commune, Thinkery). Wi-Fi is confirmed on 4 (Distribution Hall, AARC Conference Room, Aloft, The Commune). Recording is confirmed nowhere; the Long Center's recording-studio fit-out is graded `likely_good`.
- **Transit is the weakest field.** No captured venue page names a rail or bus stop. All 22 records carry an explicit per-record unknown; no stop is inferred from an address.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 19
lead: 3
top selectable: Austin Central Library — Demonstration Area (score 0.6590, tier shortlist_ready)
```

Top ten by score (from `venues.shortlist.json`):

```
0.6590  Austin Central Library — Demonstration Area          wifi_unknown,availability_unconfirmed,final_quote_required
0.6590  MACC — Black Box Theater                             wifi_unknown,availability_unconfirmed,final_quote_required
0.6526  MACC — Dance Studio                                  wifi_unknown,availability_unconfirmed,final_quote_required
0.6449  MACC — Multipurpose Rooms A&B                        wifi_unknown,availability_unconfirmed,final_quote_required
0.6385  MACC — Auditorium                                    wifi_unknown,availability_unconfirmed,final_quote_required
0.6020  Austin Central Library — Art Gallery                 screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.5950  The Commune — Main Space                             availability_unconfirmed,final_quote_required,duration_unconfirmed
0.5750  Aloft Austin at The Domain — ex:change 1&2           cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.5525  Long Center — Rollins Studio Theatre                 cost_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.5332  Dwell Coworking — Waller House                       screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
```

The three leads are **Alamo Drafthouse South Lamar — smallest screen** (46 seats, a capacity question the operator does not resolve), **AARC Conference Room** (22 seats, below the 40-person floor) and **Bullock Museum Boardroom** (18 seats, below the floor).

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. No record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 22
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 22/22 (all address_range_interpolation, US Census Geocoder)
geo responses saved: 21 in captures/geo/ (15 distinct responses back the 22 rooms — the three library rooms share one, the two Bullock rooms share one, the four MACC rooms share one and the two AARC rooms share one — plus 6 saved responses that back no scored room: convention_500, vuka_bouldin_411 and vuka_north_5540 for closed venues retained without pins, and soc_1603, speakeasy_412 and springdale_979 for refused or dropped lanes)
records with a printed price or rate: 11   unpriced: 11
records naming a transit stop on their own page: 0   explicit unknown: 22
event-window status sourced: 9 (7 allows_to_6, 1 allows_to_5, 1 cannot_to_5)   closing_time parsed: 7   unknown: 13
screen confirmed: 13   Wi-Fi confirmed: 4   recording confirmed_good: 0
alcohol route_only: 1/22   alcohol unknown: 21/22   alcohol yes: 0/22
food-delivery answered: 0/22   delivery unknown: 22/22
catering: outside_allowed 2 / unknown 20
decision_checks present (catering, food_delivery, alcohol): 22/22
over soft budget: 0
capacity basis: venue_claim 22
communities: 12 (6 active, 4 intermittent, 2 dormant) with 12 stored contact routes
calendar rows: 6 (1 related, 5 major_other)
closed venues: 3
```

Photos (`photos.raw.json`):

```
rooms inventoried: 22
unique operator images kept: 5 (5 image records across 5 rooms)
rooms with >=1 verified image: 5
rooms with 0: 17
view_kind: 5 interior
```

`view_kind` is asserted only where the operator's own filename names the room. The Dwell image filename says the reception set-up is "Virtually Staged"; that is recorded in the image record. Seventeen rooms have no image that identifies the room, and each is listed by name in `photos.raw.json`.

## 5. Calendar yield

Six organiser-dated 2027 rows, each read from the organiser's own page:

- **AI Tinkerers Austin — Ontologies and Knowledge Graphs for AI Agents** — 2027-01-07, 18:00-19:30. The chapter page prints "Thursday, January 7th, 2027 6PM to 7:30PM"; the venue is not printed. Kind `related`, relevance `ai`.
- **SXSW EDU 2027** — 2027-03-13..16. The organiser prints "March 13–16, 2027 | Austin, TX". Kind `major_other`; venue not printed.
- **SXSW 2027** — 2027-03-15..21. The organiser prints "March 15–21, 2027 | Austin, TX". Kind `major_other`. This is the event that takes over downtown for the week; the Convention Center is closed for construction, so its venue cluster is unresolved.
- **ATX TV Festival 2027** — 2027-06-03..06. The organiser prints "June 3 - 6, 2027". Kind `major_other`; venue not printed.
- **Austin Film Festival 2027** — 2027-10-14..21. The organiser prints "October 14 – 21, 2027". Kind `major_other`; venue not printed.
- **Formula 1 United States Grand Prix 2027** — 2027-10-22..24 at Circuit of The Americas. The organiser prints "October 22-24, 2027". Kind `major_other`.

No `related` AI or Web3 community date other than the AI Tinkerers chapter event is printed by any of the 12 captured groups.

Not recorded, and declared as gaps rather than rows:

- **ACL Fest 2027** — the operator page (`captures/ev_acl.html`, HTTP 200, accessed 2026-12-02) prints "Oct 2-4 & 9-11, 2026" and carries no 2027 date, so no 2027 date is asserted.
- **Fantastic Fest 2027** — the operator page (`captures/ev_fantastic.html`, HTTP 200, accessed 2026-12-02) is headed "Fantastic Fest 2026" and prints "September 17th-24th" with no 2027 date, so no 2027 date is asserted.
- **Austin Marathon 2027** — `austinmarathon.com` returned no content on both urllib and browser attempts.
- **Mira** — `miragather.com` and its side-events tab (`captures/mira_home.html` and `captures/mira_side.html`, both 1.73 MB) and `miragather.com/ai` (`captures/mira_ai.html`) were captured on 2026-12-02. The embedded event payload in `mira_home.html` holds exactly one Austin 2027 row — "SXSW Austin", 2027-03-15..2027-03-21, linking to sxsw.com, which is the same SXSW row already sourced from the organiser; `mira_side.html` and `mira_ai.html` carry that row too. The `.txt` extracts are navigation-only, so the text layer shows no events at all. No distinct Mira-sourced 2027 event exists beyond SXSW.
- **Joe's Decentralized AI Days Luma calendar** (`luma.com/decentralized_ai_events?period=past`, `captures/luma_deai.html` plus `luma_deai.txt`) was captured on 2026-12-02. It is client-rendered: the text extract is a month grid and the 121 KB HTML is a date-picker shell with zero event rows, so no Austin 2027 row could be checked. This is a capture limit, not evidence about the calendar.

## 6. Community yield

Six active in-person groups. **AI Tinkerers Austin** prints a January 7, 2027 builder event at 18:00-19:30 and lists STATION Austin and Capital Factory as past sponsors. **Austin AI Developers Group** met at STATION Austin on 2026-12-02. **Austin Data Meetup** (1,558 members) meets monthly and printed a 2026-11-17 happy hour at The Brewtorium. **Bitcoin Park Austin** (3,751 members) runs monthly Bitcoin Club and Bitdevs sessions plus weekly Bitcoin & Coffee, with a printed past event on 2026-11-25. **Austin Forum** prints a 2026-12-01 presentation at ACC Rio Grande and a 2026-12-08 mixer. **ATX Startup Network** (1,010 members) prints weekly Wednesday sessions including 2026-12-02.

Four intermittent. **Austin AI Alliance** prints a 2026-12-08 mixer but no past date on the captured page, so it is graded intermittent rather than active. **Sovereign AI Club Austin** prints a tentative 2026-12-09 session at Bitcoin Park. **ATX DAO** prints an "Event Calendar" heading and a newsletter sign-up but no dated event in the captured text. **Austin Technology Council** prints a December 4-9, 2026 calendar but no past event.

Two dormant. **PyData Austin** (1,316 members) prints no Austin in-person event after 2025, and **Austin Deep Learning** (4,185 members) prints its own pause notice after 186 events.

The honest shape: **the AI layer is large and builder-led (AI Tinkerers, AI Developers Group, AI Alliance), the data layer is one monthly happy hour plus a dormant PyData chapter, the Web3 layer is anchored by Bitcoin Park with a small local-AI crossover, and the founder layer is weekly.** The two dormant groups are kept as audience context, never presented as fresh.

## 7. Holiday interaction (from the registry, not invented)

Source: the plan-event holiday registry edition **3778bbbb** — the **US**, **US-TX** and **US-TX:austinisd** rows, read-only. No weekday is selected or ranked.

### Federal public holidays in 2027

- 2027-01-01 New Year's Day — Friday
- 2027-01-18 Birthday of Martin Luther King, Jr. — Monday
- 2027-02-15 Washington's Birthday — Monday
- 2027-05-31 Memorial Day — Monday
- 2027-06-18 Juneteenth National Independence Day — Friday (substitute, because 19 June is a Saturday)
- 2027-07-05 Independence Day — Monday (substitute, because 4 July is a Sunday)
- 2027-09-06 Labor Day — Monday
- 2027-10-11 Columbus Day — Monday
- 2027-11-11 Veterans Day — Thursday
- 2027-11-25 Thanksgiving Day — Thursday
- 2027-12-24 Christmas Day — Friday (substitute, because 25 December is a Saturday)
- 2027-12-31 New Year's Day 2028 — Friday (substitute)

### Texas state holidays: closures, skeleton crew, optional and named-only

The US-TX lane is broader than the federal list and is not one kind of day. The registry rows split as follows.

- **State offices closed:** 1 January (New Year's Day), 18 January (Martin Luther King, Jr. Day), 15 February (Presidents' Day), 31 May (Memorial Day), 6 September (Labor Day), 11 November (Veterans Day), 25 November (Thanksgiving Day) and 25 December (Christmas Day, a Saturday; the state schedule does not move a Saturday holiday).
- **Legal holiday not moved:** 4 July (Independence Day) falls on a Sunday; the state schedule prints the legal date and no substitute weekday, so it is not counted as an office-closure weekday.
- **State holiday with skeleton crew:** 19 January (Confederate Heroes Day), 2 March (Texas Independence Day), 21 April (San Jacinto Day), 27 August (Lyndon Baines Johnson Day). These are printed as state holidays but the schedule marks them "skeleton crew", not a full office closure.
- **Optional holidays:** 26 March (Good Friday), 2-3 October (Rosh Hashanah), 11 October (Yom Kippur), 31 March (Cesar Chavez Day, optional and the agency remains open).
- **Named-only or non-legal dates:** 19 June (Emancipation Day in Texas) falls on a Saturday and the registry marks it "not observed"; 24 December (Christmas Eve) and 26 December (day after Christmas) are state-agency closures in the schedule but are marked "not a legal holiday"; 26 November (Friday after Thanksgiving) is a state holiday but not a legal holiday.
- **Recognition day, not a closure:** Columbus Day (11 October) is a recognition day whose offices the statute requires to stay open, so no US-TX closure row is recorded for it.

The practical reading: most Texas closure days fall on a Monday, Thursday or Friday, and the skeleton-crew days include two Tuesdays (19 January, 2 March), a Wednesday (21 April) and a Friday (27 August), so they are not full office closures. **No federal *observed* holiday falls on a Saturday in 2027, but two statutory dates do**: Juneteenth on 19 June (observed Friday 18 June) and Christmas Day on 25 December (observed Friday 24 December). The state schedule moves neither the Saturday Christmas nor the Sunday Independence Day.

### Austin ISD breaks touching 2027

- 2026-12-21..2027-01-04 Winter Break (the 2027 tail is 1-4 January)
- 2027-01-18 Martin Luther King Jr. Day holiday
- 2027-02-15 Presidents' Day student holiday
- 2027-03-10 Eid al-Fitr student holiday
- 2027-03-15..2027-03-19 Spring Break
- 2027-03-26 Good Friday student holiday / bad-weather makeup day
- 2027-04-30 PLED Day student holiday
- 2027-05-31 Memorial Day holiday
- 2027-05-28..2027-08-11 Summer Break (derived complement: 27 May last day of classes, 12 August first day of 2027-28; flagged needs_human_verify in the registry)
- 2027-06-21 Juneteenth observance
- 2027-09-06 Labor Day holiday
- 2027-10-08 PLED Day student holiday
- 2027-10-11 Parent-Teacher Conference Day / student holiday
- 2027-11-01..02 Campus Staff Development / student holidays
- 2027-11-22..26 Fall Break (Thanksgiving week)
- 2027-12-22..2028-01-04 Winter Break
- 2028-01-05 Campus Staff Development / student holiday

What that means for candidate weekdays, stated without recommending any: the SXSW week (15-21 March) sits directly on Austin ISD Spring Break (15-19 March), so downtown venue, hotel and transport demand and family travel coincide. Mid-to-late October has two overlapping city events, the Austin Film Festival (14-21 October) and the Formula 1 USGP (22-24 October). The winter break tail (1-4 January) and the Thanksgiving week (22-26 November) are the other school-travel blocks. No date is selected.

## 8. Every gap, stated

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **Eleven of 22 rooms publish no price.** Their cost is unknown, not zero, and each carries a `cost_unknown` question.
3. **No captured venue page names a transit stop.** All 22 records carry an explicit per-record unknown in `evidence.transit`; no stop is inferred from an address.
4. **Coordinates are Census address-range interpolations, not doors.** All 22 are at `address_range_interpolation` tier; no building or door pin is claimed. Fifteen distinct responses back the 22 rooms (the library's three rooms share one, the Bullock, MACC and AARC pairs and quartets share one each); 6 of the 21 saved responses back no scored room — three closed venues and three refused or dropped lanes.
5. **The 09:00 start fails in most rooms.** The MACC rooms open at 10:00; Thinkery starts no earlier than 18:00; the AARC weekday window begins at 14:00 Monday-Thursday (Friday-Sunday starts at 07:00); 13 records print no hire window at all. Nine rooms print a window reaching 21:00 or later — the library's three rooms (stored closing 23:00) and the MACC's four (22:00), plus the two AARC rooms whose page prints to midnight but whose `closing_time` is stored null and `event_window_status` is `unknown` — yet the MACC's 10:00 opening still misses 09:00.
6. **Stored block prices are not eight-hour totals.** The Central Library amounts are four-hour and two-hour blocks with printed additional-hour rates; the Bullock Austin Room is a four-hour-minimum day rate. The additional-hour charges are in the questions, and no block price is silently multiplied.
7. **Alcohol is unanswered on 21 of 22 records.** Only 800 Congress prints a venue bar route. The TABC licence pages were not captured, so no state fee or filing window is cited.
8. **Food delivery is answered on no record.** Catering is answered on 2 and unknown on 20.
9. **Screen is confirmed on 13 rooms and Wi-Fi on 4.** Nine records publish no screen statement and 18 no Wi-Fi statement.
10. **The South Congress/South Lamar cluster is thin.** The South Congress Hotel event page could not be captured (TLS certificate mismatch, then HTTP 404 on the operator host); The Austin Winery returned no content; Vuka Bouldin Creek is closed. Only the Alamo Drafthouse smallest screen and the Long Center Rollins Studio Theatre are recorded in that cluster.
11. **Two Speakeasy rooms are excluded, not scored.** The Music Lounge and Kabaret Room were found in search results, but the operator page returned HTTP 503 on both urllib and Playwright attempts, so there is no operator capture behind the room table. They are mentioned here so the reader knows the Downtown/Congress cluster could gain two rooms after a successful re-fetch.
12. **Mueller has one venue.** Thinkery is the only captured Mueller room, and its private rentals start no earlier than 18:00.
13. **Three closed venues are kept and separated** (Vuka Bouldin Creek, Vuka North Loop, Austin Convention Center). None enters the scored set.
14. **The registry's Austin ISD summer span is a derived complement**, not a printed break row; the registry flags it `needs_human_verify` and the bundle repeats that flag rather than presenting it as a table.
15. **Texas has more named days than closures.** Skeleton-crew holidays, optional holidays and named-only dates are kept distinct in section 7; a reader should not treat every registry row as an office closure.
16. **The calendar has six rows and only one related row.** ACL Fest 2027 and Fantastic Fest 2027 print no 2027 date on their captured operator pages (both still show the 2026 editions, in `captures/ev_acl.html` and `captures/ev_fantastic.html`), so 2027 is unknown; the Austin Marathon 2027 page returned no content. They are declared gaps, not rows.
17. **Photo coverage is thin but real.** Five operator images across five rooms (all interiors; the Dwell image is marked virtually staged); 17 rooms have no image that identifies the room.
18. **No aggregator evidence is used as a record source.** Every venue record cites an operator page, an operator rate sheet or an operator pricing PDF saved in `captures/`. The one rendered page (Alamo) is the operator's own site.
19. **Mira and Luma were checked, with different limits.** Mira's captured payload holds one Austin 2027 row (SXSW, already sourced from the organiser) and no other; the Luma capture is client-rendered with zero event rows, so no Austin 2027 row could be checked there. Both statements are capture limits, not evidence of absence.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- Austin Public Library — https://library.austintexas.gov/rental
- Dwell Coworking — https://www.dwellcoworking.com/event-space-rental-austin-tx/event-spaces/waller-house-event-space
- 800 Congress — https://800congressevents.com/info-specs/
- Bullock Museum — https://www.thestoryoftexas.com/venue-rentals/; rate sheet https://pricing-sheets.s3.amazonaws.com/8167220b-8e5c-df11-849b-0014c258f21e/b6279cf0d6f47932f510f99c1b8b9d327ae427af/235406fc-32cf-41dc-a2c1-897491135edb
- MACC — https://www.austintexas.gov/macc/rentals
- Distribution Hall — https://www.distributionhall.com/
- The Cathedral — https://thecathedralatx.com/pages/private-events
- Carver Museum — https://www.austintexas.gov/carver/carver-rental-spaces
- Alamo Drafthouse — https://drafthouse.com/austin/venue-rental
- Long Center — https://thelongcenter.org/rollins-studio-theatre/; tech specs https://thelongcenter.org/wp-content/uploads/2026/08/Rollins-Theatre-2026-Tech-Specs.pdf
- AARC — https://www.austintexas.gov/aarc/asian-american-resource-center-rentals-and-reservations
- Archer Hotel — https://archerhotel.com/austin/venues
- Aloft Austin at The Domain — https://www.marriott.com/en-us/hotels/ausal-aloft-austin-at-the-domain/events/
- The Commune — https://www.thecommuneatx.com/events
- Thinkery — https://thinkeryaustin.org/rental-details/
- Closed venues — https://vuka.co/; https://www.austinconventioncenter.com/
- Communities — https://austin.aitinkerers.org/; https://austin-ai.org/; https://stationaustin.org/event/austin-ai-developers-group-meetup; https://www.meetup.com/austin-data-meetup/; https://www.meetup.com/bitcoin-park-austin/; https://www.austinforum.org/events; https://www.meetup.com/atx-startup-network/; https://www.austintechnologycouncil.org/events/; https://www.atxdao.com/events; https://www.meetup.com/pydata-austin/; https://www.meetup.com/austin-deep-learning/; https://texasaialliance.org/home-austin-ai-alliance/austin-ai-alliance-contact/
- Calendar — https://sxsw.com/; https://sxswedu.com/; https://atxfestival.com/; https://austinfilmfestival.com/; https://circuitoftheamericas.com/event/f1/; https://austin.aitinkerers.org/; https://www.aclfestival.com/ and https://fantasticfest.com/ (captured for the 2027 check; both print 2026 editions only, so neither contributes a row)
- Coordinates — https://geocoding.geo.census.gov/geocoder/locations/onelineaddress (per-address queries in `captures/geo/`)
- Holidays — plan-event registry, edition 3778bbbb (read-only; US, US-TX and US-TX:austinisd rows only)
