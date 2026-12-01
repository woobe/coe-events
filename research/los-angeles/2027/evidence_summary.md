# Evidence summary — Los Angeles 2027, Run A (deep, from scratch)

Access date for every source: **2026-12-01**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no memory-bank edit. Currency USD, sources read in English.

## 1. What was produced

- `venues.raw.json` — **21 venue records from 11 source pages across 9 operator organisations**, schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **21 of 21 with a numeric coordinate** traceable to a saved Photon response under `captures/geo/` (14 building tier, 6 park-area tier, 1 street tier).
- `venues.shortlist.json` — scorer output: **0 eligible / 13 shortlist_ready / 8 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **2 records**: Pasadena Central Library ("CURRENTLY UNAVAILABLE" in the library's own directory) and The Container Yard ("currently under construction while seeking new tenants").
- `communities.raw.json` — **7 records**: 3 active, 3 intermittent, 1 dormant; **7 of 7 carry a stored public contact route**; none claims co-host openness.
- `calendar_conflicts.json` — **3 organiser-dated 2027 rows, all `major_other`**: the Rose Parade (1 January), the ASICS Los Angeles Marathon (7 March) and Anime Expo (2-5 July).
- `photos.raw.json` — photo inventory for all 21 rooms: **10 verified operator images kept across 7 rooms**, 14 rooms with no image that identifies the room, each with a recorded reason.
- `city_input.json`, `reviewed-inputs.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.
- `captures/` — 109 top-level capture files (HTML pages, four PDFs and their text extractions) plus `INDEX.md` and 18 files under `geo/`, including the ABC daily-licence pages and the HTTP 403/404/429 bodies that close the blocked lanes.

Cluster spread: **Downtown/Arts District 4** (three La Kretz rooms, JANM), **Santa Monica 7** (six city park rooms, Miles Memorial Playhouse), **Culver City 3** (SmogShoppe, two Culver Hotel rooms), **Pasadena 7** (three Maxwell House rooms, two Pasadena library rooms, two FUMC rooms). The closed file adds two more: The Container Yard (Arts District) and Pasadena Central Library.

## 2. Real yield, and why it looks like this

Los Angeles is a **civic-facility and non-profit-hall market with a handful of priced commercial rooms**. The city's own park and library systems print capacity and price and answer the alcohol question in writing; commercial hotels and event venues publish room character and withhold both capacity and price.

- **Price is mostly public.** Fifteen of 21 rooms print a rate or a free-use rule. The priced set runs from **USD 0.00** (both Pasadena library rooms, free to groups that charge no admission) to **USD 2,400.00** (La Kretz Amphitheater full-day). The paid middle is crowded: USD 376.00 (Joslyn Park Craft Room at the non-resident $47/hour × 8), USD 500.00 (Maxwell House Dining Room nonprofit day), USD 700.00 (Maxwell House Living Room), USD 764.00 (Joslyn and Marine auditoriums at $95.50/hour × 8), USD 1,200.00 (La Kretz Board Room), USD 1,750.00 (Maxwell House first floor), USD 2,000.00 (La Kretz Classroom 401) and USD 2,400.00 (La Kretz Amphitheater). **No record approaches the USD 5,000 soft budget**, so the budget question in Los Angeles is not "can we afford a room" but "does the room take 50 people at 09:00 on a Saturday".
- **Capacity is the binding constraint, not price.** Twelve records print a capacity between 40 and 125 that can fit a 50-person brief; three print 25 (La Kretz Board Room), 36 (Lamanda Park) and 150 (SmogShoppe); five print no capacity at all and are leads. The cheapest rooms (the library rooms) open at 10:00; the only room at 150 is four times the brief.
- **The 09:00 start is the real filter.** Six Santa Monica park rooms open at 08:00 and close at 23:00 — the only records in the bundle that evidence the preferred 09:00-21:00 interval. La Kretz supports 09:00-17:30 with after-hours fees beyond. The Pasadena library rooms open at 10:00 and cannot host a 09:00 start. Nine records publish no window at all.
- **Alcohol is a licensing question everywhere and a prohibition in two systems.** Santa Monica parks forbid alcohol outright (six rooms) and FUMC Pasadena forbids it on the premises (two rooms). No venue page publishes an alcohol permission for a rented room; the California ABC daily-licence route is recorded in `reviewed-inputs.json` with fees and the ten-day filing window.
- **Transit is the weakest field, and it is empty.** **No room names a metro or bus stop on its own page** — not one. The nearest station is an explicit unknown on all 21 records rather than a stop inferred from an address. Los Angeles is a city where that gap matters, and it is the first thing a human should fill in.
- **Technical readiness is good where it exists.** Screen is confirmed on 11 rooms (La Kretz, Maxwell House, the Pasadena library rooms, the Culver Hotel), Wi-Fi on 10 (La Kretz, Maxwell House, the library system). Recording is confirmed nowhere: the La Kretz rooms list projector/screen and microphones, not a recording package.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 13
lead: 8
top selectable: The Maxwell House — Dining Room (score 0.8300, tier shortlist_ready)
```

Top five by score (from `venues.shortlist.json`):

```
0.8300  The Maxwell House — Dining Room                availability_unconfirmed,final_quote_required
0.8220  The Maxwell House — Living Room                availability_unconfirmed,final_quote_required
0.6865  La Kretz Innovation Campus — Amphitheater      availability_unconfirmed,final_quote_required
0.6425  La Kretz Innovation Campus — Classroom 401     capacity_40_49,availability_unconfirmed,final_quote_required
0.6350  Joslyn Park — Craft Room                       screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
```

The eight leads, and why each is a lead rather than a shortlist option:

```
FUMC Pasadena — Fellowship Hall          175-300 venue claim, no price; oversized for a 50-person brief
JANM — rentable spaces                    no room, capacity or price printed; Pavilion closed until 2027-01-23
La Kretz — Board Room 136                 25 seated, below the 40-seat core threshold
Miles Memorial Playhouse                  no seat count printed; proposals open 2027-05-01
Pasadena Public Library — Lamanda Park    36 seated, below the 40-seat core threshold
The Culver Hotel — Crystal Dining Room    no room capacity or price; venue-wide 10-350 range only
The Culver Hotel — Parisian Room          no room capacity or price; venue-wide 10-350 range only
The Maxwell House — Entire First Floor    no capacity printed for the buyout
```

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 21
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 21/21 (14 building tier, 6 park area, 1 street)
geo responses saved: 17 address queries + summary.json
records with a printed price or free-use rule: 15   unpriced: 6
records naming a transit stop on their own page: 0   unknown: 21
event-window status sourced: 12 (6 allows_to_6, 4 allows_to_5, 2 cannot_to_5)
screen confirmed: 11   Wi-Fi confirmed: 10   recording confirmed_good: 0   likely_good: 4
alcohol unknown: 10/21   alcohol route_only: 3/21 (Maxwell House bartending requirement)   alcohol no: 8/21   alcohol yes: 0/21
food-delivery unknown: 21/21
catering: yes_outside_allowed 3 / in_house_only 2 / unknown 16
decision_checks present (catering, food_delivery, alcohol): 21/21
over soft budget: 0
capacity basis: seated 6 / venue_claim 10 / unknown 5
communities: 7 (3 active, 3 intermittent, 1 dormant) with 7 stored contact routes
calendar rows: 3
```

Photos (`photos.raw.json`):

```
rooms inventoried: 21
verified operator images kept: 10
rooms with >=1 verified image: 7
rooms with 0: 14
```

`view_kind` is asserted only where the operator's own alt text or filename names the room or space; nothing is labelled from a visual inspection. The 14 rooms with no kept image are five of the six Santa Monica park rooms (Marine Park Auditorium carries a kept operator image; the city page carries no room photography for the other five), Miles Memorial Playhouse, the three Maxwell House rooms (Squarespace CDN filenames carry no room name), the two FUMC rooms (stock photography), SmogShoppe, the Culver Hotel Crystal Dining Room and the Lamanda Park library room.

## 5. Calendar yield

Three organiser-dated 2027 rows, each read from the organiser's own page:

- **Rose Parade 2027** — 2027-01-01, Pasadena. The organiser prints "January 1, 2027 | 8:00 AM - 10:00 AM | Orange Grove Blvd. & Colorado Blvd." and a published closure window: "Route closures will take effect beginning at 10 p.m. on December 31 through 2 p.m. on January 1, along Colorado Blvd." Logistics record: `major_other`, relevance `other`, severity `none`.
- **ASICS Los Angeles Marathon 2027** — 2027-03-07, Los Angeles. The organiser prints the date in the page heading and offers "Register for 2027". Logistics record: `major_other`, relevance `other`, severity `none`; the closure map is carried as a verification question because the page prints none.
- **Anime Expo 2027** — 2027-07-02..05, Los Angeles Convention Center (Downtown). The organiser's hero block prints "Anime Expo / July 2-5, 2027 / Los Angeles Convention Center", and the page describes "tens of thousands of enthusiastic fans" over the Independence Day weekend. Logistics record: `major_other`, relevance `other`, severity `none`; the halls used in 2027 are carried as a verification question.

No `related` row is recorded, and that is an honest result rather than an oversight: the AI/Web3 2027 dates that would qualify sit behind blocked pages. **LA Tech Week 2027** (13-19 September per the organiser's snippet) could not be captured because `tech-week.com/la` served a Vercel security checkpoint on every attempt; **LA Hacks 2027** prints only "Mid-April 2027"; **LA Pride 2027** is not organiser-dated; **SIGGRAPH 2027** is in Anaheim, a different city; **AWS Summit Los Angeles** prints no 2027 date; **CicLAvia** prints no 2027 dates. No date was invented for any of them.

The shape, recorded without ranking any week: New Year's Day carries the Rose Parade in Pasadena; March carries the marathon on the 7th; the July 4 weekend carries Anime Expo downtown. **No date is recommended here**; which week to use is a decision for the reader.

Date-commitment check, run for this revision: every `.md`/`.json` in `research/los-angeles/2027` was tested, excluding `captures/` and this summary. Seventeen terms were tested — `recommend a date`, `recommended date`, `date recommendation`, `best week`, `best date`, `best time`, `most useful`, `single most`, `ideal date`, `ideal week`, `optimal date`, `preferred date`, `proposed date`, `target date`, `hold the date`, `commit to`, `works best`:

```
date-commitment check: 17 terms, 11 files, 0 raw matches
scope: research/los-angeles/2027/**/*.md and *.json, excluding captures/ and evidence_summary.md
```

`city_input.json` has `"target_date": null` and `"date_window": "2027-01-01 to 2027-12-31"`. The list is lexical only, so every calendar inference and this summary were read by hand as well as grepped; no week is ranked as the best or most useful time to run the event.

## 6. Community yield

Three active in-person groups. **AI Tinkerers Los Angeles** lists seven dated 2026 builder meetups from 19 May to 20 November and a sponsor bench (Timepoint AI, Oxen.ai, The Kinn); it prints no LA member count and no venue. **LA AI Developer Group** (2,691 members) met on 1 December 2026 and 14 November 2026 at McKay's in the Radisson Mid-City Hotel. **CryptoMondays LA** (3,624 members) met monthly at Santa Monica Brew Works through the first half of 2026 (8-27 attendees per edition) and ran a Culver City edition at Public School 310 on 9 November 2026.

Three intermittent. **AI LA** prints "over 30,000 members" and one upcoming 2 December 2026 event in DTLA, but no past-dated in-person event, so it is graded intermittent and its size is stored as a site claim. **Los Angeles Data Science, Machine Learning, AI** (2,216 members) is digital-first in the capture. **Startup Grind Los Angeles** lists repeated in-person "Weekly Meetup at the Kinn" events without printed dates.

One dormant: **PyData SoCal** (2,115 members) — the group's listed past events are SciPy 2025 in Tacoma, PyData London and PyData Virginia; no Los Angeles room event appears.

The honest shape: **the AI scene is real, in-person and builder-heavy; Web3 is one monthly bar meetup with a large list; the largest data audience is dormant.** No group publishes sponsorship or co-host language, so `cohost_open` is false on all seven and the strongest co-host candidates are graded on their event programmes, not on a promise.

## 7. Holiday interaction (from the registry, not invented)

Source: the plan-event holiday registry edition **b0d07329** — the **US**, **US-CA** and **US-CA:lausd** rows, read-only. 2027 has 52 Saturdays; the first is 2027-01-02 and the last is 2027-12-25.

Federal (US) holidays in 2027 and their weekdays, as held in the registry:

- 2027-01-01 New Year's Day — Friday
- 2027-01-18 Birthday of Martin Luther King, Jr. — Monday
- 2027-02-15 Washington's Birthday — Monday
- 2027-05-31 Memorial Day — Monday
- 2027-06-18 Juneteenth National Independence Day — Friday (substitute)
- 2027-07-05 Independence Day — Monday (substitute, because 4 July is a Sunday)
- 2027-09-06 Labor Day — Monday
- 2027-10-11 Columbus Day — Monday
- 2027-11-11 Veterans Day — Thursday
- 2027-11-25 Thanksgiving Day — Thursday
- 2027-12-24 Christmas Day — Friday (substitute, because 25 December is a Saturday)
- 2027-12-31 New Year's Day 2028 — Friday (substitute)

California (US-CA) adds state rows the federal layer does not carry, several of them on Saturdays:

- 2027-02-06 Lunar New Year — **Saturday**
- 2027-02-12 Lincoln Day — Friday
- 2027-03-31 Farmworkers Day — Wednesday
- 2027-04-24 Genocide Remembrance Day — **Saturday**
- 2027-06-19 Juneteenth — **Saturday**
- 2027-07-04 Independence Day — Sunday, with 2027-07-05 as the observed Monday
- 2027-09-09 Admission Day — Thursday
- 2027-09-24 Native American Day — Friday
- 2027-12-25 Christmas Day — **Saturday**

LAUSD school rows (US-CA:lausd) touching 2027:

- 2027-01-01..2027-01-08 Winter Recess (from the 2026-27 calendar, which runs 2026-12-21..2027-01-08) — school closed
- 2027-03-22..2027-03-26 Spring Recess — Monday to Friday
- 2027-11-25..2027-11-26 Thanksgiving Holiday — Thursday and Friday
- 2027-12-20..2028-01-07 Winter Recess — Monday to Friday

What that means for candidate weekdays, stated without recommending any: **four California or federal holidays fall on Saturdays in 2027** (6 February Lunar New Year, 24 April Genocide Remembrance Day, 19 June Juneteenth and 25 December Christmas Day), while New Year's Day falls on a Friday (1 January) and is a weekday closure. The spring block is dense — 22-26 March (LAUSD recess), 31 March (Farmworkers Day) and 24 April (Genocide Remembrance Day, a Saturday) sit inside five weeks. Late November is the other dense point: 25 November is both a federal holiday and an LAUSD school holiday, and 26 November is a school holiday, so the Thanksgiving week loses two weekdays of school-term normality.

Registry coverage, honestly: the US layer attests 2027-01-01..2028-01-07 in one row. The **US-CA coverage is split into three rows and leaves 2027-10-29 and 2027-11-25 unattested**; 25 November is nevertheless not unknown, because the federal US row carries Thanksgiving Day and the LAUSD row carries the school holiday. The **US-CA:lausd coverage leaves the summer bound 2027-06-05..2027-08-11 unattested**, so the LAUSD summer recess is unknown for the whole of that window and is declared as a gap. There is no city of Los Angeles civic row in the registry, so no city holiday (e.g. any Los Angeles charter holiday) is asserted.

## 8. Every gap, stated

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **Six of 21 rooms publish no price.** Their cost is unknown, not zero, and each carries a `cost_unknown` question.
3. **No room names a transit stop.** All 21 nearest stations are explicit unknowns; no stop is inferred from an address. This is the largest single evidence hole in the bundle.
4. **Coordinates are a geocoder product, not a door.** 14 pins are building tier, 6 are park polygons (the Santa Monica city page prints no street addresses) and 1 is street tier (Lamanda Park). SmogShoppe resolves to the Cullen Street frontage of the 2651 block, not the printed La Cienega line. No exact-venue coordinate is claimed anywhere.
5. **The 09:00 start is unsupported in Pasadena's free rooms.** Both library rooms open at 10:00 and are recorded `cannot_to_5` with the opening-time constraint named. Nine records publish no hire window at all.
6. **Alcohol is unanswered on 10 of 21 records, a vendor route on 3 and prohibited on 8.** No venue page publishes an alcohol permission for a rented room; the ABC daily-licence route is recorded in `reviewed-inputs.json`, but who files it is unknown per room.
7. **Food delivery is unanswered on 21 of 21 records.** The county food-permit pages returned HTTP 404, so no county rule is cited; outside catering is a per-venue question.
8. **The City of Culver City's own rooms are missing.** `culvercity.gov`/`culvercity.org` rental rate and capacity PDFs return HTTP 403 and the headless browser crashes, so the largest municipal room inventory in the Culver City cluster is not recorded. Culver City rests on three records, two of them leads.
9. **Los Angeles Public Library is missing.** `lapl.org` rental and rate pages return HTTP 403; the Central Library's priced rooms are visible only in a search snippet and are not recorded.
10. **WeWork, The Huntington, Annenberg Community Beach House and the Music Center are missing.** 403, 429 and bot-wall responses respectively; none is recorded from a snippet.
11. **The California Endowment's free conference centre was read and rejected**, not missed: its page prints "venues are not available evenings or weekends", which rules out a Saturday programme.
12. **The calendar is thin and has no `related` row.** Three organiser-dated logistics rows; LA Tech Week 2027 could not be captured behind a Vercel checkpoint. No AI/Web3 2027 date is asserted.
13. **The registry's US-CA coverage leaves 2027-10-29 and 2027-11-25 unattested**, and the LAUSD summer bound 2027-06-05..2027-08-11 is unattested.
14. **Photo coverage is thin but real.** 10 images across 7 rooms; 14 rooms have no image that identifies the room.
15. **Two capacity conflicts are carried, not resolved.** La Pintoresca prints 48 seats on the branch page and 53 in the library's own facilities PDF; La Kretz Board Room 136 prints 25 in the rental-list PDF and 18 on the operator's event-space page. Each record keeps the figure it uses explicit and asks for confirmation.
16. **No aggregator evidence.** Every record cites an operator page, an organiser page or an official document saved in `captures/`. Discovery surfaces never appear as a record's `source_url`.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- La Kretz Innovation Campus — https://laincubator.org/event-space/ and https://laincubator.org/wp-content/uploads/LACI-RENTAL-SERVICES-LIST.pdf
- Japanese American National Museum — https://www.janm.org/rentals
- City of Santa Monica community meeting rooms — https://www.santamonica.gov/process-explainers/how-to-reserve-a-community-meeting-room
- Miles Memorial Playhouse — https://cityofsmculturalaffairs.smapply.us/prog/miles_memorial_playhouse_rental_submission_form/
- SmogShoppe — https://www.smogshoppe.com/
- The Culver Hotel — https://www.culverhotel.com/culver-city-meeting-space
- The Maxwell House — https://www.maxwellhousepasadena.com/non-profit
- Pasadena Public Library — https://cityofpasadena.net/library/branches/la-pintoresca-branch and https://cityofpasadena.net/library/wp-content/uploads/sites/11/Facilities-List-20250228.pdf
- First United Methodist Church Pasadena — https://www.fumcpasadena.org/facility-rental
- Closed venues — the Pasadena library facilities PDF above; https://www.thecontaineryard.com/
- Communities — https://la.aitinkerers.org/; https://www.joinai.la/; https://www.meetup.com/aittg-la/; https://www.meetup.com/crypto-mondays-l-a/; https://luma.com/oany4azd; https://www.meetup.com/pydata-socal/; https://www.meetup.com/los-angeles-data-science-machine-learning-ai/; https://www.startupgrind.com/los-angeles/
- Calendar — https://www.lamarathon.com/; https://www.anime-expo.org/; https://tournamentofroses.com/events/rose-parade/
- Alcohol route — https://www.abc.ca.gov/licensing/license-forms/form-abc-221-instructions/ and https://www.abc.ca.gov/licensing/license-fees/application-fee-schedules/
- Coordinates — https://photon.komoot.io/api/ (per-address queries in `captures/geo/summary.json`)
- Holidays — plan-event registry, edition b0d07329 (read-only; US, US-CA and US-CA:lausd rows only)
