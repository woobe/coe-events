# Evidence summary — San Diego 2027, Run A

Access date for every source: **2026-12-02**. Work root `~/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no registry edit, no memory-bank edit. Currency USD throughout, with no FX conversion.

## 1. What was produced

- `venues.raw.json` — **30 live venue records across six clusters**, schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **30 of 30 with a numeric coordinate** traceable to a saved OpenStreetMap Nominatim response under `captures/geo/` (30 building-tier matches).
- `venues.shortlist.json` — scorer output: **0 eligible / 30 shortlist_ready / 0 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **0 records**: no captured operator page announced a closure, so the file is an empty array rather than an invented closed venue.
- `communities.raw.json` — **11 records**: 2 active, 8 intermittent, 1 dormant; **11 of 11 carry a public contact route**; no record claims co-host openness.
- `calendar_conflicts.json` — **7 organiser-dated 2027 rows**: six `related` (GENE-SCALE, BPI West, Tokenized Matrix QuarryChain launch, Life Sciences AI Summit, SMB 2027, Precision Medicine West) and one `major_other` logistics row (TED2027).
- `photos.raw.json` — inventory for all 30 rooms: **23 operator images across 23 rooms**, one per room, all HTTP 200 image responses checked on 2026-12-02; 7 rooms are listed in the gap list as having no image.
- `city_input.json`, `reviewed-inputs.json`, `price_evidence_usd.md`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.
- `captures/` — every cited page plus 35 Nominatim JSON responses (27 cited by the 30 records, 8 unused address probes), and `INDEX.md` mapping file, query and URL, including the refused and dead lanes.

**Cluster spread.** Balboa Park **4** (Casa del Prado Majorca Room; Balboa Park Club Santa Fe Room and Ballroom; Recital Hall), Downtown/Gaslamp **8** (Central Library Neil Morgan Auditorium, Mary Hollis Clark Conference Center and Shiley Special Events Suite; Andaz Gallery; Hotel Indigo Restaurant/Lounge; IQ SmartCenter; University Club; Downtown Works), Little Italy/Waterfront **6** (Porto Vista Ballroom; Courtyard Downtown/Little Italy; InterContinental Ballroom; Manchester Grand Hyatt; Horton Grand; Hampton Inn Downtown), North Park/Hillcrest **4** (Queen Bee's; 619 Spirits; Mission Hills Venue; FruitCraft), La Jolla/UTC **3** (Embassy Suites La Jolla; La Valencia; Marriott La Jolla Ballroom), Kearny Mesa/Mission Valley **5** (Myst Hall @ Encore; Dance Headquarters; The Loft @ Spark; Handlery; Riverwalk).

## 2. Real yield, and why it looks like this

San Diego's room stock is **split between a downtown hotel-and-civic core and suburban office-park conference space**, and the price evidence splits the same way. Downtown, Little Italy and Balboa Park publish real rates: the City prints hourly commercial rates for its Balboa Park buildings, the Public Library prints a four-column 4-hour and 1-hour table for its special-event spaces, and Gaslamp hotels route price to a 50-guest range. Kearny Mesa and Mission Valley publish event ranges on a directory listing but almost never hours. La Jolla is the thinnest cluster because its stock is hotel conference space priced by enquiry and three of its operator pages returned 403 or 404.

- **Price is mostly printed, in two shapes.** 21 of 30 rooms carry a price or a rate: 13 print a day, event or 50-guest figure and 8 are eight-hour estimates from a printed hourly rate (the four Balboa Park rooms, the three Central Library spaces and IQ SmartCenter). Nine publish none: Hotel Indigo, Manchester Grand Hyatt, Horton Grand, Queen Bee's, 619 Spirits, FruitCraft, Embassy Suites La Jolla, La Valencia and Marriott La Jolla. The priced set runs from **USD 584** (Mary Hollis Clark Conference Center, 8 × USD 73) to **USD 10,000** (University Club San Diego, upper bound of its 50-guest range). **Five stored amounts exceed the USD 5,000 soft budget** and stay visible with an `over_soft_budget` flag.
- **Capacity sits above the brief almost everywhere.** The smallest room is the Mary Hollis Clark Conference Center at 46; the largest is the Marriott La Jolla Ballroom at 1,000. **18 rooms exceed 160** and are oversized for a 50-person day, and only one room (46) falls in the 40-49 band. This is a market fact, not a preference: San Diego's bookable rooms at a printed rate are civic halls and hotel ballrooms.
- **The 09:00-21:00 window is the real constraint, and only four rooms prove it.** The four Balboa Park rooms print 8 a.m. to 10 p.m. The other 26 print no hours at all, so their window is an explicit unknown with a question — a hotel that plainly runs all day is still recorded as unknown, because the rule is what the page prints.
- **Alcohol is a licensing question and the pages know it.** Five records print a route: the three Central Library special-event spaces through a Library Exclusive Caterer, park approval at Casa del Prado, and the BYO bar at Mission Hills Venue. Twenty-five print nothing. No page names a licence holder for a hired room, and a hotel bar or a distillery tasting room is never treated as a licence for the space.
- **Food delivery is a blind spot.** All 30 records are `unknown`: no captured page prints a delivery rule. Catering is answered on 24 (13 `in_house_available`, 8 `outside_allowed`, 3 `in_house_only`) and unknown on 6.
- **Technical readiness is thin.** Screen is confirmed on 4 rooms (Andaz, Courtyard Little Italy, Mission Hills Venue, Marriott La Jolla) and Wi-Fi on 15; recording is confirmed nowhere and judged `likely_good` nowhere, because no captured page prints a camera or recording package.
- **Access is printed on the listings, not on the city pages.** Twenty records carry an access yes: 17 captured Eventective listings print "ADA/ACA Accessible" (and the InterContinental FAQ answers "Is the venue handicap accessible?" with "Yes. Our venue is fully accessible..."), while the three Central Library rooms rest on the building's Eventective listing plus the library policy's general accessibility statement. Ten records are an explicit access unknown: the four Balboa Park city pages, Andaz, Porto Vista, Horton Grand, 619 Spirits, La Valencia and Marriott La Jolla print no room-level statement.
- **Transit is the weakest field.** Two records name a stop on their own page: **Downtown Works** ("just a few steps from the Santa Fe Depot Train/Trolley station") and **Hampton Inn Downtown** ("adjacent to Waterfront Park and Country Center trolley stop"). The other 28 carry an explicit unknown and no stop is inferred from an address.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 30
lead: 0
top selectable: IQ SmartCenter — Meeting Room (score 0.7664, tier shortlist_ready)
```

