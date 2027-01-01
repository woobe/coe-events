# Evidence summary — Dallas–Fort Worth 2027, Run A

Access date for every source: **2026-12-13**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no memory-bank edit. Currency USD, sources read in English.

## 1. What was produced

- `venues.raw.json` — **30 room records from 23 operator organisations** (Omni Dallas Hotel, Hyatt Regency Dallas, Sheraton Dallas Hotel, The Joule, Perot Museum, Nasher Sculpture Center, Meadows Museum, Jam Box Events, Mata Hari House, COSIGN Studios, Perimeter Zen, Ninety Seven Pictures, J. Erik Jonsson Central Library, The Texas Theatre, Modern Art Museum of Fort Worth, Fort Worth Museum of Science and History, Amon Carter Museum, Fort Worth Community Arts Center, Gaylord Texan Resort, Hotel Vin Grapevine, The Vine Arts & Events Center, UT Arlington, LOOK Dine-in Cinemas Arlington), schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`, exit code 0, 30 rows), **27 of 30 with a numeric coordinate** traceable to a saved US Census Geocoder response under `captures/geo/` (all address-range interpolation tier); **3 marked unsourced** (Jam Box Events, Ninety Seven Pictures, Fort Worth Community Arts Center — Census returned no match).
- `venues.shortlist.json` — scorer output (`score_venues.py`, exit code 0): **0 eligible / 0 shortlist_ready / 30 lead**, every lead with `score: null` (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date 2026-12-13). Output md5 `a045448ba01e4d3c445892474aed3be2`.
- `venues.closed.json` — **0 records** (empty array). No closed-venue lane was captured; every operator page in the set is a current rental page.
- `communities.raw.json` — **7 records**: 5 active in-person groups and 2 dormant; **7 of 7 carry a stored public contact route**. No record makes a co-host commitment.
- `calendar_conflicts.json` — **3 organiser-dated 2027 rows**, all `related`: Dallas Family Office & High Net Worth Conference (10 March), Mining Disrupt 2027 (22–24 March) and BitBlockBoom 2027 (1–4 April). **0 `major_other` logistics rows.**
- `photos.raw.json` — inventory for all 30 rooms: **8 operator images across 8 rooms** (5 interior room photographs, 2 floor plans, 1 exterior venue sign); **22 rooms have no image that identifies the room**, each listed by name.
- `city_input.json`, `reviewed-inputs.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`, `fx_evidence_2026-12-13.md`.
- `captures/` — every cited page plus the 25 Census geocoder responses and `INDEX.md` mapping file to URL.

Cluster spread: **Dallas Downtown 12** (Omni Arts District 3, three Hyatt Regency rooms, two Sheraton City View rooms, The Joule, Perot Lower Level, Nasher Boardroom, Meadows Founder's Room, two Dallas Central Library rooms), **Dallas Design District 5** (Jam Box, Mata Hari House, COSIGN Studios, Perimeter Zen, Ninety Seven Pictures), **Dallas Oak Cliff 1** (The Texas Theatre), **Fort Worth Cultural District 5** (two Modern rooms, Fort Worth Museum of Science and History, Amon Carter, Fort Worth Community Arts Center), **Arlington/Grapevine 7** (Gaylord Texan Pecos 4, Hotel Vin Tuscany B, two Vine rooms, two UT Arlington rooms, LOOK Screening Room).

## 2. Real yield, and why it looks like this

Dallas–Fort Worth is a **hotel-and-museum capacity market with an inquiry-first private market**. The hotel chains and the large museums publish room-by-room capacity and often withhold the rate; a smaller set of operators (the Dallas Central Library, Nasher, Perot, the Modern, the Vine, COSIGN, Perimeter Zen, LOOK, Jam Box, Ninety Seven and the Fort Worth Community Arts Center) publish a rate.

- **Price is published for half the set.** Fifteen of 30 rooms print a rate; fifteen print none and carry a `cost_unknown` question. The priced set runs from **USD 70** (J. Erik Jonsson Central Library Hamon Training Room and McDermott Rooms — the nonprofit 4+ hour tier of a fee table printed with 1-2hrs/2-4hrs/4+hrs increments, where the 1-2 hour nonprofit rate is USD 50 and the profit/individual row is USD 175/200/250) to **USD 5,000** (Modern Art Museum of Fort Worth Grand Lobby). No stored amount exceeds the USD 5,000 soft budget. Five records are `estimated_from_rate` (printed hourly rate x 8 hours for the 09:00–17:00 fallback: Jam Box USD 100/hr, COSIGN USD 150/hr Mon–Thu, Perimeter Zen USD 125/hr Mon–Thu, Vine Vintage Hall USD 250/hr non-resident, Vine Vintage Room USD 125/hr non-resident); the multiplication is stated in each `rate_estimate_note`.
- **The budget is not the constraint; the start time is.** Two rooms print a window that cannot reach 17:00 (Perot Lower Level, evening-only "7pm to midnight"; Mata Hari House, earliest printed start 12 PM). One prints a daytime-only 09:00–17:00 window (Nasher Boardroom, "Daytime Events 9 a.m. – 5 p.m."). Three print a window supporting a 21:00 finish: COSIGN Studios "9:00 am – 10:00 pm" every day covers both the 09:00 start and the 21:00 finish; Amon Carter "cannot begin prior to 10 a.m. and must end by 10 p.m.", closed Mondays, so the 09:00 start is not covered (the facility opens at 10:00); LOOK "10:30 am – 12:00 am", so the 09:00 start is not covered (the venue opens at 10:30). **Twenty-four records are graded unknown:** 21 print no hours or window information at all, and 3 (Perimeter Zen, Vine Vintage Hall and Vine Vintage Room) print per-day or regular-versus-after-hours structures that yield no single claim-bearing window — each carries an event_window question.
- **Capacity near the brief is common but mostly above it.** Nine rooms sit in the 40–60 band; five print exactly 50 (Omni Arts District 3, Hyatt McMillan, Sheraton City View Room 4, Sheraton City View Room 5, Meadows Founder's Room). Three records carry the `oversized_capacity` flag (Modern Art Museum of Fort Worth Grand Lobby 250, Fort Worth Community Arts Center 400, The Texas Theatre Downstairs Auditorium 670). Two rooms sit below the 40-person floor (Ninety Seven Pictures Renaissance Room 35, Vine Vintage Room 36) and two sit at it (Nasher Boardroom 40 seated, LOOK Screening Room 40), each carrying a capacity question. Five records store `capacity_comfortable` 0 with no published per-room figure captured (The Joule, Amon Carter Museum, Perimeter Zen, and the two Dallas Central Library rooms), and the scorer grades each of those below the floor.
- **Alcohol is a route on seven of thirty records.** Seven records print an alcohol route (Meadows SMU Catering beer/champagne/white wine only; Mata Hari BYOB with MHH bartenders; COSIGN BYO allowed; Perimeter Zen required bartending service for all BYOB events; Texas Theatre bar for an hourly fee; Vine Vintage Hall after-hours only with a TABC-certified bartender and an off-duty Grapevine police officer; LOOK alcohol licence until 12:00 am). The other 23 are unknown; no TABC licence pages were captured.
- **Food delivery is a blind spot.** It is answered on one record only (LOOK: "External catering not allowed", so no outside delivery route); 29 are unknown. Catering is answered yes on 10 records (each with its printed in-house or approved-caterer rule) and unknown on 20.
- **Technical readiness is thin but uneven.** Screen is confirmed on 7 rooms (COSIGN, Perimeter Zen, Texas Theatre, Hotel Vin, Vine Vintage Hall, Vine Vintage Room, LOOK) and Wi-Fi on 3 (COSIGN, Gaylord Texan, Hotel Vin). Recording is confirmed nowhere.
- **Transit is named on the downtown hotel rooms only.** The three Hyatt Regency Dallas records name Union Station (DART Light Rail) from the Visit Dallas directory line "connected by underground concourse to historic Union Station with direct access to DART Light Rail". The other 27 records carry an explicit per-record unknown; no stop is inferred from an address.
- **Accessibility is printed on two operators only.** The Texas Theatre accessibility page prints room-level wheelchair space for the downstairs auditorium and chair-lift/elevator access for the upstairs auditorium. The three Hyatt Regency Dallas records print a venue-level "ADA/Wheel Chair accesible" bullet (spelling as printed). The other 26 records carry an access unknown and a material accessibility question.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 0
lead: 30
top selectable: Amon Carter Museum of American Art — event spaces (capacity not printed) (score null, tier lead)
```

