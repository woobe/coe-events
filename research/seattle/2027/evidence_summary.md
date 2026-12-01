# Evidence summary — Seattle 2027, Run A (deep, from scratch)

Access date for every source: **2026-12-01**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no memory-bank edit. Currency USD, sources read in English.

## 1. What was produced

- `venues.raw.json` — **24 venue records from 18 source pages across 10 operator organisations** (Seattle Public Library, Seattle Parks and Recreation in two roles, Town Hall Seattle, Block 41, Theatre Off Jackson, MOHAI, Fremont Abbey, Phinney Neighborhood Association, University Heights Center, Meydenbauer Center), schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **24 of 24 with a numeric coordinate** traceable to a saved US Census Geocoder response under `captures/geo/` (all address-range interpolation tier).
- `venues.shortlist.json` — scorer output: **0 eligible / 21 shortlist_ready / 3 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **0 records**. No Seattle venue in the capture set is closed; Theatre Off Jackson's paused rental programme is kept as a live lead instead.
- `communities.raw.json` — **8 records**: 5 active, 2 intermittent, 1 dormant; **8 of 8 carry a stored public contact route**; PyData Seattle is the only record with `cohost_open: true`.
- `calendar_conflicts.json` — **4 organiser-dated 2027 rows, all `major_other`**: Emerald City Comic Con (4-7 March), Seattle International Film Festival (13-23 May), Northwest Folklife (28-31 May) and PAX West (3-6 September).
- `photos.raw.json` — inventory for all 24 rooms: **8 verified operator images across 11 rooms** (3 interiors, 5 community-centre exteriors), 13 rooms with no image that identifies the room, each with a recorded reason.
- `city_input.json`, `reviewed-inputs.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.
- `captures/` — 243 files: 79 HTML pages and their text extractions, 3 PDFs with pypdf text extractions, 17 Census geocoder responses plus `summary.json` and 16 refused Photon attempts, and the 404/403/202/blocked bodies that close the lanes. `captures/INDEX.md` lists every source.

Cluster spread: **Downtown / Pioneer Square / Belltown 6** (three SPL rooms, Town Hall, Block 41, Theatre Off Jackson), **South Lake Union 1** (MOHAI), **Capitol Hill 2** (two Miller rooms), **Queen Anne 2**, **International District / Central District 2** (ID/Chinatown, Yesler), **Fremont / Ballard / Phinney 6** (two Abbey rooms, Phinney Room 7, Ballard x2, Golden Gardens Bathhouse), **West Seattle 2** (Dakota Place, Alki Bathhouse), **University District 1**, **Bellevue 2**.

## 2. Real yield, and why it looks like this

Seattle is a **municipal-and-nonprofit room market with a thin layer of priced commercial venues**. The City publishes room sizes, hourly rates and alcohol rules; the libraries publish rates and capacities; the commercial venues publish atmosphere and capacities but almost never a rate.

- **Price is mostly public, and low.** Seventeen of 24 rooms print a rate. The priced set runs from **USD 496.00** (Seattle Parks community-centre Class A, 8 hours at $62/hour) to **USD 2,240.00** (Golden Gardens Bathhouse, 8 hours at $280/hour before staff and fees). **No record approaches the USD 5,000 soft budget** — the budget is not the constraint in Seattle; the 09:00 start is.
- **The 09:00 start is the real filter.** Seven rooms print a Saturday window that covers the full 09:00-17:00 block, and the scorer grades all seven `allows_to_5`: Queen Anne Room #2 and Room #3 ("Sat: 9:00am-5:00pm"), ID/Chinatown's medium half ("Sat: 9 a.m.- 5 p.m."), Phinney Room 7 ("Saturday & Sunday: 9 am - 5 pm"), and the three Parks indoor buildings — Dakota Place ("Available Hours 6:00 AM - 10:00 PM"), Alki Beach Bathhouse and Golden Gardens Bathhouse (both "Available Hours 6:00 AM to 9:30 PM"). Only the three Parks buildings also cover the brief's preferred 09:00-21:00 window; Town Hall's Mehdi Reading Room prints an end time of 23:30 with no printed start, so it is graded `allows_to_6`. The Central Library opens at 10:00, Ballard at 10:00, Yesler closes at 16:30, University Heights closes at 16:00, MOHAI's daylight hire sits inside 10:00-17:00 and Miller is closed at weekends.
- **Capacity is rarely the problem.** Twelve rooms sit between 60 and 120; the mismatch is in both directions — Block 41 (216 seated), Fremont Abbey Great Hall (251) and SPL Auditorium (275-362) are far above a 50-person brief, while Ballard's Sunset Room (45) is just below it.
- **Alcohol is a licensing question everywhere and a fee line in the City's own schedule.** Seattle Parks prices an alcohol fee ($100 for community-centre rooms, $75 for bathhouse and shelter buildings) with insurance and a rule that alcohol cannot be served during regular operating hours. The Central Library requires case-by-case approval, bonded bartenders and a private event. Town Hall requires liquor liability coverage. Fremont Abbey allows alcohol "with appropriate permits and service". No venue page publishes an alcohol permission for a rented room, and no record is an explicit yes.
- **Transit is thin but not empty.** Two rooms name a station on their own page: University Heights ("a 10-minute walk from the U District Light Rail Station") and Town Hall's Public Transit page ("The Symphony Light Rail station is a four block walk"). The other 22 records each carry an explicit per-record unknown in `evidence.observed_facts` ("the nearest stop is unknown, not inferred"), including Theatre Off Jackson, which prints only "steps from public transit" without naming the stop.
- **Technical readiness is uneven.** Screen is confirmed on 9 rooms (the SPL Auditorium, Golden Gardens, Dakota Place, Town Hall, Block 41, both Abbey rooms, Phinney Room 7, University Heights) and Wi-Fi on only 4 (the three SPL rooms and Golden Gardens). Recording is nowhere confirmed: the SPL Auditorium and both Abbey rooms carry sound and AV packages, which is why all three are graded `likely_good`.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 21
lead: 3
top selectable: Town Hall Seattle — Mehdi Reading Room (score 0.7250, tier shortlist_ready)
```