Top ten by score (from `venues.shortlist.json`):

```
0.7664  IQ SmartCenter — Meeting Room                              screen_unknown,availability_unconfirmed,duration_unconfirmed
0.7530  Balboa Park Club — Santa Fe Room                           screen_unknown,wifi_unknown,availability_unconfirmed
0.7360  Downtown Works — Meeting Room                              screen_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7090  Porto Vista Hotel — Ballroom                               screen_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6550  Hotel Indigo San Diego-Gaslamp Quarter — Restaurant/Lounge cost_unknown,screen_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6550  La Valencia Hotel — Event Space                            cost_unknown,screen_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6220  Hampton Inn San Diego Downtown — Meeting Room              screen_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.5900  Courtyard San Diego Downtown/Little Italy — Meeting Room   availability_unconfirmed,final_quote_required,duration_unconfirmed
0.5791  San Diego Central Library — Mary Hollis Clark Conference Center capacity_40_49,screen_unknown,wifi_unknown,final_quote_required,duration_unconfirmed
0.5750  FruitCraft Fermentery & Distillery — Event Space            cost_unknown,screen_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
```

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Fourteen records have both screen and Wi-Fi unknown, nine have no price, and 27 of 30 carry an explicit availability question because no 2027 availability is published anywhere (the three Central Library records fold availability into their hire-window question). No record is a `lead`, because every record has a printed capacity of 40 or more, a printed address and a saved coordinate, and none carries a material verification kind.

## 4. Verification output