Every one of the 30 rooms is a **lead** with `score: null`, because every record carries at least one material verification question — and all 30 carry an unresolved **accessibility** question, which the scorer treats as material. Several also carry a capacity, cost, location or source_support question. No `eligible` or `shortlist_ready` tier is claimed: eligible needs confirmed screen **and** Wi‑Fi **and** a sourced cost **and** no open questions, and no record has all four; shortlist_ready needs the material questions resolved, and the universal accessibility question keeps every record at lead. The reader decides from the evidence, not from a ranking.

## 4. Verification output

```
venue records: 30
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 27/30 (all address_range_interpolation, US Census Geocoder); 3 unsourced
geo responses saved: 25 in captures/geo/ (21 distinct matched responses back the 27 pinned rooms — the Hyatt trio, Sheraton pair, Dallas Library pair, Modern pair and Vine pair each share one; plus 4 no-match responses — book97, fwcc and the jambox pair — backing the 3 unsourced pins)
records with a printed price or rate: 15   unpriced: 15
priced set range: USD 70 (DPL Hamon/McDermott) to USD 5,000 (Modern Grand Lobby); over soft budget: 0
records naming a transit stop on their own page: 3   explicit unknown: 27
event-window status sourced: 6 (3 allows_to_6, 1 allows_to_5, 2 cannot_to_5)   unknown: 24
screen confirmed: 7   Wi-Fi confirmed: 3   recording confirmed_good: 0
alcohol route/yes: 7/30   alcohol unknown: 23/30   alcohol no: 0/30
food-delivery answered: 1/30 (no)   delivery unknown: 29/30
catering: yes 10 / unknown 20
decision_checks present (catering, food_delivery, alcohol): 30/30
capacity basis: venue_claim 22, seated 1, standing 2, unknown 5
capacity 40-60 band: 9 rooms; capacity exactly 50: 5 rooms
communities: 7 (5 active, 2 dormant) with 7 stored contact routes
calendar rows: 3 (3 related, 0 major_other)
closed venues: 0
```

