# Evidence summary — Vancouver 2027, Run A (deep, from scratch)

Access date for every source: **2026-12-01**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no memory-bank edit. Currency CAD, sources read in English.

## 1. What was produced

- `venues.raw.json` — **27 venue records from 10 operators** (11 operator pages, because one association runs two centres), schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **27 of 27 with a numeric coordinate** traceable to a saved Photon response under `captures/geo/` (26 building tier, 1 street tier).
- `venues.shortlist.json` — scorer output: **0 eligible / 26 shortlist_ready / 1 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **empty array**: no Vancouver venue in this run was evidenced as closed. The file exists so the absence is explicit.
- `communities.raw.json` — **11 records**: 2 active, 6 intermittent, 3 dormant; **11 of 11 carry a stored public contact route**; none claims co-host openness.
- `calendar_conflicts.json` — **6 organiser-dated 2027 rows**: 3 `related` (Web Summit Vancouver, Invest Canada '27, AIIC) and 3 `major_other` (Vancouver Fringe, BMO Vancouver Marathon, Vancouver Sun Run).
- `photos.raw.json` — photo inventory for all 27 rooms: **16 verified operator images kept across 16 rooms**, 11 rooms with no image that identifies the room, each with a recorded reason.
- `fx_evidence_2026-12-01.md` — Bank of Canada basis dated 2026-11-30, USD 1 = CAD 1.4275, with hand recomputations and reverse checks; ECB 2026-12-01 cross-check recorded.
- `captures/` — 97 top-level files including `INDEX.md`, the FX XMLs, the LCRB and VCH pages, the CDM brochure PDF and its text extraction, and **15 files under `geo/`** (14 address responses plus `summary.json`).
- `city_input.json`, `reviewed-inputs.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.

## 2. Real yield, and why it looks like this

Vancouver's 50-seat market is a **community-centre market with a handful of purpose-built rooms**. The City of Vancouver's own community-centre pages are behind Cloudflare and its headless render failed on this host, but the independent community-centre associations publish their own room tables — and those tables print hourly rates, capacities and, on several sites, explicit food and liquor rules. The associations are therefore the backbone of this bundle.

- **Price is the norm, not the exception.** 22 of 27 rooms print a rate. The priced set runs from **USD 224.17** (Kitsilano Community Centre — Multipurpose Room, CAD 320.00) to **USD 2,409.81** (Heritage Hall — Ballroom, CAD 3,440.00), and **no record crosses the USD 5,000 soft budget**. The unpriced rooms are Mount Pleasant's Dance Studio ('Base Price: N/A'), the CDM Atrium (a garbled rate block) and the three SFU Harbour Centre rooms (the current site no longer publishes rates).
- **Capacity is published more reliably than booking windows.** 25 rooms print a seated or standing figure; 2 print a venue claim (Heritage Hall's 200 maximum, CDM's '60 comfortably, 75 max'). Only 7 rooms evidence a window that reaches 18:00, and 4 Dunbar rooms evidence a Saturday close at 16:00. **No room publishes the preferred 09:00-21:00 interval.**
- **Transit is the weakest field.** Only 5 room records at 2 venues name a station on their own pages: SFU Harbour Centre ('directly across from... Waterfront Station') and Coal Harbour Community Centre ('easy access from Waterfront Station'). The other 22 carry an explicit unknown rather than a stop inferred from the address.
- **Technical readiness is patchy.** Screen or projector is confirmed on 11 rooms; Wi-Fi is confirmed on only 5 (the two CDM rooms and the three SFU rooms). Recording is unknown on all 27 — no captured page publishes a recording permission or a recording package.
- **Alcohol is answered more often than food delivery.** 11 records print a permit or licence route (BC Special Event Permit or a valid liquor licence), 3 Hillcrest records refuse alcohol during centre operating hours, and 13 are unknown. No record prints a yes/no food-delivery permission; Heritage Hall says only that deliveries are the renter's responsibility. 19 records answer catering (16 outside caterer welcome, 3 in-house service).

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 26
lead: 1
top selectable: Coal Harbour Community Centre — Multi-Purpose Room (score 0.7981, tier shortlist_ready)
```

Top five by score (from `venues.shortlist.json`):

```
0.7981  Coal Harbour Community Centre — Multi-Purpose Room  wifi_unknown,availability_unconfirmed,final_quote_required
0.7899  Mount Pleasant Community Centre — Multipurpose Room 2  wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7863  Kerrisdale Community Centre — Room 015  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.7863  Kerrisdale Community Centre — Room 221  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.7863  Kerrisdale Community Centre — Room 222  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
```

The single lead, and why it is a lead rather than a shortlist option:

```
Coal Harbour Community Centre — Activity Room  30 seated: below the 40-seat core threshold, with a material capacity question
```

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 27
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 27/27 (26 building tier, 1 street tier)
geo responses saved: 14 address queries + summary.json
records with a printed price: 22   unpriced: 5
records naming a transit stop on their own page: 5 (2 venues)   unknown: 22
event-window status sourced: 11 (4 Kerrisdale at Saturday close 18:30; 2 Coal Harbour to 12 am; 1 Heritage Hall Saturday block; 4 Dunbar cannot_to_5 at 16:00)
screen confirmed: 11   Wi-Fi confirmed: 5   recording confirmed_good: 0   likely_good: 0
alcohol answered: 11 permitted + 3 refused   unknown: 13   food-delivery permission printed: 0/27 (Heritage Hall adds a renter-responsibility clause)
catering answered: 19
over soft budget: 0
capacity basis: seated 23 / standing 2 / venue_claim 2
communities: 11 (2 active, 6 intermittent, 3 dormant) with 11 stored contact routes
calendar rows: 6
```

Photos (`photos.raw.json`):

```
rooms inventoried: 27
verified operator images kept: 16
rooms with >=1 verified image: 16
rooms with 0: 11
```

`view_kind` is asserted only where the operator's own alt text or filename names the room or the floor plan, or where the image sits in the room's card on the operator page; nothing is labelled from a visual inspection. The eleven rooms with no kept image are the Hillcrest rooms, three of the four Dunbar rooms, the Kitsilano drop-out room, the SFU rooms, the CDM rooms, the Beaumont rooms (only floor plans were kept), the Mount Pleasant room without a card image and the Heritage outtakes; their pages either load galleries through JavaScript or carry site chrome only. A human should eyeball any strip before it is rendered.

## 5. Calendar yield

6 organiser-dated 2027 rows, each read from the organiser's own page:

- **Web Summit Vancouver 2027** — 2027-05-25..28, Vancouver Convention Centre (the organiser prints 'Vancouver • May 25-28, 2027' and 'Join us at the Vancouver Convention Center'). Topic/audience relevance: `related`, relevance `ai`, severity `high`.
- **Invest Canada '27 (CVCA)** — 2027-06-01..03, Vancouver (the organiser prints 'VANCOUVER' and 'JUNE 1-3, 2027'; no building is printed). `related`, relevance `fintech`, severity `medium`.
- **International AI Innovation Conference 2027 (AIIC)** — 2027-04-01..02, UBC Robson Square (the organiser prints 'April 1–2, 2027 • UBC Robson Square, Vancouver, BC'). `related`, relevance `ai`, severity `medium`.
- **Vancouver Fringe Festival 2027** — 2027-09-09..19, Granville Island (the organiser prints 'September 9 – 19, 2027'). `major_other`, relevance `other`, severity `none`: an arts festival is a crowd and transport flag, not a topic fit.
- **BMO Vancouver Marathon 2027** — 2027-05-02, city-wide (the organiser prints 'In-person : Sunday, May 2, 2027'). `major_other`: road closures on race morning.
- **Vancouver Sun Run 2027** — 2027-04-18, downtown start at Burrard and Georgia, finish at BC Place (the organiser landing page prints 'The 43rd Vancouver Sun Run is on Sunday, April 18, 2027'; the 10K course page, saved as `captures/cal_sunrun_course.html`, prints 'starting at Burrard and Georgia' and 'Finish outside the iconic BC Place Stadium'; the FAQ page, saved as `captures/cal_sunrun_faq.html`, prints 'The roads start closing as early as 5 a.m.'). `major_other`: road closures on race morning.

Checked but not recorded, because no organiser page printed a 2027 date at access: the **2027 Vancouver International Jazz Festival** (organiser page prints submissions but no dates), **Vancouver Startup Week 2027** (the site still shows 2026), **Vancouver Pride 2027** (no date printed) and the **Vancouver International Auto Show 2027** (vancouverautoshow.ca did not resolve; ticketing and listing sites print 31 March-4 April, which is not organiser evidence). **nwHacks 2027** (16-17 January at UBC Life Sciences Institute) was read on its organiser page and is not recorded as a calendar row because a student hackathon is neither a topic match nor a city-logistics event for a 50-person AI day; it is noted here so a reader can see it was checked.

The shape, recorded without ranking any week: February has Family Day (15th); April has the Sun Run (18th) and AIIC (1-2); May has the marathon (2nd) and Web Summit (25-28); June has Invest Canada (1-3); September has the Fringe (9-19) and Truth and Reconciliation Day (30th). **No date is recommended here**; which week to use is a decision for the reader.

Date-commitment check, run for this revision: every `.md`/`.json` in `research/vancouver/2027` was tested, excluding `captures/` and this summary. Seventeen terms were tested — `recommend a date`, `recommended date`, `date recommendation`, `best week`, `best date`, `best time`, `most useful`, `single most`, `ideal date`, `ideal week`, `optimal date`, `preferred date`, `proposed date`, `target date`, `hold the date`, `commit to`, `works best`:

```
date-commitment check: 17 terms, 12 files, 2 raw matches
calendar_conflicts.json — "date recommendation"
reviewed-inputs.json — "recommended date"
scope: research/vancouver/2027/**/*.md and *.json, excluding captures/ and evidence_summary.md
```

The list is lexical only: it cannot catch a sentence that steers by describing a week as advantageous without using a ranking term. Every calendar inference and this summary were therefore read by hand as well as grepped. `city_input.json` has `"target_date": null` and `"date_window": "2027-01-01 to 2027-12-31"`; no week is ranked as the best or most useful time to run the event.

## 6. Community yield

Two active in-person groups. **Ethereum Vancouver Meetup Group** (1,588 members) meets every Thursday at 6:00 PM at DCTRL, 328 West Hastings; the four October 2026 editions drew 5-7 people and the page links a Discord, Telegram and YouTube livestream. **BTC VanCity** (1,662 members) met at Funk Coffee Bar on 2026-05-14, 2026-06-17, 2026-08-23 and 2026-11-05, with 71 attendees at the August block party.

Six intermittent. **Vancouver AI Developer Group (AI Camp)** is the largest AI membership in the city (4,016) but every event in the capture is an online webinar. **Vancouver AI, Machine Learning and Computer Vision Meetup** (560), **Machine Learning Meetup Group** (1,787), **Vancouver Data Science and Big Data Meetup** (3,533), **TruNorth AI Community's Vancouver chapter** (33, monthly at The Butcher & Bullock, first dated edition 2026-12-09) and **Startup Grind Vancouver** (no dated event in the capture) are all reachable but do not evidence a current in-person cadence.

Three dormant, kept as historical lists: **Vancouver Azure Data & AI User Group** (890; last event 2025-03-04 at Microsoft, 155 Water St), **Vancouver — Cognitive, AI & Data Science Meetup** (1,557; last event 2022) and **Bitcoin Vancouver** (3,691; last event 2022).

The honest shape: **the Web3 scene is the most reliably in-person, the AI scene is large but currently online-first, and the biggest lists are dormant.** No group page publishes sponsorship or co-host language, so `cohost_open` is false on all eleven and the strongest co-host candidates are graded on their event programmes, not on a promise.

## 7. Holiday interaction (from the registry, not invented)

Source: the plan-event holiday registry edition **a573c1a2** — the **CA** and **CA-BC** public rows and the **CA-BC:vsb** school rows, read-only. 2027 has 52 Saturdays; the first is 2027-01-02 and the last is 2027-12-25.

Canadian and BC public holidays in 2027 and their weekdays, as held in the registry:

- 2027-01-01 New Year's Day — Friday (CA and CA-BC)
- 2027-02-15 Family Day — Monday (CA-BC only; the national layer has no Family Day)
- 2027-03-26 Good Friday — Friday (CA and CA-BC)
- 2027-05-24 Victoria Day — Monday (CA and CA-BC)
- 2027-07-01 Canada Day — Thursday (CA and CA-BC)
- 2027-08-02 B.C. Day — Monday (CA-BC only)
- 2027-09-06 Labour Day — Monday (CA and CA-BC)
- 2027-09-30 National Day for Truth and Reconciliation — Thursday (CA and CA-BC)
- 2027-10-11 Thanksgiving Day — Monday (CA-BC only; this is the single day the CA national coverage rows step around)
- 2027-11-11 Remembrance Day — Thursday (CA and CA-BC)
- 2027-12-25 Christmas Day — **Saturday** (CA and CA-BC)
- 2027-12-26 Boxing Day — Sunday (CA only)

Vancouver School Board breaks on candidate weekdays, as held in the CA-BC:vsb layer:

- Spring Break 2027-03-15..2027-03-25 (Monday to Thursday) — the two weekends inside the break are 2027-03-20 and 2027-03-21.
- Summer Break 2027-07-01..2027-09-05 — the whole summer, including every July and August Saturday; the coverage row for this span is flagged needs_human_verify because the end bound is drawn from two calendars.
- Winter Break 2027-12-20..2027-12-31 — includes the Christmas Saturday 2027-12-25.

What that means for candidate weekdays, stated without recommending any: **one public holiday falls on a Saturday** (2027-12-25 Christmas Day), and Boxing Day 2027-12-26 is the Sunday after Christmas; 2027-01-01 is a Friday. Spring is the densest holiday season — Family Day (15 February), Spring Break (15-25 March) and Good Friday (26 March) sit inside six weeks. Summer Saturdays fall inside the school summer break, and the Fringe (9-19 September) starts after the break ends on 5 September. The registry's CA-BC coverage row attests 2027-01-01..2027-12-31; the CA national coverage is split around 2027-10-11; the CA-BC:vsb coverage attests 2027-01-01..2028-01-07 with the summer row flagged. There is **no City of Vancouver civic holiday row** in the registry, so no city day is asserted.

## 8. Every gap, stated

1. **availability** — No 2027 availability, hold or quote exists anywhere in this package. Every record carries an availability question and nothing is a booking.
2. **cost** — 22 of 27 rooms publish a printed rate; 5 publish none (Mount Pleasant Community Centre — Dance Studio; Centre for Digital Media — Atrium & Kitchen; SFU Harbour Centre — Earl & Jennie Lohn Policy Room (7000); SFU Harbour Centre — Sauder Industries Policy Room (2270); SFU Harbour Centre — Terasen Cinema (1800)). Their cost is unknown, not zero. At the 8-hour fallback the priced set runs from USD 224.17 (Kitsilano Community Centre — Multipurpose Room, CAD 320.00) to USD 2,409.81 (Heritage Hall — Ballroom, CAD 3,440.00); no record exceeds the USD 5,000 soft budget.
3. **location** — 22 of 27 rooms print no station on their own pages. Only SFU Harbour Centre ('directly across from... Waterfront Station', 3 rooms) and Coal Harbour Community Centre ('easy access from Waterfront Station', 2 rooms) name a stop; every other nearest stop is an explicit unknown, not inferred from the address.
4. **coordinates** — All 27 records carry a numeric coordinate derived through the Photon (Komoot) geocoder from the address printed on the operator page; every query and response is saved under captures/geo/ with summary.json. Twenty-six are building-tier by housenumber and one (Mount Pleasant, 1 Kingsway) is street-tier because the response carried no house number. Several responses name a different business at the same address (Axe Capoeira at Kerrisdale and Strathcona, Internet Archive Canada at 330 W Pender, SBGC Clothing at 316 W 5th Ave); the pin is the printed address, not the door.
5. **event_window** — Seven rooms evidence a window that supports 09:00-18:00: the four Kerrisdale rooms (Saturday close 18:30), Coal Harbour's Multi-Purpose and Activity rooms ('rent any of the rooms up until 12 am') and Heritage Hall (Saturday block 09:00-midnight). Four Dunbar rooms are evidenced as NOT reaching 17:00 on a Saturday (weekend close 16:00). The remaining 16 rooms print no hire window at all, so the preferred 09:00-21:00 hire is unsupported there and carried as a question.
6. **licence** — Alcohol is answered on 11 records (BC Special Event Permit or liquor licence route printed by the venue), refused during operating hours on 3 Hillcrest records, and unknown on the other 13. No record prints a yes/no food-delivery permission; Heritage Hall says only that deliveries are the renter's responsibility. No hotel, bar or restaurant mention is read as a permission.
7. **lanes** — Platform lanes are closed, not used. Peerspace, Tagvenue, Giggster, Eventective, Deskpass and Renthese appeared only in discovery searches; no record cites a platform listing. cityofvancouver.ca room-rental pages (vancouver.ca) returned Cloudflare HTTP 403 to curl and the local headless Chromium crashed, so the City of Vancouver's own community-centre pages (Coal Harbour, Creekside, Hillcrest, Thunderbird) are a declared inaccessible lane; the association sites (westendcc.ca, kitscc.com, dunbarcentre.org, kerrisdalecc.com, mountpleasantcc.ca, roundhouse.ca) were used instead.
8. **lanes** — UBC Robson Square (robsonsquare.ubc.ca) served a JavaScript browser-verification wall and no rental page could be read; the UBC venue lane is therefore a declared gap even though the AIIC 2027 conference prints UBC Robson Square as its venue. Britannia Community Centre publishes rooms but withholds rates ('call the Facility Support Clerk for rates'), so it is not recorded. Roundhouse Community Centre prints 'many rate categories... reach out to the Rental Coordinator' and no figures, so it is not recorded.
9. **events** — Six organiser-dated 2027 rows are captured: Web Summit Vancouver (2027-05-25..28, Vancouver Convention Centre), Invest Canada '27 (2027-06-01..03, venue not printed), AIIC (2027-04-01..02, UBC Robson Square), Vancouver Fringe (2027-09-09..19, Granville Island), BMO Vancouver Marathon (2027-05-02) and Vancouver Sun Run (2027-04-18). The 2027 Vancouver International Jazz Festival and Vancouver Startup Week had no organiser-printed 2027 dates at access, so no date is recorded for them. The Vancouver International Auto Show 2027 (31 March-4 April per ticketing and listing sites) could not be read from an organiser domain (vancouverautoshow.ca did not resolve), so it is not recorded.
10. **holidays** — The CA national public layer covers 2027-01-01..2027-10-10 and 2027-10-12..2028-01-07, with 2027-10-11 covered by the CA-BC Thanksgiving row rather than the national layer. The CA-BC layer covers the full year. The CA-BC:vsb school layer covers 2027-01-01..2028-01-07, but its 2027-07-01..2027-09-05 coverage row is flagged needs_human_verify because the summer bound is drawn from two school calendars; that flag is declared, not resolved. The registry carries no City of Vancouver civic holiday row.
11. **photos** — Photo coverage is thin but real: 16 operator images across 16 rooms (view_kind: 14 interiors, 2 floor plans; view_kind_basis: 10 filename, 4 alt text, 1 operator caption, 1 gallery position); 11 rooms carry an explicit withheld record because their pages load galleries through JavaScript or carry only site chrome. view_kind is a keyword classification from alt text or filename, never a visual inspection.
12. **records** — Field conflicts are recorded, not resolved: the Beaumont page prints both '316 West 5th Avenue' and '326 West 5th Ave' for the same building; Mount Pleasant prints a 1,350 sq ft room with a '2nd Floor Capacity: 50' and describes a maximum of 50; Coal Harbour prints 'Standing Capacity 100 / Seating Capacity 80' for the Multi-Purpose Room and the record carries 80 seated; West End capacities are explicitly 'standing room only', carried as standing.
13. **closed** — No closed venue is evidenced in this run, so venues.closed.json is an empty array rather than a guessed entry. HiVE Coworking's former 128 West Hastings space is advertised as 'Previously HiVE Coworking' by a commercial realtor, but the organisation relocated to 420 West Hastings and still operates, so the old address is a relocation, not a closure.
14. **sources** — No aggregator evidence: every record cites an operator page, an organiser page or an official document saved in captures/. Discovery surfaces (Peerspace, Tagvenue, Giggster, Eventective, Deskpass, Renthese, search snippets, an older SFU rate index) never appear as a record's source_url or price evidence.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- Dunbar — https://www.dunbarcentre.org/facilities-services/facility-rentals/
- Kitsilano — https://kitscc.com/facilities/room-rentals/
- Hillcrest — https://hillcrestcommunitycentre.com/our-facilities/room-rentals/
- Kerrisdale — https://kerrisdalecc.com/facilities-rentals/room-rentals/
- Mount Pleasant — https://mountpleasantcc.ca/room-rentals/
- West End — https://westendcc.ca/room-rentals/west-end-community-centre/
- Coal Harbour — https://westendcc.ca/room-rentals/coal-harbour-community-centre-room-rentals/
- The Beaumont Studios — https://thebeaumontstudios.com/venue-pricing/
- Centre for Digital Media — https://thecdm.ca/space-rentals and the Event Spaces Brochure PDF https://thecdm.ca/sites/default/files/2026-11/EventBrochure1_2.pdf
- Heritage Hall — https://heritagehallvancouver.ca/rent-the-hall-2/
- SFU Harbour Centre — https://www.sfu.ca/mecs/venues/vancouver/harbour-centre.html
- Communities — meetup.com pages for ethvancouver-meetup-group, btc_vancity, trunorth-ai-community-vancouver-chapter-meetup, vancouver-ai-tech-talk, vancouver-ai-machine-learning-and-computer-vision-meetup, MachineLearning, vandatascience, vancouver-data-ai-user-group, cognitive-vancouver, bitcoinvan; https://www.startupgrind.com/vancouver/
- Calendar — https://vancouver.websummit.com/, https://conference.cvca.ca/, https://aiinnovationconference.org/, https://vancouverfringe.com/artist-zone, https://bmovanmarathon.ca/info, https://www.vancouversunrun.com/
- Legal — https://www2.gov.bc.ca/gov/content/employment-business/business/liquor-regulation-licensing/liquor-licence-permits/apply-for-liquor-licence-permit/apply-for-liquor-special-event-permit/prepare-and-apply-for-a-special-event-permit and https://www.vch.ca/en/service/temporary-events-and-markets-permits
- FX — https://www.bankofcanada.ca/valet/observations/FXUSDCAD/xml and https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml
- Coordinates — https://photon.komoot.io/api/ (per-address queries in `captures/geo/summary.json`)
- Holidays — plan-event registry, edition a573c1a2 (read-only; CA, CA-BC and CA-BC:vsb rows only)