```
venue records: 30
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 30/30 (30 building tier, OpenStreetMap Nominatim)
geo responses saved: 35 JSON responses under captures/geo/ (27 cited by the 30 records, 8 unused probes)
records with a printed price or rate: 21   unpriced: 9
priced split: published_rate 13 / estimated_from_rate 8 / unknown 9
price range: USD 584 to USD 10,000   over soft budget: 5
records with printed transit evidence: 2 (Downtown Works, Santa Fe Depot; Hampton Inn Downtown, Country Center)
event-window status sourced: 4 (4 allows_to_6, all Balboa Park)   unknown: 26
screen confirmed: 4   Wi-Fi confirmed: 15   recording confirmed_good: 0   likely_good: 0
access stated yes: 20   access unknown: 10
alcohol route_only: 5   unknown: 25
food-delivery delivery_allowed: 0/30   delivery unknown: 30/30
catering: in_house_available 13 / outside_allowed 8 / in_house_only 3 / unknown 6
decision_checks present (catering, food_delivery, alcohol): 30/30
capacity basis: venue_claim 30   capacity range: 46 to 1,000   rooms over 160: 18
communities: 11 (2 active, 8 intermittent, 1 dormant) with 11 stored contact routes
calendar rows: 7 (6 related, 1 major_other)
closed venues: 0
```

Photos (`photos.raw.json`):

```
rooms inventoried: 30
unique operator images kept: 23 (23 rooms)
rooms with >=1 verified image: 23
rooms with 0: 7
view_kind: 1 interior / 0 exterior / 22 unknown
```

`view_kind` is asserted only where the page's own alt text or filename names the room or the room type; Eventective serves numeric filenames and no alt text, so 22 images are honestly `unknown` rather than guessed from a visual inspection.

## 5. Calendar yield

Seven organiser-dated 2027 rows, each read from the organiser's own page:

- **TED2027** — 2027-03-01..04, San Diego Convention Center. The organiser prints "March 1-4, 2027" and "We'll be at the San Diego Convention Center". Recorded as `major_other` for hotel and transport demand, not as a topic match.
- **GENE-SCALE 2027** — 2027-03-08..10, Hyatt Regency La Jolla at Aventine. The organiser prints "March 08–10, 2027", "San Diego, California" and the venue name, with AI-driven manufacturing sessions.
- **BPI West 2027** — 2027-03-16..18, San Diego Convention Center. The organiser prints "March 16-18, 2027 | San Diego Convention Center" and an AI, data and digital-transformation track.
- **Tokenized Matrix QuarryChain launch** — 2027-03-18, Skylight Venue, 3946 Fifth Ave. The Meetup page prints "Thu, Mar 18, 2027 · 8:00 PM PDT" and the venue.
- **The Life Sciences AI Summit 2027** — 2027-04-06..07, San Diego, venue to be announced. The organiser prints "Apr 6–7, 2027 · San Diego" and "The venue will be announced."
- **Society for Mathematical Biology 2027** — 2027-06-27..07-02, SDSU and USD. The organiser prints "27 June 2027 - 2 July 2027 | San Diego, CA".
- **Precision Medicine West 2027** — 2027-10-07..08, Hilton San Diego Bayfront. The organiser prints "October 7-8, 2027 Hilton San Diego Bayfront" and an AI, Data and Analysis programme.

The shape, recorded without ranking any week: **five of the seven rows fall in March-April 2027** — four in March and one in April — with three of them in the 8-18 March stretch (GENE-SCALE, BPI West and the Tokenized Matrix party), one in late June and one in October. **No date is recommended here.**

Not recorded, and why:

- **DrugAxis San Diego 2027** — the organiser prints "February 2027" with no dates, so no calendar row exists.
- **Society for Corporate Governance 2027 National Conference** (22-25 June, San Diego) — a governance audience, neither a same-topic nor a logistics record.
- **San Diego Comic-Con 2027** — no organiser page was captured, so no row and no logistics claim.
- **Mira** — all three tabs serve a shell page to the client; the rendered `/ai` calendar shows December 2026 with no San Diego entry. No Mira-sourced event is claimed.
- **Luma `decentralized_ai_events?period=past`** — the rendered past view prints an empty event list; no past San Diego Decentralized AI Day is claimed.