Photos (`photos.raw.json`):

```
rooms inventoried: 30
unique operator images kept: 8 (8 image records across 8 rooms)
rooms with >=1 verified image: 8
rooms with 0: 22
view_kind: 5 interior, 2 floorplan, 1 exterior
```

`view_kind` is asserted only where the operator's own filename or alt text names the room. The two floor plans (Texas Theatre "Downstairs Auditorium Layout" drawing and Modern "Grand Lobby Floorplan") and the one exterior sign (Jam Box venue sign) are labelled as such, not as room photographs. The Vine images are hotlinked through Wayback because the operator host returns 403 to a direct image fetch. Twenty-two rooms have no image that identifies the room, and each is listed by name in `photos.raw.json`.

## 5. Calendar yield

Three organiser-dated 2027 rows, each found in the Mira gather payload and corroborated on the organiser's own captured page:

- **Dallas Family Office & High Net Worth Conference** — 2027-03-10 (Wednesday), Dallas. The Mira payload prints the row with organizer "DCfinance", link `https://dallas-wealth.com/`, tags ['Conference','Multichain'] and verticals ['Private Markets']; the organiser page prints the meta description "Dallas Family Office & High Net Worth Conference — Dallas, March 10, 2027, George W. Bush Presidential Center". Kind `related`, relevance `fintech`, severity `low`. Venue: George W. Bush Presidential Center (printed on the organiser page).
- **Mining Disrupt 2027** — 2027-03-22..24 (Monday–Wednesday), Dallas/Irving. The Mira payload prints the row with description "The world's largest Bitcoin mining expo, where mining meets AI and HPC. March 22–24, 2027, Irving Convention Center, Dallas."; the organiser page prints the image alt text "Mining Disrupt 2027, March 22–24, 2027, Irving Convention Center, Dallas". Kind `related`, relevance `crypto`, severity `medium`. Venue: Irving Convention Center (printed).
- **BitBlockBoom 2027** — 2027-04-01..04 (Thursday–Sunday), Fort Worth. The Mira payload prints the row with description "Network with fellow Bitcoiners! April 1st-4th, 2027 | The longest running bitcoin conference and celebrating our 10th year."; the organiser page prints the title "BitBlockBoom | The True Bitcoin Conference | Fort Worth 2027" but no exact date or venue in its captured text. Kind `related`, relevance `crypto`, severity `low`. Venue: not printed (Fort Worth city only) — a verification question is attached.

