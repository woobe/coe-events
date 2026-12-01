# Evidence summary — Miami 2027, Run A (deep, from scratch)

Access date for every source: **2026-12-01**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no memory-bank edit. Currency USD, sources read in English and Spanish where the operator publishes Spanish.

## 1. What was produced

- `venues.raw.json` — **24 venue records from 13 operator organisations** (Miami-Dade Public Library System, HistoryMiami Museum, CoSuite, Element by Marriott, mindwarehouse, ICONIC Workspaces, Frost Science, The LAB Miami, Rubell Museum, Superblue Miami, New World Center, 1111 Lincoln Road, Newman Alumni Center), schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **24 of 24 with a numeric coordinate** traceable to a saved US Census Geocoder response under `captures/geo/` (all address-range interpolation tier).
- `venues.shortlist.json` — scorer output: **0 eligible / 23 shortlist_ready / 1 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **2 records**: the de la Cruz Collection (permanently closed) and O Cinema Wynwood (location closed). Neither is scored.
- `communities.raw.json` — **13 records**: 6 active, 7 intermittent; **13 of 13 carry a stored public contact route**; Miami AI Hub is the only record with explicit partnership language (`cohost_open: true`).
- `calendar_conflicts.json` — **8 organiser-dated 2027 rows, all `major_other`**: Life Time Miami Marathon (31 January), eMerge Americas (2-4 March), Miami Open (14-28 March), Ultra Music Festival (26-28 March), Israel Tech Week (4-8 April), AI Engineer Miami (26-27 April), Consensus Miami (4-6 May) and AI World Conference America Digital (11-12 May).
- `photos.raw.json` — inventory for all 24 rooms: **5 unique operator images across 6 rooms** (3 exteriors, 3 interiors; the two Element Biscayne Bay rooms share one image); 18 rooms have no image that identifies the room, each with a recorded reason.
- `city_input.json`, `reviewed-inputs.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.
- `captures/` — every cited page plus the 19 Census geocoder responses, the 403/404/bot-challenge bodies that close the refused lanes, and `INDEX.md` mapping file to URL.

Cluster spread: **Downtown / Brickell 9** (Main Library auditorium, HistoryMiami theater and North Lobby, CoSuite Lounge, two Element rooms, mindwarehouse, ICONIC XL Theater, Frost Conference Suite), **Wynwood / Design District / Allapattah 6** (four LAB rooms, Rubell Research Library, Superblue event space), **Miami Beach 5** (three New World Center rooms, 1111 Lincoln Road, Miami Beach Regional Library), **Coral Gables 4** (four Newman Alumni Center rooms).

## 2. Real yield, and why it looks like this

Miami is an **inquiry-first venue market with a small public-rate layer provided by public institutions and one university**. Unlike Seattle, where the City and the library publish room rates, most Miami museums, hotels and event venues publish capacity and atmosphere but withhold the rate; the library system and the University of Miami's Newman Alumni Center are the exceptions.

- **Price is mostly withheld.** Nine of 24 rooms print a rate: the two library auditoriums (for-profit $75/hour; free to nonprofit/educational users), mindwarehouse ($175/hour weekend), ICONIC Workspaces ($999/day), 1111 Lincoln Road ($15,000 peak-season event fee) and the four Newman rooms ($650-$1,250 flat). Fifteen rooms publish no price and carry a `cost_unknown` question.
- **The budget is not the constraint; the start time is.** The priced set runs from **USD 600** (library auditorium, 8 hours at $75/hour) to **USD 15,000** (1111 Lincoln Road, three times the soft budget). Only 1111 is over budget. Three rooms publish a window that covers the full 09:00-17:00 block: **mindwarehouse** (Saturday 08:30-18:00, `allows_to_5`), **ICONIC Workspaces** (Monday-Friday 09:00-17:00, `allows_to_5`; weekend bookings by appointment) and **1111 Lincoln Road** (08:00-23:59, `allows_to_6`), and only 1111 also covers the preferred 09:00-21:00 window. Eighteen records print no hire window at all (`opening_hours` null); the two library auditoriums open at 09:30 and are graded `cannot_to_5`.
- **Capacity is usually above the brief.** The set runs from 40 (New World Center Ensemble Room 3) to 500 (1111 Lincoln Road). Rooms at or near 50: the CoSuite Lounge (50), Element's two Biscayne Bay rooms (50 each), the LAB Dock Flex Space (50), the Newman Toll Library and Tower Room (60 each), mindwarehouse (60) and the ICONIC XL Theater (60). The LAB's flagship halls (200-250), Superblue (300) and 1111 (500) are recorded but flagged `oversized_capacity`.
- **Alcohol is unanswered almost everywhere.** Only mindwarehouse prints a rule — guests may be served, alcohol may not be sold, and a caterer serving it must hold a Florida licence. The other 23 records are unknown; no venue page publishes a room-level permission, and the state licence lane was not captured.
- **Food delivery is a blind spot.** Only mindwarehouse expressly exempts delivery services from its caterer-insurance rule. Catering is answered on 17 records: 2 outside_allowed (mindwarehouse, Rubell), 6 in_house_available (ICONIC, four LAB rooms, Superblue) and 9 in_house_only (Frost, 1111, three New World Center rooms, four Newman rooms).
- **Technical readiness is thin.** Screen is confirmed on 2 rooms (ICONIC XL Theater, Frost Conference Suite) and Wi-Fi on 10 (CoSuite, both Element rooms, mindwarehouse, ICONIC, four LAB rooms, Rubell).
- **Transit is the weakest field.** Three records name a station on their own page: HistoryMiami's theater and North Lobby ("just steps away from the Government Center Metrorail and Metromover") and mindwarehouse ("near Metrorail (Government Center), Metromover (First Street)"). The other 21 carry an explicit per-record unknown — 10 from the first pass and 11 added in review round 2 (three LAB rooms, Rubell, Superblue, two New World Center rooms and four Newman rooms). No stop is inferred from an address.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 23
lead: 1
top selectable: mindwarehouse — Full Floor Space (score 0.7690, tier shortlist_ready)
```