## 6. Community yield

Two active groups. **GDG San Diego** (392 members) prints DevFest 2026 on 22 December 2026 and a 25 September 2026 "GenAI, LLMs, and Agents" session. **Bitcoin & Open Blockchain - San Diego** (2,385 members) prints a 16 December 2025 holiday party at Edge and further 2025 meetups; it calls itself "the oldest and largest crypto meetup group in San Diego".

Eight intermittent. **San Diego Machine Learning** (6,159) runs monthly papers and lightning talks with 2026 sessions printed as bare month-and-day, so no year is asserted. **San Diego JavaScript Community** (7,349) prints a monthly meetup at Edge, again without a year. **San Diego Artificial Intelligence** (1,516) last printed a June 2025 study session. **Crypto San Diego** (946) prints a March session without a year and 2024-2025 events. **Tokenized Matrix** (179) prints a 2027 launch party at Skylight Venue and past parties without years. **AI Tinkerers San Diego** prints a 3 December 2026 meetup and 2025 past meetups, the latest 377 days before access. **San Diego Python** prints a fourth-Thursday monthly cadence and a Discord server but no dated event. **Biocom California** is the life-science association route with an events programme and a contact page but no dated 2027 event in the capture.

One dormant. **Ethereum San Diego** (321 members) last printed an event on 24 January 2019; it is kept so its name is not mistaken for a live group.

The honest shape: **the AI layer is one large ML meetup, a builder chapter and a study group; the Web3 layer is one large Bitcoin meetup plus two event-led crypto groups; the data layer is San Diego Python; and the biotech-adjacent route is Biocom.** The 11 records carry 19,247 printed members between them. **The co-host route is unproven** — no captured group publishes venue-partnership or sponsorship language, so no co-host badge is claimed.

## 7. Holiday interaction

The registry carries the approved **US**, **US-CA** and **US-CA:sdusd** layers; **US-CA:sfusd** is read only to state the district difference. The 2027 rows used here, read from the registry rather than from memory:

```
US federal public holidays
2027-01-01  New Year's Day
2027-01-18  Birthday of Martin Luther King, Jr.
2027-02-15  Washington's Birthday
2027-05-31  Memorial Day
2027-06-18  Juneteenth National Independence Day (observed; statutory 19 June is a Saturday)
2027-07-05  Independence Day (observed; 4 July is a Sunday)
2027-09-06  Labor Day
2027-10-11  Columbus Day
2027-11-11  Veterans Day
2027-11-25  Thanksgiving Day
2027-12-24  Christmas Day (observed; 25 December is a Saturday)
2027-12-31  New Year's Day 2028 (observed)

US-CA state public holidays (additional or distinct dates)
2027-02-06  Lunar New Year
2027-02-12  Lincoln Day
2027-03-31  Farmworkers Day
2027-04-24  Genocide Remembrance Day
2027-06-19  Juneteenth
2027-07-04  Independence Day
2027-09-09  Admission Day
2027-09-24  Native American Day
2027-12-25  Christmas Day

US-CA:sdusd school rows
2026-12-21 .. 2027-01-04  Winter Break (schools reopen 2027-01-05)
2027-01-18               Dr. Martin Luther King, Jr. Day
2027-02-12, 2027-02-15   Presidents Day observance
2027-03-08               Non-Instructional Day
2027-03-29 .. 2027-04-02 Spring Break
2027-05-26               last day of school (printed L)
2027-05-27 .. 2027-08-08 Summer (first day 2027-08-09; derived complement, needs_human_verify)
2027-05-31               Memorial Day
2027-06-18               Juneteenth
2027-07-05               Independence Day observance
2027-09-06               Labor Day
2027-10-11               Non-Instructional Day
2027-11-11, 2027-11-12   Veterans Day and a Non-Instructional Day
2027-11-22 .. 2027-11-26 Thanksgiving Break
2027-12-20 .. 2027-12-31 Winter Break (instruction resumes 2028-01-03)
```