No `major_other` logistics row is recorded: the captured event sources print no citywide festival, race or convention week for Dallas–Fort Worth in 2027.

Not recorded, and declared as gaps rather than rows:

- **Modern Art Museum exhibition** — `captures/modern_events.txt` prints "In the Making: Stories from the Collection" running "October 31, 2026–August 15, 2027". This is an ongoing exhibition run that spans into 2027, not a single dated event, so it is declared as context, not a calendar row.
- **Hotel Vin new ballroom** — `captures/hotelvin.txt` prints "Opening Fall of 2027" for a new 6,000 sq ft event space. A venue expansion with no exact date, not an event.
- **Global AI Nights** — `captures/com_meetup_globalai.txt` prints a series "from December 2026 through January 2027". A span, not a dated 2027 event.
- **AI Tinkerers Dallas Fort Worth** — the chapter page (`captures/com_aitinkerers_dfw.txt`) prints past events through December 2, 2026 and no 2027 date.
- **aitinkerers.org/all_cities** — the live page returned HTTP 403; the Wayback snapshot (`captures/aitinkerers_all.wayback.html`) is a city directory listing "Dallas Fort Worth" among 285 chapters, with no event rows. Recorded as a directory shell.
- **Luma (Joe's Decentralized AI Days calendar)** — `luma.com/decentralized_ai_events?period=past` (`captures/luma_past.html` plus `luma_past.txt`) is a client-rendered date-picker shell with zero event rows, so no Dallas–Fort Worth 2027 row could be checked. This is a capture limit, not evidence about the calendar.

## 6. Community yield

Five active in-person groups. **AI Tinkerers Dallas Fort Worth** runs monthly demo nights and prints an in-person December 2, 2026 event (JSON-LD `startDate` 2026-12-02T18:30:00-06:00, `OfflineEventAttendanceMode`) with Kiln and Walmart as sponsors. **Dallas AI** (13,845 members) prints a December 17, 2026 holiday party at Kiln in Plano and events on 2026-12-10, 2026-11-17, 2026-11-12 and 2026-11-05. **Dallas AI Developers Group** (3,620 members) prints a December 16, 2026 Enterprise AI Meetup at 5445 Legacy Dr, Plano, plus webinars. **DFW Emerging Technologies** (1,972 members) prints a December 9, 2026 party at Improving in Plano and crypto/AI mixers. **Global AI Dallas / Fort Worth** (3,046 members) prints a December 14, 2026 Global AI Nights in Plano and events through 2026-10-27.

Two dormant. **Dallas Blockchain** (1,338 members, the Texas Blockchain Council's Dallas meetup) prints no event after 2024-02-22, and the council's own Dallas events page rendered as a navigation shell. **DFW Data Science** (3,779 members) prints no event after 2025-05-13. The two dormant groups are kept as audience context, never presented as fresh.

The honest shape: **the AI layer is large and builder-led (Dallas AI, Dallas AI Developers Group, AI Tinkerers, Global AI), the Web3 layer is anchored by the Texas Blockchain Council but dormant on the captured page, the data layer is one dormant group, and no dedicated start-up group was captured.** Three start-up lanes were refused: Capital Factory Dallas (HTTP 404), Meetup `/dfw-startup` (group-not-found shell), and Dallas Startup Week (Cloudflare 403 on both the direct fetch and the `r.jina.ai` reader). All 7 retained groups carry a stored public contact route.

## 7. Holiday interaction (from the registry, not invented)

Source: the plan-event holiday registry edition **e03d9ce2** (SHA-256 `e03d9ce2a0410e5d74d6ccf1cb3c53884a6a858125e18d61ba1620de956f72f5`, frozen by the WAVE1-MERGE card and pending final review) — the **US** (federal public) and **US-TX:dfw** (Dallas ISD school) rows, read-only. No US-TX state-office rows are used for this city. No weekday is selected or ranked.

### Federal public holidays in 2027 (US row)

The US lane attests 2027-01-01..2028-01-07 in one coverage row: "the federal holidays in the span are the eleven 2027 rows plus the 31 December 2027 observance of New Year's Day 2028". Eight rows carry `observance: actual` and four carry `observance: substitute`:

- 2027-01-01 New Year's Day — Friday (actual)
- 2027-01-18 Birthday of Martin Luther King, Jr. — Monday (actual)
- 2027-02-15 Washington's Birthday — Monday (actual)
- 2027-05-31 Memorial Day — Monday (actual)
- 2027-06-18 Juneteenth National Independence Day — Friday (substitute, because 19 June is a Saturday)
- 2027-07-05 Independence Day — Monday (substitute, because 4 July is a Sunday)
- 2027-09-06 Labor Day — Monday (actual)
- 2027-10-11 Columbus Day — Monday (actual)
- 2027-11-11 Veterans Day — Thursday (actual)
- 2027-11-25 Thanksgiving Day — Thursday (actual)
- 2027-12-24 Christmas Day — Friday (substitute, because 25 December is a Saturday)
- 2027-12-31 New Year's Day 2028 — Friday (substitute, because 1 January 2028 is a Saturday)

### Dallas ISD school year (US-TX:dfw row, verbatim spans)

The US-TX:dfw lane carries three coverage rows — **DISD-COV-01** 2027-01-01..2027-05-26 (dated_table), **DISD-COV-02** 2027-05-27..2027-08-09 (derived_complement, `needs_human_verify` true) and **DISD-COV-03** 2027-08-10..2028-01-07 (dated_table) — and 24 school-day rows. The spans, copied verbatim from the registry rows:

- 2026-12-21..2027-01-04 Winter Break (the 2027 tail is 1-4 January)
- 2027-01-05 PD / Student Holiday
- 2027-01-18 Martin Luther King Jr. Day
- 2027-02-15 Presidents Day
- 2027-03-15..2027-03-19 Spring Break
- 2027-03-26 Student / Staff Non-School Day (unnamed closure) — `needs_human_verify` true
- 2027-03-29 Inclement Weather Day (substitute workday)
- 2027-04-19 Inclement Weather Day (substitute workday)
- 2027-05-27 Teacher Work Day / Student Holiday
- 2027-05-31 Memorial Day
- 2027-06-19 Juneteenth (falls on a Saturday)
- 2027-05-27..2027-08-09 Summer Break (rule_derived complement, `needs_human_verify` true)
- 2027-07-04 District Holiday (falls on a Sunday) — `needs_human_verify` true
- 2027-08-02 Professional Dev / Teacher Workday / Student Holiday
- 2027-08-03..2027-08-05 Professional Development / Student Holiday
- 2027-08-06 Teacher Workday / Student Holiday
- 2027-08-09 Teacher Workday / Student Holiday
- 2027-09-06 Student / Staff Holiday
- 2027-10-07..2027-10-08 Student / Staff Holiday
- 2027-10-11 Professional Development / Student Holiday
- 2027-11-02 Professional Development / Student Holiday
- 2027-11-22..2027-11-26 Student / Staff Holiday
- 2027-12-20..2028-01-03 Student / Staff Holiday (winter break range)
- 2028-01-04 Professional Development / Student Holiday

What that means for candidate weekdays, stated without recommending any: most federal closure days fall on a Monday or Thursday, with four observed substitutes (Juneteenth Friday 18 June, Independence Day Monday 5 July, Christmas Friday 24 December, New Year's Day Friday 31 December). The Dallas ISD school-travel blocks touching 2027 are the winter-break tail (1-4 January), spring break (15-19 March), the derived summer span (27 May-9 August), the fall break (22-26 November) and the winter break (20 December-3 January). The three organiser-dated 2027 events sit outside the school-break blocks: 10 March (Wednesday) is before spring break, 22-24 March (Monday-Wednesday) is just after it and near the 26 March unnamed closure, and 1-4 April (Thursday-Sunday) is after the 29 March inclement-weather substitute workday. No date is selected.

## 8. Every gap, stated

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **Fifteen of 30 rooms publish no price.** Their cost is unknown, not zero, and each carries a `cost_unknown` question. The priced set runs from USD 70 to USD 5,000; several stored amounts are block or session prices, not eight-hour totals.
3. **Transit is named on only 3 records** (the Hyatt Regency Dallas rooms via Union Station DART Light Rail). The other 27 carry an explicit per-record unknown; no stop is inferred from an address.
4. **Three pins are unsourced.** Jam Box Events, Ninety Seven Pictures and Fort Worth Community Arts Center returned no Census address match; their `latitude`/`longitude` are null and `geo_tier` is `unsourced`. The other 27 are address-range interpolations, not doors.
5. **The 09:00 start fails in most rooms.** Two rooms cannot reach 17:00, one is daytime-only, three support a 21:00 finish (only COSIGN also covers a 09:00 start; Amon Carter opens 10 a.m. and LOOK 10:30 a.m.), and 24 are graded unknown (21 print no hours or window information; Perimeter Zen, Vine Vintage Hall and Vine Vintage Room print per-day or regular-versus-after-hours structures that yield no single claim-bearing window, each with an event_window question).
6. **Every record carries a material accessibility question**, so all 30 rooms grade as lead. The Texas Theatre prints room-level accessibility and the Hyatt rooms print a venue-level ADA bullet, but no other operator prints a room-level statement.
7. **Alcohol is a route on 7 of 30 records.** No TABC licence pages were captured, so no state fee or filing window is cited.
8. **Food delivery is answered on one record** (LOOK, external catering not allowed). Catering is answered yes on 10 and unknown on 20.
9. **Screen is confirmed on 7 rooms and Wi-Fi on 3.** Recording is confirmed nowhere.
10. **No closed venue was found.** `venues.closed.json` is empty; the empty file is a declared result, not an omission.
11. **No dedicated start-up group was captured.** Three start-up lanes were refused (Capital Factory Dallas 404, Meetup `/dfw-startup` group-not-found, Dallas Startup Week Cloudflare 403 direct and via reader).
12. **The calendar has three rows and no major_other logistics row.** The Modern exhibition, the Hotel Vin opening and the Global AI Nights series are dated spans, not single events, and are declared as context. The AI Tinkerers chapter prints no 2027 date. The Luma capture is a client-rendered shell with zero event rows.
13. **Photo coverage is thin.** Eight operator images across eight rooms (5 interior, 2 floor plans, 1 exterior sign); 22 rooms have no image that identifies the room.
14. **The registry's Dallas ISD summer span is a derived complement**, not a printed break row; the registry flags it `needs_human_verify` and the bundle repeats that flag rather than presenting it as a table. The 26 March unnamed closure and the 4 July district holiday also carry `needs_human_verify` in the registry.
15. **Some records cite a marketplace or directory page rather than the operator's own page.** COSIGN Studios and LOOK Dine-in Cinemas Arlington cite Tagvenue listings; the three Hyatt Regency Dallas rooms cite the Visit Dallas directory page (the hyatt.com meetings page returned 403 and its Wayback snapshot prints no room table for McMillan, Cockrell or Aerial Queen); the two Vine rooms cite the gograpevine.com city listing; and the Fort Worth Community Arts Center cites the Wedding Spot listing plus the city's Wayback fee page. Each claim names the captured page that prints it, and the operator's own page was captured where one exists (the Texas Theatre, Museum and hotel-chain pages are operator or chain pages).

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- Omni Dallas Hotel — https://www.omnihotels.com/hotels/dallas/meetings (Wayback snapshot)
- Hyatt Regency Dallas — https://www.visitdallas.com/directory/hyatt-regency-dallas-hotel-meeting-space; https://www.hyatt.com/hyatt-regency/en-US/dfwrd-hyatt-regency-dallas/meetings (Wayback)
- Sheraton Dallas Hotel — https://www.marriott.com/en-us/hotels/daldh-sheraton-dallas-hotel/events/
- The Joule — https://www.thejouledallas.com/catering-events/spaces-places (Wayback)
- Perot Museum — https://www.perotmuseum.org/events/host-an-event; rate packet https://prod-partyslate.s3.amazonaws.com/prices-pdf/4539/Perot%20Museum%20of%20Nature%20and%20Science%20Special%20Event%20Rentals%20Packet%202025.pdf
- Nasher Sculpture Center — https://www.nashersculpturecenter.org/reserve-venue/corporate-events
- Meadows Museum — https://meadowsmuseumdallas.org/facility-rentals/
- Jam Box Events — https://jamboxevents.com/locations/dallas
- Mata Hari House — https://mataharihouse.com/
- COSIGN Studios — https://www.tagvenue.com/us/rooms/dallas/82504/cosign-studios/entire-venue
- Perimeter Zen — https://www.perimeterzen.com/index.php/booking/item/14-content-demo-212
- Ninety Seven Pictures — https://book97.com/book-event-venue/
- Dallas Central Library — https://www.dallaslibrary.org/services/meeting-rooms
- The Texas Theatre — https://thetexastheatre.com/rentals/booking-your-event; https://thetexastheatre.com/about/accessibility; https://dh22.thetexastheatre.com/book-your-event/
- Modern Art Museum of Fort Worth — https://www.themodern.org/events-modern
- Fort Worth Museum of Science and History — https://www.fwmuseum.org/event-rentals/
- Amon Carter Museum — https://www.cartermuseum.org/event-inquiry-form
- Fort Worth Community Arts Center — https://www.wedding-spot.com/venue/5162/fort-worth-community-arts-center/; https://www.fortworthtexas.gov/departments/parks/services/community-center-rental-fees (Wayback)
- Gaylord Texan Resort — https://www.marriott.com/en-us/hotels/dalgt-gaylord-texan-resort-and-convention-center/events/
- Hotel Vin Grapevine — https://www.hotelvin.com/meetings-events
- The Vine Arts & Events Center — https://gograpevine.com/listing/thevine (Wayback)
- UT Arlington — https://www.uta.edu/campus-ops/student-centers/events/meeting-rooms; https://www.utacollegepark.com/events/corporate-and-private-events/index.php
- LOOK Dine-in Cinemas Arlington — https://www.tagvenue.com/us/rooms/dallas/50811/look-dine-in-cinemas-arlington/screening-room
- Communities — https://dallas.aitinkerers.org/; https://www.meetup.com/dal-ai/; https://www.meetup.com/dallas-ai-ml-data-developers-group/; https://www.meetup.com/dbdlt-meetup/; https://www.meetup.com/dfw-data-science/; https://www.meetup.com/dfw-emerging-technologies/; https://www.meetup.com/nodebotsdfw/; https://texasblockchaincouncil.org/dallasevents
- Calendar — https://miragather.com/; https://miragather.com/?tab=side; https://miragather.com/ai; https://dallas-wealth.com/; https://miningdisrupt.com/; https://www.bitblockboom.com/; https://aitinkerers.org/all_cities (Wayback); https://luma.com/decentralized_ai_events?period=past
- Coordinates — https://geocoding.geo.census.gov/geocoder/locations/onelineaddress (per-address queries in `captures/geo/`)
- Holidays — plan-event registry, edition e03d9ce2 (read-only; US and US-TX:dfw rows only)