Top five by score (from `venues.shortlist.json`):

```
0.7250  Town Hall Seattle — Mehdi Reading Room          cost_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.6542  Phinney Center — Room 7                         wifi_unknown,availability_unconfirmed,final_quote_required
0.6494  Dakota Place Park Building                      wifi_unknown,availability_unconfirmed,final_quote_required
0.6325  Fremont Abbey — Gallery                         cost_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
0.6302  International District/Chinatown CC — Medium Half Multipurpose Room   screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.6302  Queen Anne Community Center — Room #2           screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.6302  Queen Anne Community Center — Room #3           screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
```

The fifth rank is a three-way tie at 0.6302 (ID/Chinatown's medium half, Queen Anne Room #2, Queen Anne Room #3); the scorer applies no tie-break, so all three are shown. The next score down is 0.6300, the two Meydenbauer rooms.

The three leads, and why each is a lead rather than a shortlist option:

```
Seattle Public Library — Central Library Auditorium   275 vs 362 capacity conflict; material capacity question
Seattle Public Library — Level 4 Meeting Room 1       200 vs 160 capacity conflict; material capacity question
Seattle Public Library — Level 4 Meeting Room 2       75 vs 60 capacity conflict; material capacity question
```

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 24
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 24/24 (all address_range_interpolation, US Census Geocoder)
geo responses saved: 17 address queries + summary.json
records with a printed price or rate: 17   unpriced: 7
records naming a transit stop on their own page: 2   unknown: 22
event-window status sourced: 18 (7 allows_to_5, 1 allows_to_6, 10 cannot_to_5)   unknown: 6
screen confirmed: 9   Wi-Fi confirmed: 4   recording confirmed_good: 0   likely_good: 3
alcohol route_only: 19/24   alcohol unknown: 5/24   alcohol yes: 0/24
food-delivery unknown: 21/24   delivery_allowed: 3/24
catering: outside_allowed 4 / in_house_available 2 / in_house_only 1 / unknown 17
decision_checks present (catering, food_delivery, alcohol): 24/24
over soft budget: 0
capacity basis: venue_claim 24
communities: 8 (5 active, 2 intermittent, 1 dormant) with 8 stored contact routes
calendar rows: 4
```

Photos (`photos.raw.json`):

```
rooms inventoried: 24
verified operator images kept: 8
rooms with >=1 verified image: 11
rooms with 0: 13
```

`view_kind` is asserted only where the operator's own alt text or filename names the room or the building; nothing is labelled from a visual inspection. Three interiors are kept (SPL Auditorium "Microsoft Auditorium", Theatre Off Jackson "Upstairs from SE Corner", MOHAI "Lakefront Pavilion") and five community-centre exteriors. The 13 rooms with no kept image include the two SPL Level 4 rooms (the gallery names them by donor name with no printed mapping to the room number), the Town Hall Mehdi room (its image alt names the Wyncote space), Phinney Room 7 (only a Room 6 image is published), both Abbey rooms, Block 41, the three bathhouses/shelter buildings and the two Meydenbauer rooms.

## 5. Calendar yield

Four organiser-dated 2027 rows, each read from the organiser's own page:

- **Emerald City Comic Con 2027** — 2027-03-04..07, Seattle Convention Center. The organiser's hero prints "March 4-7, 2027 / Seattle Convention Center". Logistics record: `major_other`, severity `none`.
- **Seattle International Film Festival 2027** — 2027-05-13..23, SIFF Cinemas and venues throughout the city. The page prints "The 53rd annual Seattle International Film Festival will take place May 13–23, 2027". Logistics record: `major_other`, severity `none`.
- **Northwest Folklife Festival 2027** — 2027-05-28..31, Seattle Center. The Seattle Center page prints "The next festival is May 28-31, 2027." Logistics record: `major_other`, severity `none`.
- **PAX West 2027** — 2027-09-03..06, Seattle Convention Center (705 Pike Street). The organiser site prints "Sep 3 - 6, 2027" and the venue address. Logistics record: `major_other`, severity `none`.

No `related` row is recorded, and that is an honest result rather than an oversight: none of the eight captured AI/Web3 groups publishes a 2027 date. **Seattle Tech Week 2027** prints "Dates for Seattle Tech Week 2027 are TBD"; the AI Tinkerers chapter lists only 2026 editions; **Seafair** prints "Seafair Weekend Festival JUL-AUG" with no 2027 date, so no row was invented for it.

The shape, recorded without ranking any week: early March carries the comic convention downtown; mid-May to end-May is the densest block (SIFF, then Folklife over Memorial Day weekend at Seattle Center); early September carries PAX West over Labour Day. **No date is recommended here.**

## 6. Community yield

Five active in-person groups. **AI Tinkerers Seattle** prints 41 events in the last 12 months and meets several times a month in the evening, with the 17 December 2026 Main Track at Foundations Seattle (capacity 150, organiser approval). **Seattle Human-AI Collective (SHAI)** meets biweekly 19:00-21:00 at Capitol Hill breweries, next dated session 14 January 2027 (venue TBD). **Seattle Bitcoin / BitDevs** (1,073 members) runs a monthly Socratic seminar at the Phinney Center under a Bitcoin-only, no-recording, Chatham House rule. **Seattle Startup Friends** (3,763 members) holds first-Tuesday Startup Drinks at Fremont Brewing, with 2027 editions already dated 5 January and 2 February. **New Tech Seattle** meets monthly on the second Tuesday at The Collective in South Lake Union and claims a 60,000+ Northwest membership.

Two intermittent. **PyData Seattle** (4,499 members, 118 past events) is active on paper but its two most recent listed editions are online; it is also the only group printing collaboration language ("always looking for help with logistics, venue coordination, outreach"). **Seattle AI Developers Group** (6,390 members) is the largest list, but its captured December editions are webinars, so it is graded intermittent and flagged as a broadcast channel rather than an in-person host.

One dormant: **Startup Grind Seattle** (4,731 members) — last listed event 10 October 2024 at The Collective; silent for more than 12 months, so never presented as fresh.

The honest shape: **the builder-AI scene is real and in-person and meets several times a month; the data audience is large but currently online-first; Web3 is one monthly Bitcoin seminar; the startup layer is founder-social rather than technical.**

## 7. Holiday interaction (from the registry, not invented)

Source: the plan-event holiday registry edition **e37cb4cc** — the **US**, **US-WA** and **US-WA:sps** rows, read-only. 2027 has 52 Saturdays; the first is 2027-01-02 and the last is 2027-12-25.

Federal (US) holidays in 2027 and their weekdays, as held in the registry:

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

Washington (US-WA) rows: the same federal core, **without Columbus Day** and **with Native American Heritage Day on 2027-11-26 (Friday)** as an extra state holiday.

Seattle Public Schools (US-WA:sps) breaks touching 2027:

- 2027-02-15..2027-02-19 Mid-Winter Break — Monday to Friday
- 2027-04-12..2027-04-16 Spring Break — Monday to Friday
- 2027-11-25..2027-11-26 Thanksgiving & Native American Heritage Day — Thursday and Friday
- 2027-12-22..2027-12-31 Winter Break — Wednesday to Friday, then Monday to Friday
- 2027-06-24..2027-08-25 Summer Break — Thursday to Wednesday (coverage row flagged `needs_human_verify`; complement-only bound)

What that means for candidate weekdays, stated without recommending any: **no federal or Washington holiday falls on a Saturday in 2027** — every federal row is a weekday (Friday, Monday or Thursday). The weekdays most affected are therefore ordinary working days: 1 January (Friday), 18 January (Monday), 15 February (Monday, which is also the first day of SPS Mid-Winter Break), 31 May (Monday, the Monday after Folklife), 18 June (Friday), 5 July (Monday), 6 September (Monday, the Monday of PAX West's Labour Day weekend), 11 November (Thursday), 25-26 November (Thursday-Friday, both federal/state and SPS), and 24 December (Friday). The two dense school blocks are 15-19 February and 22-31 December.

**Venue-level conflict:** Seattle Public Library's own banner says "All locations ... will be closed on Juneteenth, Saturday, June 19", while the registry holds the federal observance on Friday 18 June. 19 June 2027 is a Saturday. The registry is used for the holiday layer; the library banner is recorded here as a venue closure that does not follow the federal substitute day.

Registry coverage, honestly: US and US-WA each attest 2027-01-01..2028-01-07 in one row. The **US-WA:sps coverage is three rows**, and the middle row (2027-06-24..2027-08-25) is flagged `needs_human_verify` because neither SPS calendar prints a summer recess row; the span is attested only as the complement of the 23 June make-up day and the 26 August TRI day. SPS single-day closures named in the coverage evidence (1 January, 18 January, 28 January, 31 May, 18 June) are **not** holiday rows and are therefore not counted as breaks. There is no City of Seattle municipal row in the registry, so no city holiday is asserted.

## 8. Every gap, stated

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **Seven of 24 rooms publish no price.** Their cost is unknown, not zero, and each carries a `cost_unknown` question.
3. **Only two rooms name a transit stop** — University Heights (U District Light Rail Station) and Town Hall (Symphony Light Rail station, four blocks). The other 22 records each carry an explicit per-record unknown in `evidence.observed_facts`, including Theatre Off Jackson, which prints only "steps from public transit" without naming the stop; no stop is inferred from an address.
4. **Coordinates are Census address-range interpolations, not doors.** Photon was unreachable and Nominatim returned 403, so no building-tier pin is claimed anywhere.
5. **The 09:00 start fails in 10 of 24 rooms** — the Central Library opens at 10:00, Ballard at 10:00, MOHAI's daylight hire sits inside 10:00-17:00, University Heights closes at 16:00, Yesler at 16:30, and Miller is closed at weekends. Six rooms publish no hire window at all.
6. **Three SPL capacity conflicts are carried, not resolved** (Auditorium 275 vs 362; Level 4 Room 1 200 vs 160; Level 4 Room 2 75 vs 60). The lower figure is recorded.
7. **Alcohol is unanswered on 5 records and a route on 19.** The LCB pages could not be captured (TLS handshake failure), so no state licence fee or filing window is cited.
8. **Food delivery is unanswered on 21 of 24 records.** The county permit lane is named (temporary food businesses / catering) but no county fee or timeline is asserted.
9. **Wi-Fi is unknown on 20 records** and screen on 15; only the SPL rooms and Golden Gardens publish Wi-Fi.
10. **Fremont Foundry, Impact Hub Seattle, The Cloud Room, Hugo House, KCLS Bellevue rooms and Seattle Center rooms are missing.** Cloudflare 403, a crashed headless browser on a Square Online page, a 114-byte response, HTTP 403, HTTP 202-with-no-body and rate-on-request respectively. None is recorded from a snippet.
11. **Seattle branch library rooms are not recorded** even though they are free and up to 100 people, because no branch prints a room-level capacity in the capture set.
12. **The calendar is thin and has no `related` row.** Four organiser-dated logistics rows; Seattle Tech Week 2027 is TBD and Seafair prints no 2027 date.
13. **The registry's SPS summer bound is flagged**, and SPS single-day closures are not holiday rows.
14. **Photo coverage is thin but real.** 8 images across 11 rooms; 13 rooms have no image that identifies the room.
15. **No aggregator evidence.** Every record cites an operator page, an association page or an official municipal document saved in `captures/`.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- Seattle Public Library — https://www.spl.org/using-the-library/reservations-and-requests/reserve-a-room/central-library-meeting-rooms/rates-and-usage, .../meeting-room-capacity-and-photos, .../catering-information
- Seattle Parks and Recreation — https://www.seattle.gov/parks/reserve/community-center-rentals, https://www.seattle.gov/documents/Departments/ParksAndRecreation/Reserve/Permits/2025-2026%20SPR%20Fees%20and%20Charges.pdf, https://www.seattle.gov/documents/departments/parksandrecreation/reserve/permits/2024_indoor_brochure.pdf
- Community centres — https://www.seattle.gov/parks/community-centers/queen-anne-community-center, .../yesler-community-center, .../ballard-community-center, .../miller-community-center, .../international-districtchinatown-community-center
- Town Hall Seattle — https://townhallseattle.org/rent-a-space/, https://townhallseattle.org/the-mehdi-reading-room/, https://townhallseattle.org/public-transit/
- Block 41 — https://www.block41.com/
- Theatre Off Jackson — https://www.theatreoffjackson.org/rental
- MOHAI — https://mohai.org/support/host-an-event/
- Fremont Abbey — https://www.fremontabbey.org/rent/
- Phinney Neighborhood Association — https://phinneycenter.org/rentals/
- University Heights Center — https://uheightscenter.org/the-auditorium
- Meydenbauer Center — https://www.meydenbauer.com/meeting-rooms/
- Communities — https://seattle.aitinkerers.org/; https://www.meetup.com/pydata_seattle/; https://seattle.pydata.org/; https://www.meetup.com/aittg-seattle/; https://seattleaiclub.com/meetups; https://www.meetup.com/seabtc/; https://www.meetup.com/startupfriends/; https://luma.com/mz9vzii6; https://www.meetup.com/startup-grind-seattle/
- Calendar — https://www.emeraldcitycomiccon.com/; https://www.siff.net/festival; https://seattlecenter.com/events/festivals/northwest-folklife; https://west.paxsite.com/en-us.html
- Food permit lane — https://kingcounty.gov/en/dept/dph/health-safety/food-safety
- Coordinates — https://geocoding.geo.census.gov/geocoder/locations/onelineaddress (per-address queries in `captures/geo/summary.json`)
- Holidays — plan-event registry, edition e37cb4cc (read-only; US, US-WA and US-WA:sps rows only)