Top ten by score (from `venues.shortlist.json`):

```
0.7690  mindwarehouse — Full Floor Space                       screen_unknown,availability_unconfirmed,final_quote_required
0.7650  ICONIC Workspaces — XL Theater                         availability_unconfirmed,final_quote_required
0.7000  Rubell Museum — Research Library                        cost_unknown,screen_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6550  The LAB Miami — Dock Flex Space                        cost_unknown,screen_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6550  The LAB Miami — LAB Living Room                        cost_unknown,screen_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6365  Newman Alumni Center — Bruce and Robbi Toll Library     screen_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
0.6365  Newman Alumni Center — Tower Room                       screen_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
0.6325  Newman Alumni Center — Multi-Purpose Room A             screen_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
0.5875  Frost Science — Conference Suite                        cost_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.5760  Miami-Dade Public Library System — Main Library Auditorium  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_window_not_supported
```

The single lead is **1111 Lincoln Road — 7th Floor Event Space**: the $15,000 peak-season fee is three times the soft budget and the applicable 2027 tier is unresolved, so the scorer classifies the cost question as material rather than a soft confirm.

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 24
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 24/24 (all address_range_interpolation, US Census Geocoder)
geo responses saved: 19 address queries in captures/geo/
records with a printed price or rate: 9   unpriced: 15
records naming a transit stop on their own page: 3   explicit unknown: 21 (11 added in review round 2)
event-window status sourced: 5 (2 allows_to_5, 1 allows_to_6, 2 cannot_to_5)   unknown: 19
screen confirmed: 2   Wi-Fi confirmed: 10   recording confirmed_good: 0
alcohol route_only: 1/24   alcohol unknown: 23/24   alcohol yes: 0/24
food-delivery delivery_allowed: 1/24   delivery unknown: 23/24
catering: outside_allowed 2 / in_house_available 6 / in_house_only 9 / unknown 7
decision_checks present (catering, food_delivery, alcohol): 24/24
over soft budget: 1
capacity basis: venue_claim 24
communities: 13 (6 active, 7 intermittent) with 13 stored contact routes
calendar rows: 8
closed venues: 2
```

Photos (`photos.raw.json`):

```
rooms inventoried: 24
unique operator images kept: 5 (6 image records across 6 rooms; Element's two rooms share one)
rooms with >=1 verified image: 6
rooms with 0: 18
view_kind: 3 exterior / 3 interior
```

`view_kind` is asserted only where the operator's own alt text or filename names the building, room or installation; nothing is labelled from a visual inspection. The kept images are the two library exteriors ("Main Library Exterior", "Miami Beach Regional Library Exterior"), the Element meeting-space image ("Meeting Space"), the Newman Alumni Center building banner and Superblue's teamLab installation photograph. The 18 rooms without an image include all four LAB rooms, the Rubell Research Library, all three New World Center rooms, the Frost suite, HistoryMiami's theater and lobby, the CoSuite lounge, mindwarehouse, the ICONIC theater and 1111 Lincoln Road.

## 5. Calendar yield

Eight organiser-dated 2027 rows, each read from the organiser's own page:

- **Life Time Miami Marathon and Half 2027** — 2027-01-31, Bayfront Park finish. The race page prints "JANUARY 31, 2027".
- **eMerge Americas 2027** — 2027-03-02..04, Miami Beach Convention Center. The organiser prints "March 2-4, 2027".
- **Miami Open 2027** — 2027-03-14..28, Hard Rock Stadium. The FAQ prints "March 14 – 28, 2027 (subject to change)".
- **Ultra Music Festival 2027** — 2027-03-26..28, Bayfront Park. The festival-info page prints "March 26–28" and "301 N. Biscayne Blvd".
- **Israel Tech Week 2027** — 2027-04-04..08, Miami (day venues not named). The agenda prints "April 4-8, 2027".
- **AI Engineer Miami 2027** — 2027-04-26..27, Downtown Miami (room not named). The page prints "APRIL 26 - 27, 2027 • DOWNTOWN MIAMI".
- **Consensus Miami 2027** — 2027-05-04..06, Miami Beach Convention Center. The organiser prints "May 4-6, 2027".
- **AI World Conference America Digital 2027** — 2027-05-11..12, Miami Beach Convention Center.

No `related` row is recorded, and that is honest: none of the 13 captured AI/Web3 groups publishes a 2027 date. **Miami AI Week** advertises 20-22 August 2027 in Miami Beach but its site returned a Cloudflare challenge on every capture attempt, so no row is asserted. **Art Basel Miami Beach 2027** has not announced dates (the official calendar runs to Basel in June 2027 and prints only the 2026 Miami Beach edition). **Miami Book Fair 2027** dates were not published at access time.

The shape, recorded without ranking any week: late January has the marathon; March is the densest month by far (eMerge 2-4, Miami Open 14-28, Ultra 26-28); April adds Israel Tech Week and AI Engineer Miami; May adds Consensus and AI World in the same week-and-a-half at the Convention Center. **No date is recommended here.**

## 6. Community yield

Six active in-person groups. **Miami AI Hub** (7,000+ community, powered by eMerge Americas) ran its Miami AI Summit on 23 October 2026 at Loews Coral Gables and prints a partnership route. **AI Tinkerers Miami** lists a 20 November 2026 chapter event and belongs to a 281-city network. **Refresh Miami** (16,000+ members, 501(c)(3)) publishes the community calendar that listed the 1 December 2026 South Miami Tech Tuesday. **hello_miami** meets twice weekly — Tuesdays at The DOCK in Wynwood and Thursdays at Moonlighter FabLab in Miami Beach — with a 5 November 2026 start date on its Luma page. **Purple Horizons' South Miami Tech Tuesday** (2,500+ members per Refresh Miami) is listed for 1 December 2026 at Bougainvillea's. **CryptoMondays Miami** (2,561 members) lists 16 November 2026 at The HUB @ Office Logic.

Seven intermittent. **AI Professionals Miami** (1,037 Meetup members) and **AI Builders Miami** (3,425) list events but no dated in-person 2027 session in the captures. **ÁgoraÑ** (nearly 500, Spanish-language, monthly at MDC Wolfson) is dated only through Refresh Miami's March 2026 profile. **Miami BitDevs** lists monthly Socratic seminars through 10 September 2026 only. **Web3 Miami Meetup by bd3.xyz** is a single Luma listing with no date. **Startup Grind Miami** (10,571 members) shows past events only. **PyData Miami** (1,994 members) currently lists a virtual PyData Global event.

The honest shape: **the AI layer is large and institutionally backed (Miami AI Hub, AI Tinkerers, AI Builders), the builder layer meets twice a week at hello_miami, the Spanish-language AI layer is real but smaller, and the crypto/Web3 layer is one active Monday networking room plus a monthly Bitcoin seminar and an invite-only rooftop meetup.**

## 7. Holiday interaction (from the registry, not invented)

Source: the plan-event holiday registry edition **school_holidays-6fa2f1a3** — the **US**, **US-FL** and **US-FL:mdcps** rows, read-only. 2027 has 52 Saturdays; the first is 2027-01-02 and the last is 2027-12-25.

US federal holidays in 2027 and their weekdays, as held in the registry:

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

Florida (US-FL) legal holidays are broader than the federal list. The dated 2027 rows are: 1 January (New Year's Day, Friday); 15 January (Martin Luther King's Birthday, Friday — the statute's date; state agencies observe 18 January, Monday); 19 January (Robert E. Lee's Birthday, Tuesday); 9 February (Shrove Tuesday, carnival counties only, Tuesday); 12 February (Lincoln's Birthday, Friday); 15 February (Susan B. Anthony's Birthday and Washington's Birthday, Monday); 25 March (Tuskegee Airmen Commemoration Day, Thursday); 26 March (Good Friday, Friday); 2 April (Pascua Florida Day, Friday); 26 April (Confederate Memorial Day, Monday); 31 May (Memorial Day, Monday); 3 June (Jefferson Davis's Birthday, Thursday); 14 June (Flag Day, Monday); 5 July (Independence Day observed, Monday); 6 September (Labor Day, Monday); 11 October (Columbus Day and Farmers' Day, Monday); 11 November (Veterans' Day, Thursday); 25 November (Thanksgiving, Thursday); 25 December (Christmas Day, Saturday). Three state-agency observance rows are separate: 18 January, 26 November and 24 December.

Miami-Dade County Public Schools (US-FL:mdcps) breaks touching 2027, from the 2026-2027 district calendar:

- 2026-12-21..2027-01-01 Winter Recess — Monday to Friday (touches 2027 on 1 January)
- 2027-03-22..2027-03-26 Spring Recess — Monday to Friday
- 2027-07-01..2028-01-07 — audited `unpublished` unknown; the 2027-28 Thanksgiving, winter and spring breaks are `pending`

What that means for candidate weekdays, stated without recommending any: most federal and Florida holidays fall on a Monday or Friday, so the weekdays most affected are ordinary working days (1 January, 15/18 January, 15 February, 31 May, 18 June, 5 July, 6 September, 11 November, 25-26 November, 24 December). The one dense school block inside the year is 22-26 March, which overlaps the Miami Open fortnight; the winter block runs to 1 January only. **No federal holiday falls on a Saturday in 2027** — all twelve federal rows are Monday-Friday. Florida's statutory Christmas Day does fall on Saturday 25 December 2027; state agencies observe it on Friday 24 December, and the registry holds both the statutory row and the observance row.

## 8. Every gap, stated

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **Fifteen of 24 rooms publish no price.** Their cost is unknown, not zero, and each carries a `cost_unknown` question.
3. **Only three rooms name a transit stop** — HistoryMiami's theater and North Lobby (Government Center Metrorail and Metromover) and mindwarehouse (Metrorail Government Center, Metromover First Street). The other 21 records carry an explicit per-record unknown (10 from the first pass, 11 added in review round 2); no stop is inferred from an address. The libraries, which sit beside Government Center, do not print the station and are therefore unknown.
4. **Coordinates are Census address-range interpolations, not doors.** All 24 are at `address_range_interpolation` tier; no building or door pin is claimed.
5. **The 09:00 start fails in most rooms.** The two library auditoriums open at 09:30 and are graded `cannot_to_5`; 18 records print no hire window at all (`opening_hours` null). Mindwarehouse and ICONIC Workspaces support 09:00-17:00 on their printed windows (ICONIC weekdays only; weekends by appointment), and only 1111 Lincoln Road supports 09:00-21:00.
6. **1111 Lincoln Road is three times the soft budget** at $15,000 peak season; the off-season 1-250 fee is $20,000. It is kept as a market reference and graded a lead.
7. **Alcohol is unanswered on 23 of 24 records.** Only mindwarehouse prints a serve-but-do-not-sell rule. The Florida DBPR/ABT pages were not captured, so no state licence fee or filing window is cited.
8. **Food delivery is answered on one record** (mindwarehouse). Catering is answered on 17 and unknown on 7.
9. **Screen is unknown on 22 records and Wi-Fi on 14.** Only ICONIC and Frost confirm a screen; ten records confirm Wi-Fi.
10. **Six blocked operators are missing from the scored set.** The Coral Gables Museum, Pérez Art Museum Miami, Miami Beach Convention Center, Books & Books, Olympia Theater and The Moore returned Cloudflare/bot challenges or dead hosts on both curl and headless-browser attempts. None is recorded from a snippet.
11. **Two closed locations are kept and separated** (de la Cruz Collection, O Cinema Wynwood). Neither enters the scored set.
12. **The registry's MDCPS lane is the 2026-2027 calendar**, not a 2027-28 calendar. The 2027-28 breaks are `pending` and 2027-07-01..2028-01-07 is an audited `unpublished` unknown.
13. **Florida's legal-holiday lane is broader than the state-agency paid-holiday list** and includes county-limited Shrove Tuesday; the three state-agency observance dates are separate rows.
14. **There is no City of Miami municipal holiday row**, so no city holiday is asserted.
15. **The calendar has eight `major_other` rows and no `related` row.** Miami AI Week 2027 (20-22 August) is an unverified lead because the site was Cloudflare-blocked; Art Basel Miami Beach 2027 and Miami Book Fair 2027 have not announced dates.
16. **Photo coverage is thin but real.** Five unique images across six rooms (3 exteriors, 3 interiors, one of them shared by Element's two Biscayne Bay rooms); 18 rooms have no image that identifies the room.
17. **No aggregator evidence is used as a record source.** Every record cites an operator page, a university rate sheet, a library fee schedule or an official Miami DDA venues guide saved in `captures/`.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- Miami-Dade Public Library System — https://mdpls.org/miami-dade-public-library-system/room-reservation, .../branch-main, .../branch-miami-beach-regional
- HistoryMiami Museum — https://temp.historymiami.org/corporate-non-profit/; capacity from the Miami DDA guide https://www.miamidda.com/files/assets/miamidda/v/1/business-development/documents/data-amp-research/research-amp-reports/downtown_venues_jan2025.pdf
- CoSuite — https://cosuite.com/event-space
- Element by Marriott Miami Brickell — https://www.marriott.com/en-us/hotels/miaek-element-miami-brickell/events/
- mindwarehouse — https://mindwarehouse.com/office-floor-hourly-use, .../space-details
- ICONIC Workspaces — https://connect.iconicworkspaces.com/meeting-rooms
- Frost Science — https://www.frostscience.org/meetings-and-event-rentals/, .../conference-suite/
- The LAB Miami — https://thelabmiami.com/host, https://www.thelabmiami.com/contact
- Rubell Museum — https://rubellmuseum.org/plan-your-private-event
- Superblue Miami — https://www.superblue.com/private-events
- New World Center — https://www.nws.edu/rent-nws/rent-overview/
- 1111 Lincoln Road — https://1111lincolnrd.com/event-space; rate card https://prod-partyslate.s3.amazonaws.com/prices-pdf/297/pdf-cb7a36c9-1214-40c1-8e98-96ce6dfde100.pdf
- Newman Alumni Center — https://www.alumni.miami.edu/_assets/pdf/new-capacity-and-rate-sheet-060125.pdf, https://www.newmanalumnicenter.com/catering-event-services
- Communities — https://miamiaihub.com/; https://miami.aitinkerers.org/; https://www.meetup.com/miamiai/; https://www.meetup.com/ai-builders-club/events; https://refreshmiami.com/; https://luma.com/hello-7dyn; https://luma.com/hello-39lf; https://purplehorizons.io/events; https://miamibitdevs.org/; https://www.meetup.com/cryptomondaysmiami/; https://luma.com/web3miami; https://www.startupgrind.com/miami/; https://www.meetup.com/miami-machine-learning-meetup/
- Calendar — https://emergeamericas.com/about/events/; https://consensus.coindesk.com/; https://ai.engineer/miami/2027; https://ultramusicfestival.com/festival-info; https://www.miamiopen.com/faq-items/when-is-the-2027-miami-open-presented-by-itau/; https://www.themiamimarathon.com/race/; https://www.israeltechweek.com/agenda; https://us.america-digital.com/
- Closed venues — https://www.delacruzcollection.org/; https://www.wlrn.org/arts-culture/2024-04-04/miamis-de-la-cruz-collection-closed-art-headed-to-30m-auction-after-founders-death; https://www.o-cinema.org/
- Coordinates — https://geocoding.geo.census.gov/geocoder/locations/onelineaddress (per-address queries in `captures/geo/`)
- Holidays — plan-event registry, edition school_holidays-6fa2f1a3 (read-only; US, US-FL and US-FL:mdcps rows only)
