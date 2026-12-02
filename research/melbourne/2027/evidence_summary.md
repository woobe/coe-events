# Evidence summary - Melbourne 2027, Run A

Access date for every source: **2026-12-02**. Work root `~/repo_dev/coe-events`, research only: no store, no page, no render, no publish, no git, no registry edit, no memory-bank edit. Currency AUD, with a dated ECB cross-rate to USD.

## 1. What was produced

- `venues.raw.json` - **26 live venue records across two operators and five cluster groups**: City of Melbourne (13 rooms over eight buildings) and Yarra City Council (13 rooms over 12 buildings). Schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **26 of 26 with a numeric coordinate** traceable to a saved OpenStreetMap Nominatim response under `captures/geo/` (22 building/amenity tier, 4 street tier).
- `venues.shortlist.json` - scorer output: **0 eligible / 22 shortlist_ready / 4 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` - **1 record**: York Butter Factory / YBF Ventures, liquidated in 2021. Not scored.
- `communities.raw.json` - **13 records**: 4 active, 6 intermittent, 3 dormant; **13 of 13 carry a public contact route**; one record has own-page co-host language.
- `calendar_conflicts.json` - **9 organiser-dated 2027 rows**: five `related` and four `major_other`.
- `photos.raw.json` - inventory for all 26 rooms: **12 verified operator images across 12 rooms** (all interiors); 14 rooms are in `rooms_without_image`: 13 City of Melbourne rooms whose image files return an HTTP 202 WAF challenge, plus Yarra's Connie Benn Centre Community Room, whose captured page prints no room image at all.
- `city_input.json`, `reviewed-inputs.json`, `fx_evidence_2026-12-02.md`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.
- `captures/` - every cited page plus 26 Nominatim JSON responses, the ECB XML and the closed-venue report, with `INDEX.md` mapping file to URL.

Cluster spread, with tier split:

- **CBD: 6 rooms** - 5 shortlist_ready, 1 lead (City Library Majorca Room; Multicultural Hub Orange, Red, Green and Purple rooms; narrm ngarrgu Multipurpose Room as a lead).
- **CBD fringe: 3 rooms** - 2 shortlist_ready, 1 lead (Kathleen Syme Multipurpose Room 1; East Melbourne Library Large Meeting Room; Kathleen Syme Multipurpose Room 2 as a lead).
- **Southbank/Docklands: 4 rooms** - 4 shortlist_ready (Boyd Assembly Hall; Library at The Dock Activity Room and Performance Space; Community Hub at The Dock Multipurpose Room).
- **Fitzroy/Collingwood: 7 rooms** - 5 shortlist_ready, 2 leads (Collingwood Library Meeting Room; Fitzroy Town Hall; The Reading Room; Djerring Centre; Collingwood Town Hall; Connie Benn Community Room and Fitzroy Library Meeting Room 1 as leads).
- **Cremorne/Richmond: 6 rooms** - 6 shortlist_ready (Richmond Library Meeting Room; Richmond Senior Citizens Centre; Richmond Town Hall; Jack Dyer Community Room; Loughnan Hall; Richmond Theatrette).
- **Closed: 1** - York Butter Factory, kept in `venues.closed.json`.

## 2. Real yield, and why it looks like this

Melbourne is a **council-rate market with a strong community-hall layer and a thin printed-price commercial layer**. Both councils publish real rate cards: Yarra prints a rate per room class effective to 30 June 2027 and repeats the relevant fee table on every venue page; the City of Melbourne prints a commercial hourly cost and a community hourly cost for every bookable library and hub room. The commercial conference market (Cliftons, Christie Spaces) quotes per person or by enquiry, so it contributed no record.

- **Price is mostly printed.** 25 of 26 rooms carry a price or a printed rate: 24 are eight-hour estimates from a printed hourly rate and one (Richmond Theatrette) is a printed day rate. The priced set runs from **AUD 329.60** (narrm ngarrgu Multipurpose Room, eight hours) to **AUD 2,640** (Fitzroy, Collingwood and Richmond town halls, eight hours), i.e. **USD 219.16 to USD 1,755.44**. Connie Benn Centre prints no figure. **Nothing in the set exceeds the USD 5,000 soft budget.**
- **Capacity clusters around and above the brief.** 21 rooms print 50 or more; one (Library at The Dock Activity Room) prints 40; four print under 40 and are leads. The largest are the three town halls at 200-500, flagged `oversized_capacity`.
- **The printed hire window is the real constraint, not the budget.** Twelve rooms print both a start at or before 09:00 and a close at or after 21:00: four Multicultural Hub rooms (9am-9pm), five City of Melbourne rooms (7am-10pm: Boyd Assembly Hall, Library at The Dock Performance Space, Community Hub at The Dock Multipurpose Room, Kathleen Syme Multipurpose Room 1 and 2) and three Yarra libraries (8am-11pm: Collingwood, Fitzroy Meeting Room 1, Richmond). The other fourteen do not prove that window: five print a close time but no start (Fitzroy Town Hall, The Reading Room, Collingwood Town Hall, Richmond Town Hall, Loughnan Hall), four print no usable interval (Library at The Dock Activity Room, Richmond Senior Citizens Centre, Jack Dyer Community Room, Richmond Theatrette), two close at 18:30 (City Library Majorca Room's Monday-Wednesday 9.30am-6.30pm window; narrm ngarrgu 10am-6.30pm), and three cannot host a 09:00-17:00 day at all (East Melbourne Library: weekday hirer access only after 6pm; Djerring Centre: outside business hours only; Connie Benn Centre: closes at 5pm).
- **Alcohol is a licensing question and the Yarra pages know it.** Nine records print `not a licensed venue` with the temporary limited licence route and a Partysafe form for free or BYO alcohol. Three Yarra library rooms print `Alcohol is not permitted in this meeting room`. Fourteen records print nothing. No operator page in the set states that a hired room carries its own on-premises licence.
- **Food delivery is a blind spot.** All 26 records are `unknown`: no captured page prints a delivery rule. Catering is answered on eight Yarra halls (`outside_allowed`).
- **Technical readiness is thin and uneven.** Screen is confirmed on 14 rooms (the two councils' data projectors and screens) and unknown on 12. Wifi is confirmed on six, explicitly absent on four and unknown on 16. Recording is confirmed nowhere; it is judged `likely_good` on Library at The Dock Performance Space and Richmond Theatrette from their printed control rooms.
- **Transit is named on 15 records.** The City of Melbourne pages name a station or tram route; Yarra names Collingwood station for two Collingwood rooms and prints nothing for the Richmond and Fitzroy venues. The other 11 carry an explicit unknown and no stop is inferred.
- **The city's own site is WAF-protected.** City of Melbourne pages render only through a browser, and image files are blocked outright, which is why half the photo inventory is withheld.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 22
lead: 4
top selectable: Yarra City Council - Loughnan Hall (score 0.7832, tier shortlist_ready)
```