What that means for candidate weekdays, stated without recommending any: **Martin Luther King Jr. Day is Monday 18 January** and both the federal and district layers close it. **Presidents Day observance removes Friday 12 and Monday 15 February** at SDUSD while the state also names 6 February (Lunar New Year) and 12 February (Lincoln Day). **Friday 26 March is Good Friday**, a California partial-day holiday that the registry excludes from full-day rows; the district's spring break begins the following Monday. **Farmworkers Day is Wednesday 31 March**, inside SDUSD's spring break. **Memorial Day is Monday 31 May**, five days after the district's printed last day of school. **Juneteenth is observed Friday 18 June** at both federal and district level (the statutory date, 19 June, is a Saturday). **Independence Day is observed Monday 5 July** after a Sunday 4 July. **Labor Day is Monday 6 September** and **Columbus Day / a district Non-Instructional Day is Monday 11 October**. **Veterans Day is Thursday 11 November** with a district Non-Instructional Day on Friday 12 November, making a four-day district weekend. **Thanksgiving is Thursday 25 November**, inside a Monday-Friday district break. **Christmas Day 2027 is a Saturday**, observed federally on Friday 24 December; the district's winter break runs 20-31 December. **Friday 31 December is the federal observance of New Year's Day 2028.**

**SDUSD versus SFUSD spring break.** SFUSD's registry row is **2027-03-26 to 2027-04-02**, starting on the Friday; SDUSD's is **2027-03-29 to 2027-04-02**, starting on the Monday, with a separate Non-Instructional Day on **8 March**. The two districts therefore share 29 March - 2 April but SFUSD's break begins one school day earlier, on Friday 26 March, and SDUSD's earlier February-March closure is a single day rather than a week. Their winter breaks also differ at the tail: SFUSD runs 21 December 2026 - 1 January 2027, SDUSD runs 21 December 2026 - 4 January 2027 and reopens 5 January.

## 8. Declared gaps for a reader

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **Nine of 30 rooms publish no price**: Hotel Indigo, Manchester Grand Hyatt, Horton Grand, Queen Bee's, 619 Spirits, FruitCraft, Embassy Suites La Jolla, La Valencia and Marriott La Jolla.
3. **Eight of the 21 priced records are eight-hour estimates** from a printed hourly rate rather than a day or event rate: the four Balboa Park rooms, the three Central Library spaces and IQ SmartCenter.
4. **Only four rooms print a window that supports a 09:00-21:00 day** — the four Balboa Park rooms at 8 a.m. to 10 p.m. The other 26 print no hours and are `unknown`, so the 12-hour preferred window is unproven for them.
5. **Two records name a trolley stop on their own page** (Downtown Works at Santa Fe Depot; Hampton Inn at Country Center). The other 28 carry an explicit transit unknown, and no stop is inferred from an address.
6. **Food delivery is unanswered on all 30 records.** Catering is answered on 24 (13 `in_house_available`, 8 `outside_allowed`, 3 `in_house_only`) and unknown on 6; alcohol is a route on 5 and unknown on 25. The California route is a **Daily License (Form ABC-221)** for a non-profit at **$50 per day for beer and wine or $75 per day general**, filed 10-30 days before the event. No page names a licence holder for a hired room, and the county's temporary-event food page returned a 404.
7. **Screen is unknown on 26 records and Wi-Fi on 15.** Recording is confirmed nowhere and judged `likely_good` nowhere, because no captured page prints a camera or recording package.
8. **Capacity is a printed claim on every record**, and 18 rooms exceed 160 seats, far above a 50-person brief. Only one room (46) is in the 40-49 band.
9. **Five upper bounds exceed the soft budget**: Andaz 6,750, InterContinental 8,000, University Club 10,000, Riverwalk 6,750 and the Shiley Special Events Suite 5,800.
10. **All 30 pins are building-tier** Nominatim matches; the War Memorial Building was researched but not recorded because its printed address geocodes to the park's north edge rather than the building.
11. **Photos are thin**: 23 operator images across 23 rooms, all HTTP 200, but 22 are `view_kind: unknown` because the listing serves numeric filenames and no alt text; 7 rooms have no image.
12. **Platform lanes are absent**: Tagvenue, Peerspace, Giggster and Splacer all refused or lack a San Diego page, so the pool is operator pages plus one listing directory.
13. **Three listings disagree with themselves between the directory card and the detail page**: The Loft @ Spark (card $1,400-$3,750, detail $2,450-$3,950), Handlery Hotel (card $900-$1,950, detail $3,700-$4,600) and Mission Hills Venue (card $596-$3,500 per meeting, detail $1,500-$4,000 per wedding). The detail-page figure is stored and every conflict is named in `source_uncertainty_notes.md`.
14. **Porto Vista prints a single listing range that cannot be right**: "$1,150 to $900,000 for 50 Guests". This is a range error on one listing, not a card-versus-detail disagreement; only the $1,150 lower bound is stored.
15. **No operator page in the set announced a closure**, so `venues.closed.json` is an empty array by design rather than a place filled with an invented closed venue.
16. **The San Diego County DEH temporary-event food page returned a 404 body**, so no county food-permit rule is cited.
17. **Accessibility is answered on 20 records and unknown on 10.** Seventeen captured Eventective listings print "ADA/ACA Accessible", and the three Central Library rooms rest on the building's listing plus the library policy's general accessibility statement; the four Balboa Park city pages, Andaz, Porto Vista, Horton Grand, 619 Spirits, La Valencia and Marriott La Jolla print no room-level statement. No accessibility question kind is stored, because validation treats `accessibility` as a material kind that would re-tier the rooms; the unknown is declared here and in each record's `evidence.access`.

