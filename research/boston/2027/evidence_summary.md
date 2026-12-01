# Evidence summary — Boston 2027, Run A (deep, from scratch)

Access date for every source: **2026-12-01**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no memory-bank edit. Currency USD, sources read in English.

## 1. What was produced

- `venues.raw.json` — **28 venue records from 18 operator or official source pages**, schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **25 of 28 with a numeric coordinate** traceable to a saved US Census geocoder response under `captures/geo/` (all building tier), and three deliberately null at CIC Cambridge with a declared reason.
- `venues.shortlist.json` — scorer output: **0 eligible / 11 shortlist_ready / 17 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **1 record**: Impact Hub Boston (previous location; "New location coming soon!" on the operator's own site).
- `communities.raw.json` — **12 records**: 4 active, 7 intermittent, 1 dormant; **9 of 12 carry a stored public contact route**; none claims co-host openness.
- `calendar_conflicts.json` — **6 organiser-dated 2027 rows**: 2 `related` (Boston AI Week, EmTech AI) and 4 `major_other` (Boston Marathon, PAX East, Anime Boston, Head of the Charles).
- `photos.raw.json` — photo inventory: **4 verified operator images across 4 rooms**, 24 rooms with no image that identifies the room, each with a recorded reason.
- `city_input.json`, `reviewed-inputs.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.
- `captures/` — 169 files: 149 top-level files (HTML and PDF captures, their `.txt` extractions, `INDEX.md` and three local tooling scripts) plus 20 geocoder responses under `geo/`. `captures/INDEX.md` maps every cited file to its URL; `mit_samberg_fees.txt` is a plain-text extraction of the fee PDF, added so the square-footage and F&B-minimum lines are reproducible without a PDF reader.

Cluster spread: **Kendall / East Cambridge 11** (CIC Cambridge ×3, MIT Samberg, The Foundry Red Multi, Multicultural Arts Center ×2, Microsoft NERD, CCAE, Cambridge Public Library Valente, Cambridge Community Center), **Downtown / Back Bay / Leather District 9** (BPL ×3, NonProfit Center ×3, CIC Boston, Workbar Back Bay, Hampshire House), **Seaport / Fort Point 4** (District Hall ×3, Artists for Humanity), **Somerville 4** (Arts at the Armory ×3, Somerville Public Library). The closed file adds Impact Hub Boston.

## 2. Real yield, and why it looks like this

Boston is an **institutional and non-profit room market with a small set of priced commercial spaces**. Universities, libraries, a non-profit centre and a city-funded arts venue print capacity, price and rules; co-working and hotel venues publish character and withhold room-level price.

- **Price is mostly public, and low.** Ten of 28 rooms print a rate or a free-use rule (seven `published_rate`, three `free`), and five more are 8-hour estimates from a printed hourly rate. The printed paid rates are **USD 600** (NonProfit Center East full day), **USD 700** (NonProfit Center Wayne Glynn), **USD 725** (MIT Samberg Conference I external day, plus a $600 half-day / $1,000 full-day F&B minimum), **USD 800** (NonProfit Center West), **USD 1,000** (BPL Orientation Room non-profit day), **USD 1,600** (BPL McKim B non-profit day) and **USD 2,200** (Multicultural Arts Center Theater non-profit 8-hour day); the free rooms are the Cambridge Public Library Valente room, the BPL Commonwealth Salon for 501(c)(3) free public meetings, and Microsoft NERD for qualifying AI/data events. The five estimates are the Foundry ($300/hour × 8 = $2,400), Workbar ($250/hour starting rate × 8 = $2,000) and District Hall ×3 ($115/hour × 8 = $920 for a single bay; $350/hour × 8 = $2,800 for the Full Assembly and the Lounge). **No recorded room price exceeds the USD 5,000 soft budget.** Two published rates do and are flagged: the CMAC commercial Friday/Saturday rate ($6,900) and The Foundry full-building rate ($8,000 for six hours).
- **Capacity is not the binding constraint.** Twenty-six of 28 rooms print a capacity of 40 or more; the two that print none are leads (Artists for Humanity, Somerville Library). The cheapest rooms are the right size.
- **Transit is the binding constraint on the tier.** Twelve of 28 rooms name a station on one of their own operator pages. The quality gate moves a transit-unknown room to `lead`, so the shortlist is almost exactly the rooms whose operators name a stop: CIC Cambridge ×3 (Kendall), CCAE (Harvard Square), NonProfit Center ×3 (South Station), the Armory ×3 (Davis Square / Magoun Square) and Workbar Back Bay (Arlington, from its location page). The Foundry also names stations (Kendall/MIT 0.4 miles, Lechmere 0.5 miles) but remains a lead on its unresolved alcohol question, not on transit. Every other room is visible but not selectable until a station is confirmed.
- **The 09:00 start is mostly unknown, and the 09:00–21:00 window is almost never printed.** The NonProfit Center's Saturday window ends at 16:00 and weekend technical support is unavailable; the District Hall Lounge and the CMAC Gallery are evening-only; MIT Samberg's day fee covers 08:00–17:00; Microsoft NERD's city-recorded hours run to 21:00 on weekdays and 18:00 on Saturdays. No other room publishes a hire window.
- **Alcohol is a licensing question everywhere and a house route in three places.** The Armory holds a beer-and-wine licence and forbids outside alcohol; Hampshire House and District Hall operate their own bars. The other 21 records are unknown. Massachusetts' one-day special permit route is recorded in `reviewed-inputs.json` with the $75/$150 daily fees and the three-week filing window.
- **Food delivery is unpublished everywhere (28/28 unknown).** Catering is clear where the operator prints it: outside professional catering allowed at The Foundry and the Armory (4 records); in-house only at MIT Samberg, District Hall ×3 and Hampshire House (5); in-house catering available at the BPL's McKim B and Orientation Room (2); unknown on the other 17.
- **Technical readiness is decent.** Screen is confirmed on 14 rooms and Wi-Fi on 11; recording is confirmed nowhere.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 11
lead: 17
top selectable: Arts at the Armory — Mezzanine (score 0.6750, tier shortlist_ready)
```

The eleven shortlist-ready rooms (from `venues.shortlist.json`, names and flags verbatim):

```
0.6750  Arts at the Armory — Mezzanine                  cost_unknown,screen_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
0.6750  Arts at the Armory — ROOTED Café                cost_unknown,screen_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
0.6260  NonProfit Center — Jonathan Spack Conference Center East  availability_unconfirmed,final_quote_required,duration_window_not_supported
0.5970  NonProfit Center — Wayne Glynn Community Room   wifi_unknown,availability_unconfirmed,final_quote_required,duration_window_not_supported
0.5750  CIC Cambridge — Mosaic                          cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed,map_location_unknown
0.5750  CIC Cambridge — Santo Domingo                   cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed,map_location_unknown
0.5700  Workbar Back Bay — Event Space                  screen_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.5500  Cambridge Center for Adult Education — Multipurpose Room  cost_unknown,screen_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.5380  NonProfit Center — Jonathan Spack Conference Center West  availability_unconfirmed,final_quote_required,duration_window_not_supported
0.5000  Arts at the Armory — Performance Hall           oversized_capacity,cost_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
0.4950  CIC Cambridge — Venture Café                    cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed,map_location_unknown
```

The seventeen leads, and why each is a lead rather than a shortlist option:

```
Artists for Humanity EpiCenter             no capacity printed; capacity and location questions
Boston Public Library — Commonwealth Salon no station printed (location question)
Boston Public Library — McKim Conference Room B  no station printed (location question)
Boston Public Library — Orientation Room   no station printed (location question)
Cambridge Community Center — Common Room   no station printed; cost is a range
Cambridge Public Library — Valente Branch Program Room  no station printed; Cambridge 501(c)(3) eligibility
CIC Boston — Event Space (50 Milk Street)  no station named beyond "the T"; no price
District Hall — Full Assembly              no station printed; 250 capacity needs an assignment
District Hall — Lounge                     no station printed; evening-only window
District Hall — Single Bay                 no station printed
Hampshire House — Third Floor              no station printed; no price
Microsoft New England (NERD)               no per-room capacity; no station printed
MIT Samberg — Conference I                 no seat count in the fee PDF; no station printed
Multicultural Arts Center — Gallery        no station printed; weekday evenings only
Multicultural Arts Center — Theater        no station printed; non-profit rate needs confirmation
Somerville Public Library — Auditorium     no capacity; reservations closed until 19 January 2027
The Foundry — Red Multi Room               alcohol route unknown (material question); transit is sourced
```

The Foundry is the one room whose transit fix did not change its tier: its record now names Kendall/MIT (0.4 miles, Red Line) and Lechmere (0.5 miles, Green Line) from the event-rentals page, but the open alcohol question is a material verification kind, so the scorer keeps it at `lead`. Workbar's station fix does move it: it is the eleventh shortlist-ready room.

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 28
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 25/28, all building tier (3 CIC Cambridge null by design)
geo responses saved: 20 files - 16 distinct usable address responses, 1 duplicate
  (census_test.json repeats 700 Boylston), 2 rejected CIC queries, 1 unparsable nominatim
records with a printed price or free-use rule: 10 (7 published_rate, 3 free)   estimated_from_rate: 5   unpriced: 13
records naming a transit stop on their own page: 12   unknown: 16
screen confirmed: 14   Wi-Fi confirmed: 11   recording confirmed_good: 0
alcohol unknown: 21/28   route_only: 6/28   yes_in_house: 1/28
food-delivery unknown: 28/28
catering: outside_allowed 4 / in_house_only 5 / in_house_available 2 / unknown 17
decision_checks present (catering, food_delivery, alcohol): 28/28
over soft budget: 0 (two published rates above budget are flagged in the gaps)
capacity basis: seated 7 / venue_claim 19 / unknown 2
communities: 12 (4 active, 7 intermittent, 1 dormant) with 9 stored contact routes
calendar rows: 6
```

Scorer reproducibility: two runs of `score_venues.py` with `--event-date 2026-12-01 --event-duration-hours 8 --budget-usd 5000 --target-attendance 50` produced byte-identical output (`cmp` clean).

Photos (`photos.raw.json`): 4 verified operator images across 4 rooms (NonProfit Center East, NonProfit Center West, Armory ROOTED Café, Microsoft NERD conference centre); 24 rooms have no kept image. `view_kind` is asserted only where the operator's own filename or alt text names the room; nothing is labelled from a visual inspection. The BPL community-rooms capture carried placeholder cards only, so no BPL image is claimed.

## 5. Calendar yield

Six organiser-dated 2027 rows, each read from the organiser's own page:

- **Boston AI Week 2027** — 2027-09-16..2027-10-28, across Massachusetts, core festival week 2027-09-24..2027-10-01. The organiser prints "Boston AI Week 2027: The Festival of AI takes over Massachusetts. September 16 – October 28, 2027 · Six weeks across Massachusetts · Core Festival Week: September 24 – October 1". `kind: related`, relevance `ai`, severity `high`.
- **EmTech AI 2027** — 2027-05-11..13, MIT campus, Cambridge. The organiser prints "Tuesday, May 11, 2027 - Thursday, May 13, 2027" and "In-person on the MIT campus and Online". `kind: related`, relevance `ai`, severity `medium`.
- **131st Boston Marathon** — 2027-04-19, Hopkinton to Boston. The B.A.A. prints "Boston Marathon Apr 19th, 2027" and "The 131st Boston Marathon presented by Bank of America will be held on April 19, 2027". `major_other`; the closure table is a verification question.
- **PAX East 2027** — 2027-04-22..25, Thomas M. Menino Convention & Exhibition Center. The show site prints daily hours and "Apr 22 - 25, 2027"; a navigation line prints "Apr 21, 2027", recorded as a conflict. `major_other`.
- **Anime Boston 2027** — 2027-05-28..30, Hynes Convention Center. The body prints "May 28-30, 2027, Memorial Day Weekend"; the page title prints "May 27-29, 2027", recorded as a conflict. `major_other`.
- **Head Of The Charles Regatta 2027** — 2027-10-22..24, Charles River. The organiser prints "HEAD OF THE CHARLES REGATTA - OCT. 22-24, 2027". `major_other`.

No 2027 Web3 or fintech date is asserted. **Boston Fintech Week 2027** prints only "September" (its own site still shows the 2026 dates, 22–25 September 2026); **Boston Blockchain Week** prints only a 2026 edition in Quincy. **Boston Book Festival** returned HTTP 403 and was not recorded. No date was invented for any of them.

The shape, recorded without ranking any week: mid-April carries the marathon (19 April) and PAX East (22–25 April); late May carries Anime Boston over Memorial Day weekend; mid-May carries EmTech AI at MIT; the September–October block carries Boston AI Week and the Head of the Charles (22–24 October). **No date is recommended here**; which week to use is a decision for the reader.

Date-commitment check, run for this revision: every `.md`/`.json` in `research/boston/2027` was tested, excluding `captures/` and this summary. Seventeen terms were tested — `recommend a date`, `recommended date`, `date recommendation`, `best week`, `best date`, `best time`, `most useful`, `single most`, `ideal date`, `ideal week`, `optimal date`, `preferred date`, `proposed date`, `target date`, `hold the date`, `commit to`, `works best`:

```
date-commitment check: 17 terms, 11 files, 0 raw matches
scope: research/boston/2027/**/*.md and *.json, excluding captures/ and evidence_summary.md
```

`city_input.json` has `"target_date": null` and `"date_window": "2027-01-01 to 2027-12-31"`. The list is lexical only, so every calendar inference and this summary were read by hand as well as grepped; no week is ranked as the best or most useful time to run the event.

## 6. Community yield

**Active (4).** **AI Tinkerers Boston** lists dated 2026 builder events (26 October, 5 October, 28 September, 3 September, 29 June) and a next event on 7 December 2026; it prints no member count and no venue. **Boston Blockchain Association** prints a dated in-person forum on 1 December 2026 at Federal Reserve Plaza, "3,800+ Meetup members" and "175+ Avg. event attendees" (site claims). **Boston BitDevs** lists Socratic Seminars on 5 November, 13 August, 30 July, 10 April and 22 January 2026 with a public RSVP page. **Startup Boston** runs Startup Boston Week 2026 on 14–18 September (year from the "SBW2026" label).

**Intermittent (7).** **PyData Boston** prints a monthly cadence and a public Slack invite but no dated event in the capture. **Cambridge Biotech Club** prints 5,256 members "As of November 16, 2026" and a contact page, but its event spotlight is script-loaded and printed no date. **CryptoMondays Boston** describes an in-person Web3 chapter but its Luma calendar shows no listed event. **LFDT Boston** has 2,172 members and regular sessions, all online in the capture. **Boston Founder Funder Meetup** describes Round 6 with a time and city but no date. **Harvard Data Science Initiative** prints dated 2027 seminars (9 March, 5 April 2027) — after the access date. **MIT Sloan AI and ML Club** has a contact page but no dated public event.

**Dormant (1).** **Boston Computational Biology and Bioinformatics Meetup** (3,844 members) — the most recent dated event is 25 September 2025, more than 12 months before access.

The honest shape: **the AI scene is builder-heavy and current; biotech-data is large but quiet on its own pages; Web3 has one institutionally connected association plus a technical BitDevs group; the start-up scene is conference-shaped.** Nine groups publish a contact route; none publishes co-host or venue-partnership language, so `cohost_open` is false on all 12 and the strongest co-host candidates are graded on their event programmes, not on a promise.

## 7. Holiday interaction (from the registry, not invented)

Source: the plan-event holiday registry edition **05197ef1** — the **US**, **US-MA** and **US-MA:bps** rows, read-only. Evacuation Day and Bunker Hill Day are labelled Suffolk County days in the registry and are repeated with that label here; no other day is described as local.

Federal (US) holidays in 2027 and their weekdays:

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

Massachusetts (US-MA) adds or restates:

- 2027-03-17 Evacuation Day — **Wednesday, Suffolk County only**
- 2027-04-19 Patriots' Day — Monday
- 2027-06-17 Bunker Hill Day — **Thursday, Suffolk County only**
- 2027-06-19 Juneteenth — **Saturday** (the federal layer observes Friday 18 June)
- 2027-07-05 Independence Day — Monday (substitute)
- 2027-12-25 Christmas Day — **Saturday**

Boston Public Schools (US-MA:bps), from the SY26-27 calendar and therefore only through 30 June 2027:

- 2026-12-24..2027-01-01 Winter Recess — school closed; students return 5 January 2027
- 2027-02-16..2027-02-19 February Recess — Tuesday to Friday
- 2027-03-26 Good Friday — Friday
- 2027-04-19 Patriots' Day — Monday
- 2027-04-20..2027-04-23 Spring Recess — Tuesday to Friday
- 2027-05-31 Memorial Day — Monday
- 2027-06-18 Juneteenth observed — Friday
- 2027-06-22 Last day of school (180 days)

What that means for candidate weekdays, stated without recommending any: **Patriots' Day and the BPS spring recess make 19–23 April 2027 a five-day school-holiday block**, and the Boston Marathon falls on the Monday inside it. **Memorial Day weekend runs 29–31 May**, with Anime Boston at the Hynes across 28–30 May. **Thanksgiving week loses Thursday 25 and, in schools, Friday 26 November.** **Christmas 2027 falls on a Saturday**, so the federal substitute is Friday 24 December and New Year's Day 2028 is observed on Friday 31 December; the BPS winter recess for SY27-28 is unknown because the calendar is not published. **Evacuation Day (17 March) and Bunker Hill Day (17 June) affect Suffolk County offices only** and are marked as such.

Registry coverage, honestly: the US and US-MA layers attest the whole window 2027-01-01..2028-01-07. The **US-MA:bps layer attests only 2027-01-01..2027-06-30**; its 2027-07-01..2028-06-30 coverage row is `pending`, so the BPS summer recess and every SY27-28 break are unknown and are declared as a gap. There is no City of Boston municipal holiday row, so no city-only holiday is asserted.

## 8. Every gap, stated

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **Thirteen of 28 rooms publish no price at all** (CIC Cambridge ×3, CIC Boston, Cambridge Community Center, Somerville Library, Artists for Humanity, Armory ×3, CMAC Gallery, CCAE, Hampshire House); **five more are 8-hour multiplications of a printed hourly rate** (The Foundry, Workbar, District Hall ×3). Their cost is unknown or estimated, not a quote.
3. **Transit is known on 12 of 28 rooms only.** All 16 others are explicit unknowns with a location question; no stop is inferred from an address.
4. **Coordinates are a geocoder product, not a door.** 25 pins are Census building-tier matches; CIC Cambridge's three rooms are null because the geocoder resolves One Broadway to a different building, and the failed queries are saved.
5. **MIT Samberg's seat count is not in the fee PDF.** 125 is a venue claim with a capacity question. The same schedule does print Conference I's 1,830 NSF and its $600 half-day / $1,000 full-day F&B minimum; `captures/mit_samberg_fees.txt` reproduces those lines from the PDF.
6. **The BPL prices are from a January 2020 guide.** They are published rates, not current quotes.
7. **Microsoft NERD publishes no per-room capacity.** Only the whole-centre 430-person figure across four rooms is printed, so it cannot be matched to a 50-person brief without an assignment.
8. **The NonProfit Center's Saturday window ends at 16:00 and weekend technical support is unavailable**, so a 09:00–17:00 Saturday hire does not fit; the duration flag is recorded, not resolved.
9. **Food delivery is unanswered on 28 of 28 records.**
10. **Alcohol is unanswered on 21 of 28 records**, a house route on 7. No venue page publishes an alcohol permission for a rented room; the Massachusetts one-day permit is recorded in `reviewed-inputs.json`.
11. **Photographs are thin but real:** four verified operator images across four rooms; 24 rooms have no image that names the room.
12. **The calendar has no 2027 Web3 or fintech row.** Boston Fintech Week prints only a month; Boston Blockchain Week prints only a 2026 edition; the Boston Book Festival page returned HTTP 403.
13. **Two organiser pages contradict themselves on their own 2027 dates** (PAX East 21 vs 22–25 April; Anime Boston 27–29 vs 28–30 May); both conflicts are recorded.
14. **Boston AI Week 2027 names no single 2027 venue**, so its row carries the state-wide frame and a venue question.
15. **The registry's BPS layer stops at 2027-06-30**; the summer recess and SY27-28 breaks are unknown.
16. **Blocked lanes are recorded, not hidden:** bpl.org (AWS WAF), mass.gov (403), animeboston.com and bostonbookfest.org (403), Greentown Labs (Cloudflare), WeWork/Spaces and Harvard i-lab (no public room page).
17. **Only one closed venue was found.** No captured Boston operator page marked a room permanently closed, so the closed file has one record rather than a padded pair.
18. **No aggregator evidence.** Every record cites an operator page, an organiser page or an official document saved in `captures/`; Peerspace, Eventective, Tagvenue and The Vendry were discovery lanes only.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- CIC Cambridge — https://cic.com/cambridge/events-spaces/ and https://cic.com/cambridge/meeting-rooms/
- MIT Samberg Conference Center — https://scheduling.mit.edu/static/samberg-use-fees.pdf
- The Foundry — https://cambridgefoundry.org/event-rentals and https://cambridgefoundry.org/rooms/red-multi-room
- Multicultural Arts Center — https://multiculturalartscenter.org/venue
- Microsoft New England — https://microsoftnewengland.com/conference-center/ and the City of Cambridge inventory PDF
- Cambridge Center for Adult Education — https://ccae.org/about/rentals
- Cambridge Public Library — https://www.cambridgema.gov/Departments/cambridgepubliclibrary/iwantto/bookaroomatalibrary
- Cambridge Community Center — https://www.cambridgecc.org/rent-space.html
- Boston Public Library — https://www.bpl.org/conference-room-rentals/, https://www.bpl.org/community-rooms/ and the January 2020 pricing guide
- NonProfit Center — https://tsne.org/the-nonprofit-center/
- CIC Boston — https://cic.com/boston/meeting-rooms/
- Workbar — https://www.workbar.com/event-space-rental and https://www.workbar.com/locations/back-bay
- Hampshire House — https://www.hampshirehouse.com/faq/
- District Hall — https://districthallboston.org/host-an-event/ and https://districthallboston.org/meetingbookings/
- Artists for Humanity — https://www.afhboston.org/event-venue
- Arts at the Armory — https://artsatthearmory.org/venue-rental/rental-faqs/ and https://artsatthearmory.org/contact-us/getting-here/
- Somerville Public Library — https://somervillepubliclibrary.org/how-do-i/reserve-a-room/
- Closed venue — https://boston.impacthub.net/
- Communities — https://boston.aitinkerers.org/, https://boston.pydata.org/, https://www.meetup.com/boston-computational-biology-and-bioinformatics-meetup/, https://www.cambridgebiotechclub.org/, https://luma.com/cmboston, https://www.meetup.com/lfdt-boston, https://bostonblockchain.org/, https://bostonbitdevs.org/, https://bostonffmeetup.com/, https://www.startupbos.org/, https://datascience.harvard.edu/, https://sloangroups.mit.edu/aiml/home/
- Calendar — https://aiweek.boston/, https://event.technologyreview.com/emtech-ai-2027, https://www.baa.org/races/boston-marathon/, https://east.paxsite.com/, https://www.animeboston.com/, https://hocr.org/
- Alcohol route — https://www.mass.gov/info-details/apply-for-a-special-license-or-permit-abcc and https://www.boston.gov/permitting/permits/special-one-day-alcohol-license
- Food route — https://www.boston.gov/sites/default/files/file/document_files/2018/08/temporary_food_permit.pdf
- Coordinates — https://geocoding.geo.census.gov/geocoder/locations/onelineaddress (per-address queries in `captures/geo/`)
- Holidays — plan-event registry, edition 05197ef1 (read-only; US, US-MA and US-MA:bps rows only)