Top ten by score (from `venues.shortlist.json`):

```
0.7832  Yarra City Council - Loughnan Hall                     screen_unknown,wifi_unknown,final_quote_required
0.7813  Yarra City Council - Jack Dyer Community Room          wifi_unavailable,final_quote_required,duration_unconfirmed
0.7582  Yarra City Council - Richmond Senior Citizens Centre   screen_unknown,wifi_unknown,final_quote_required,duration_unconfirmed
0.7313  Yarra City Council - Djerring Centre                   screen_unknown,wifi_unknown,final_quote_required,duration_window_not_supported
0.7298  Yarra City Council - The Reading Room, Fitzroy Town Hall screen_unknown,wifi_unknown,final_quote_required
0.7238  Library at The Dock - Performance Space                wifi_unknown,availability_unconfirmed,final_quote_required
0.6832  Yarra City Council - Richmond Theatrette               screen_unknown,wifi_unknown,final_quote_required,duration_unconfirmed
0.6656  Yarra Libraries - Collingwood Library Meeting Room     wifi_unknown,availability_unconfirmed,final_quote_required
0.6656  Yarra Libraries - Richmond Library Meeting Room        wifi_unknown,availability_unconfirmed,final_quote_required
0.6644  Multicultural Hub - Green Room                          screen_unknown,availability_unconfirmed,final_quote_required
```