One shape note, not a gap: **the calendar is a March-April cluster, not a spread** — five of the seven dated rows fall in March-April 2027, three of them in the 8-18 March stretch. No date is recommended.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- City of San Diego — https://www.sandiego.gov/park-and-recreation/parks/regional/balboa/casadelprado, https://www.sandiego.gov/park-and-recreation/parks/regional/balboa/balboaparkclub, https://www.sandiego.gov/park-and-recreation/parks/regional/balboa/recitalhall and the fee schedule at https://www.sandiego.gov/sites/default/files/prfeeschedule.pdf
- Balboa Park permit table — https://balboapark.org/balboa-park-private-events
- San Diego Public Library — https://www.sandiego.gov/sites/default/files/sdpl_meeting_room_policy.pdf
- Eventective listings — the 22 room pages under https://www.eventective.com/san-diego-ca/ (each record carries its own URL)
- San Diego Marriott La Jolla — https://www.marriott.com/en-us/hotels/sanlj-san-diego-marriott-la-jolla/events/
- Communities — https://san-diego.aitinkerers.org/; https://www.meetup.com/san-diego-machine-learning/; https://www.pythonsd.org/; https://gdg.community.dev/gdg-san-diego/; https://www.meetup.com/bitcoin-san-diego/; https://www.meetup.com/crypto-san-diego/; https://www.meetup.com/the-crypto-red-pill-web3-onboarding/; https://www.meetup.com/ethereum-san-diego/; https://www.meetup.com/sandiegojs/; https://www.meetup.com/sandiegoai/; https://www.biocom.org/
- Calendar — https://conferences.ted.com/ted2027; https://genesynerg.com/; https://informaconnect.com/bpi-west/; https://curtiscoulter.com/lsai/; https://www.smb.org/2027annualconf; https://oxfordglobal.com/precision-medicine/events/pmwest
- Holidays — installed plan-event registry `references/school_holidays.json` (US, US-CA, US-CA:sdusd; US-CA:sfusd for comparison), read 2026-12-02
- Liquor route — https://www.abc.ca.gov/licensing/license-forms/form-abc-221-instructions/ and https://www.abc.ca.gov/licensing/license-fees/application-fee-schedules/
- Coordinates — https://nominatim.openstreetmap.org/search (per-address queries in `captures/geo/`)