The four leads are capacity records, not price records: **narrm ngarrgu Multipurpose Room** (printed 10), **Connie Benn Community Room** (20), **Kathleen Syme Multipurpose Room 2** (30 seated, 50 standing) and **Fitzroy Library Meeting Room 1** (30). Each stays visible with `score: null` and is never selectable.

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 26
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 26/26 (22 building/amenity, 4 street, OpenStreetMap Nominatim)
geo responses saved: 26 used by this bundle (six addresses retried with a broader query)
records with a printed price or rate: 25   unpriced: 1
records naming a transit stop on their own page: 15   explicit unknown: 11
event-window status sourced: 22 (19 allows_to_6, 3 cannot_to_5)   unknown: 4
screen confirmed: 14   Wi-Fi confirmed: 6   explicitly absent: 4   recording confirmed_good: 0   likely_good: 2
alcohol route_only: 9   alcohol no: 3   alcohol unknown: 14
food-delivery delivery_allowed: 0/26   delivery unknown: 26/26
catering: outside_allowed 8 / unknown 18
decision_checks present (catering, food_delivery, alcohol): 26/26
over soft budget: 0
capacity basis: venue_claim 18 / seated 7 / standing 1
communities: 13 (4 active, 6 intermittent, 3 dormant) with 13 stored contact routes
calendar rows: 9 (5 related, 4 major_other)
closed venues: 1
```

Photos (`photos.raw.json`):

```
rooms inventoried: 26
unique operator images kept: 12 (12 rooms)
rooms with >=1 verified image: 12
rooms with 0: 14
view_kind: 12 interior
```

`view_kind` is asserted only where the operator's own filename names the room and the page context is the room itself; nothing is labelled from a visual inspection. Thirteen City of Melbourne rooms are withheld because their image URLs return HTTP 202 text/html, not an image; the fourteenth room with no image is Yarra's Connie Benn Centre Community Room, whose captured page prints no room image at all.

## 5. Calendar yield

Nine organiser-dated 2027 rows, each read from the organiser's own page:

- **The AI Summit Australia 2027** - 2027-08-23..25, Melbourne Convention and Exhibition Centre. The organiser prints `23-25 August 2027` and the venue.
- **Enterprise AI Global Melbourne 2027** - 2027-03-18, Melbourne Convention and Exhibition Centre. The organiser prints `March 18, 2027`.
- **DataEngBytes 2027 - Melbourne** - 2027-10-12, venue TBA. The organiser prints `Tuesday, 12 October 2027` and `Venue TBA`.
- **Open Summit AI Melbourne 2027** - 2027-05-13, Melbourne Town Hall. The organiser prints `Melbourne Town Hall Thursday 13 May 2027`.
- **2027 AI Leadership Conference (Melbourne Business School)** - 2027-02-16, Victory Room, Marvel Stadium. The organiser prints `Tuesday, 16 February 2027`.
- **Australian Open 2027** - 2027-01-10..31, Melbourne Park (logistics).
- **Formula 1 Australian Grand Prix 2027** - 2027-04-01..04, Albert Park (logistics).
- **Melbourne International Comedy Festival 2027** - 2027-03-24..04-18, citywide (logistics).
- **AFL Grand Final 2027** - 2027-10-02, MCG. The AFL fixture statement prints `The 2027 Toyota AFL Grand Final will be held on Saturday 2 October.`

The shape, recorded without ranking any week: **late March to mid-April is the densest block** - the Grand Prix, the Comedy Festival and school holidays overlap - and **August to October carries three AI/data events plus the AFL Grand Final**. **No date is recommended here.**

Not recorded, and why:

- **Melbourne Cup Carnival 2027** - the VRC page captured on the access date does not print the 2027 carnival dates, so no event row is asserted. Melbourne Cup Day is recorded in the holiday section from the registry and Business Victoria.
- **ICAIDSET 2027** (6-7 June, IASTEM) was found but not recorded: it is a paper-submission conference with no venue printed, and it does not meet the audience-overlap test for a related row.
- **AWS Summit Melbourne, AI Engineer Melbourne and Melbourne Tech Expo 2027** - no 2027 date on an organiser page was reached.

## 6. Community yield

Four active groups. **Machine Learning & AI Meetup (MLAI)** is the largest by printed membership (13,736) and already lists January, February and March 2027 talks at 912 Collins Street, Docklands. **Melbourne AI Developers Group** (5,069 members, AICamp) has an 8 December 2026 Docklands event and the only explicit co-host and venue-sponsor language in the set. **genAI for Developers** (1,713 members) meets every six weeks and held its October and November 2026 events at the Community Hub at The Dock, a scored venue in this bundle. **GDG Melbourne** (1,112 members) meets monthly with catering provided and has November-December 2026 activity.

Six intermittent. **Melbourne AI Enthusiasts** (1,847) last met in June 2026. **AI Tinkerers Melbourne** last met on 10 December 2025 and has nothing scheduled. **Aus Blockchain & AI Network** held its first Melbourne event on 9 June 2026 at 452 Flinders Street. **Ethereum Melbourne** (358 members, private) prints a monthly Wednesday cadence but hides its events. **Melbourne MLOps Community** (2,182) exposes no public event list. **PyData Melbourne** (204) describes itself as ramping up.

Three dormant, kept so their names are not mistaken for live chapters: **Blockchain Melbourne** (3,328 members, last event 6 March 2024), **Startup Grind Melbourne** (3,577, last 12 December 2023) and **Startup Melbourne** (2,046, last 12 December 2023).

The honest shape: **the AI layer is active and developer-led, the data layer is large but unevenly documented, and the Web3 layer is one small active newcomer plus two dormant names.** No co-host badge is claimed as a commitment; one group carries `cohost_open: true` on its own printed invitation.

## 7. Holiday interaction

The installed plan-event registry now carries **AU, AU-VIC and AU-VIC:dte**, so the Victorian dates below are registry rows (the bundle also captured Business Victoria, the Victorian Government school-term page and the AFL fixture statement as independent reads).

Victorian public holidays in 2027:

```
2027-01-01  New Year's Day                                   Friday
2027-01-26  Australia Day                                    Tuesday
2027-03-08  Labour Day                                       Monday
2027-03-26  Good Friday                                      Friday
2027-03-27  Saturday before Easter Sunday                    Saturday
2027-03-28  Easter Sunday                                    Sunday
2027-03-29  Easter Monday                                    Monday
2027-04-25  Anzac Day                                        Sunday (no replacement holiday)
2027-06-14  King's Birthday                                  Monday
2027-10-01  Friday before the AFL Grand Final                Friday
2027-11-02  Melbourne Cup                                    Tuesday
2027-12-25  Christmas Day                                    Saturday
2027-12-26  Boxing Day                                       Sunday
2027-12-27  Additional public holiday for Christmas Day      Monday
2027-12-28  Additional public holiday for Boxing Day         Tuesday
```

Victorian school breaks from `AU-VIC:dte`:

```
2026-12-21 .. 2027-01-27  Summer holidays 2026-27
2027-03-26 .. 2027-04-11  Autumn holidays 2027
2027-06-26 .. 2027-07-11  Winter holidays 2027
2027-09-18 .. 2027-10-03  Spring holidays 2027
2027-12-18 .. 2028-01-27  Summer holidays 2027-28
```

The Victorian Government's term page agrees: Term 1 starts Wednesday 27 January (students Thursday 28 January) and ends Thursday 25 March; Term 2 runs 12 April to 25 June; Term 3 12 July to 17 September; Term 4 4 October to 17 December.

What that means for candidate weekdays, stated without recommending any:

- **The autumn block is the tightest.** The Grand Prix (1-4 April), the Comedy Festival (24 March-18 April), Easter (26-29 March) and the autumn school holidays (26 March-11 April) all overlap, so CBD hotel and venue demand is at its annual peak in that window.
- **Melbourne Cup Day is a Tuesday (2 November)**, and it is a public holiday across Victoria unless a non-metro council has arranged an alternate local holiday. Council venues in the set print that they are not available on public holidays, so a Cup Day weekday is not a hire day.
- **The AFL Grand Final Friday is dated 1 October 2027**: the AFL fixture statement dates the Grand Final to Saturday 2 October 2027, and the City of Melbourne and the registry date the public holiday to Friday 1 October. That Friday sits inside the spring school break (18 September-3 October).
- **Anzac Day falls on a Sunday** and Victoria gives no replacement holiday, so Monday 26 April is a normal working day in Victoria (unlike NSW).
- **The Christmas/New Year shutdown is sharp**: Christmas Day is a Saturday and Boxing Day a Sunday, with additional holidays on Monday 27 and Tuesday 28 December. The summer break runs to 27 January 2028, so the first working weeks of 2028 follow a five-week school closure.
- **Australia Day is a Tuesday**, making the 23-26 January long weekend a weekday-adjacent block immediately after the summer school break ends on 27 January.

## 8. Declared gaps for a reader

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **The printed prices are rates, not quotes.** 24 of the 25 priced rooms are eight-hour estimates from a printed hourly rate; Richmond Theatrette is a printed day rate. No figure is GST-adjusted and bonds, cleaning, security and public liability are outside the room price.
3. **Food delivery is unanswered on all 26 records.**
4. **Catering is answered on eight records only** (eight Yarra halls, `outside_allowed`); the other 18 print no rule.
5. **Alcohol is unanswered on 14 records, banned on three and route-only on nine.** No page states that a hired room holds its own on-premises licence.
6. **Screen is unknown on 12 and wifi on 20** (16 unknown plus four explicit `no`). Recording is confirmed nowhere and likely_good on two.
7. **Eleven records have an explicit transit unknown**, including every Fitzroy and Richmond venue except Collingwood Town Hall; no stop is inferred from an address.
8. **Four coordinates are street-level**, not building pins (East Melbourne Library, Collingwood Town Hall, Jack Dyer Community Room, Loughnan Hall).
9. **The 09:00-21:00 window is proven on only 12 of 26 rooms** (4 Multicultural Hub 9am-9pm, 5 City of Melbourne 7am-10pm, 3 Yarra libraries 8am-11pm). On the other 14 it is unproven or unavailable: five print a close time but no start (Fitzroy Town Hall, The Reading Room, Collingwood Town Hall, Richmond Town Hall, Loughnan Hall), four print no usable interval (Library at The Dock Activity Room, Richmond Senior Citizens Centre, Jack Dyer Community Room, Richmond Theatrette), two close at 18:30 (City Library Majorca Room, narrm ngarrgu Multipurpose Room), and three cannot host the eight-hour 09:00-17:00 day at all (East Melbourne Library, Djerring Centre, Connie Benn Centre).
10. **Photos are half-withheld**: 12 Yarra rooms have a verified operator image; 13 City of Melbourne rooms have none because every image URL returned a WAF challenge, and the fourteenth no-image room (Yarra's Connie Benn Centre Community Room) prints no room image at all. Nothing was substituted.
11. **Two operator pages contradict themselves**: the Multicultural Hub Orange Room capacity (50 in the heading, 70 in the field) and Loughnan Hall's Friday-Saturday finish time (11pm vs 1am).
12. **Yarra's rate card is effective only to 30 June 2027**, so a booking after that date may reprice.
13. **Only one closed venue is recorded** (York Butter Factory / YBF Ventures); a second closed Melbourne venue was not researched to the same standard.
14. **No Melbourne Cup Carnival event row is asserted** because the VRC page did not print the 2027 dates, even though the Cup Day public holiday is dated.
15. **The commercial conference lane contributed no record**: Cliftons prices per person and Christie Spaces prints no event-room price.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- City of Melbourne - https://www.melbourne.vic.gov.au/libraries-hubs-bookable-spaces-summary and the facility pages under it: `city-library-majorca-room`, `multicultural-hub-orange-room`, `multicultural-hub-red-room`, `multicultural-hub-green-room`, `multicultural-hub-purple-room`, `narrm-ngarrgu-multipurpose-room`, `boyd-assembly-hall`, `library-at-the-dock-activity-room`, `library-at-the-dock-performance-space`, `community-hub-at-the-dock-multipurpose-room`, `kathleen-syme-multipurpose-room-1`, `kathleen-syme-multipurpose-room-2`, `east-melbourne-library-large-meeting-room`; plus https://www.melbourne.vic.gov.au/community-hubs-spaces-for-hire and https://www.melbourne.vic.gov.au/multicultural-hub
- Yarra City Council - https://www.yarracity.vic.gov.au/things-to-do/community-centres-and-venues/venues-and-events-fees-and-charges and the 13 venue pages under https://www.yarracity.vic.gov.au/things-to-do/find-a-venue: `collingwood-library-meeting-room`, `fitzroy-town-hall`, `reading-room`, `djerring-centre`, `collingwood-town-hall`, `connie-benn-centre-community-room`, `fitzroy-library-meeting-room-1`, `richmond-library-meeting-room`, `richmond-senior-citizens-centre`, `richmond-town-hall`, `jack-dyer-community-room`, `loughnan-hall`, `richmond-theatrette`
- Communities - https://www.meetup.com/melbourne-ai-developers-group/; https://www.meetup.com/machine-learning-ai-meetup/; https://www.meetup.com/genai-for-developers/; https://gdg.community.dev/gdg-melbourne/; https://www.meetup.com/melbourne-ai-enthusiasts/; https://melbourne.aitinkerers.org/; https://luma.com/2ie8qq06; https://www.meetup.com/ethereum-melbourne/; https://www.meetup.com/melbourne-mlops-community1/; https://www.meetup.com/pydata-melbourne/; https://www.meetup.com/blockchainmelbourne/; https://www.meetup.com/startup-grind-melbourne/; https://www.meetup.com/melbourne-startups/
- Calendar - https://australia.theaisummit.com/attendees; https://www.enterpriseaiglobal.com/melbourne/overview; https://dataengbytes.com/2027/melbourne/; https://opensummit.ai/melbourne; https://mbs.edu/events/2027-02-16-ai-leadership-conference; https://ausopen.com/articles/news/australian-open-2027-dates-announced; https://www.grandprix.com.au/en/news/4577322/formula-1-australian-grand-prix-2027-dates-confirmed-with-debut-of-sprint-race; https://www.comedyfestival.com.au/news/first-highlights-announced-for-the-2027-melbourne-international-comedy-festival/; https://www.afl.com.au/news/1636515/afl-2027-fixture-statement
- Holidays and schools - https://business.vic.gov.au/business-information/public-holidays/victorian-public-holidays-2027; https://www.vic.gov.au/school-term-dates-and-holidays-victoria; registry rows at `~/.hermes/skills/plan-event/references/school_holidays.json` (AU, AU-VIC, AU-VIC:dte)
- Liquor route - https://www.vic.gov.au/apply-temporary-limited-liquor-licence
- Closed venue - https://www.smartcompany.com.au/startupsmart/ybf-tech-hub-administration/
- FX - https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml (reference date 2026-12-01)
- Coordinates - https://nominatim.openstreetmap.org/search (per-address queries in `captures/geo/`)
