# Evidence summary — Stockholm 2027, Run A (deep, from scratch)

Access date for every source: **2026-12-01**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no publish, no commit, no memory-bank edit. Currency SEK, sources read in Swedish and English.

## 1. What was produced

- `venues.raw.json` — **21 venue records**, schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **19 of 21 with a numeric coordinate** traceable to a saved Nominatim body (2 null: Westmanska has no street number on its page; Ulfsunda's address lookup returned no hit).
- `venues.shortlist.json` — scorer output: **0 eligible / 8 shortlist_ready / 13 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **2 separated venues**: Wenner-Gren Center (closed for renovation, reopens in 2027) and SUP46 (no physical venue since 2020). Not scored, never selectable.
- `communities.raw.json` — **13 records**: 4 active, 7 intermittent, 2 dormant; **13 of 13 carry a public contact route**; none claims co-host openness.
- `calendar_conflicts.json` — **7 organiser-dated 2027 rows**: 3 `related` (AI, data, fintech), 4 `major_other` (logistics).
- `photos.raw.json` — photo inventory for all 21 rooms: **42 HEAD-verified operator images kept across 17 rooms**, 4 rooms with no image that identifies the room, **285 images withheld with a recorded reason** (stock photography, site chrome, facades, tracking pixels, unlabelled images on venue-level pages).
- `fx_evidence_2026-12-01.md` — ECB basis dated 2026-11-30, fetched 2026-12-01, EUR 1 = USD 1.0894 and EUR 1 = SEK 11.2320, with ten recomputations and reverse checks.
- `captures/` — **161 files at its top level including `INDEX.md`** (163 directory entries once `geo/` and `blocked/` are counted; **183 files in total**), **15 coordinate bodies plus `geo/summary.json`**, and **6 dead/refused records** under `captures/blocked/`. Four headless-Chromium DOM dumps are kept for pages whose galleries curl could not read.
- `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.

## 2. Real yield, and why it looks like this

Stockholm is a **priced-by-association market**. The rooms that print a day rate on their own site are association, foundation, university and municipal conference suites — SIS, SNS, Sjöfartshuset, Stockholms universitet, ABF-huset, Nacka konferenscenter — plus four coworking or flex brands with an online rate (7A, Cecil, Convendum, Epicenter). The hotel and design-venue layer prices per person, in a package, on request.

Consequences for the brief:

- **Price is not the constraint.** The ten printed figures run from **USD 949.54** (Sjöfartshuset Skeppsbrorummet, SEK 9,790 weekend day) to **USD 3,190.97** (7A Aulan, SEK 32,900 "from") — at most **63.8%** of the soft USD 5,000 budget on rent alone. The budget question is VAT, technicians, catering and staffing.
- **Capacity fits unusually well.** Eighteen of the 21 rooms are between 40 and 120 seats; the outliers are ABF Sandlersalen (140), and two unknown-capacity leads. There is no over-supply of 300-seat halls in this set because the brief filtered them out at discovery.
- **The 09:00-21:00 window is published by two rooms only** — Sjöfartshuset Skeppsbrorummet and Strömsalongen, both **08:00-17:00**, which supports 09:00-17:00 and *not* the evening extension. Nineteen rooms publish no hours at all.
- **Transit is the weakest field in this market.** Ten rooms name a stop on their own pages (St Eriksplan, Stockholm Central, Liljeholmen, Universitetet, Östermalmstorg, Hötorget/Rådmansgatan, Centralstationen); **eleven print only an address**. Those eleven carry `location` questions and are leads for that reason alone.
- **Technical readiness is uneven.** Screen or projector is confirmed on 15 rooms, Wi-Fi on 7, and **only SNS Stor konferenssal states that recording and livestream are possible**. For a filmed community day that single sentence is the most valuable technical evidence in the bundle.
- **Alcohol is a licence question everywhere.** Not one of the 21 pages publishes an alcohol permission for a rented room (21/21 unknown); food delivery is equally unanswered (21/21 unknown). Fifteen rooms advertise in-house or on-request food service.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 8
lead: 13
top selectable: SIS Konferens — Bruhn (score 0.7166, tier shortlist_ready)
```

Top five by score (from `venues.shortlist.json`):

```
0.7166  SIS Konferens — Bruhn                        wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7166  SIS Konferens — Svartz                       wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6852  SIS Konferens — Svartz + Bruhn (combined)    wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6800  Convendum — Brahegatan 10                    cost_unknown,availability_unconfirmed,duration_unconfirmed
0.6562  SIS Konferens — Nobel                        capacity_40_49,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
```

The thirteen leads, with the material gap that makes each non-selectable:

```
Sjöfartshuset — Skeppsbrorummet     nearest stop not published (location question)
Sjöfartshuset — Strömsalongen       nearest stop not published (location question)
SNS — Stor konferenssal             nearest stop not published; 45 boardroom vs 90-100 theatre
SNS — Loungen                       nearest stop not published; standing-only capacity
Cecil Coworking — Ivar              nearest stop not published
ABF-huset — Palmesalen              nearest stop not published; no screen printed
ABF-huset — Sandlersalen            nearest stop not published; no screen printed
Nacka konferenscenter               nearest stop not published for Griffelvägen 11
Epicenter — Technium                nearest stop not published; 45 seats (40-49 band)
Impact Hub Stockholm                capacity not published
Nordic Light Hotel                  capacity not published
Ulfsunda Slott — Rikssalen          nearest stop not published; no coordinate
Westmanska Palatset — Adlersparre   street address not published; no coordinate
```

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 21
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 19/21
geo bodies saved: 14 venue hits + summary.json (1 lookup returned no hit)
records with a printed price: 10   unpriced: 11
records naming a transit stop: 10  unknown: 11
event-window status sourced: 2 (both allows_to_5, 08:00-17:00)
screen confirmed: 15   Wi-Fi confirmed: 7   recording confirmed_good: 1
alcohol unknown: 21/21   food-delivery unknown: 21/21
```

Photos (`photos.raw.json`):

```
rooms inventoried: 21
verified operator images kept: 42
rooms with >=1 verified image: 17
rooms with 0: 4
images withheld with a recorded reason: 285
```

`view_kind` is asserted only where the operator's own alt text or filename names the room, or where the image sits on the operator's dedicated page for that room; nothing is labelled from a visual inspection. Four rooms still have no kept image — SIS Nobel, Färgfabriken Lilla salen, Convendum Brahegatan 10 and Westmanska Adlersparre — because their pages carry only facades, stock photography or venue-level images. A human should eyeball any strip before it is rendered.

## 5. Calendar yield

Three organiser-dated 2027 events for a related audience, each read from the organiser's own page:

- **Techarena 2027** — 2027-02-03..04, Strawberry Arena, Stockholm (techarena.se and strawberryarena.se).
- **Stockholm Fintech Week 2027** — 2027-03-17..18; day 1 is a city-wide side-event programme, day 2 is the conference at Münchenbryggeriet (stockholmfintechweek.com).
- **Data Innovation Summit 2027** — 2027-05-18..20 (datainnovationsummit.com prints the dates; the venue is not printed on the captured page and is carried as a question).

Four logistics rows, all organiser-dated: **Stockholm Furniture Fair** 2027-02-09..12 at Stockholmsmässan, Älvsjö; **Stockholm Design Week** 2027-02-08..14 city-wide; **adidas Stockholm Marathon** 2027-05-29; **Stockholm Pride** 2027-08-02..08.

The shape, recorded without ranking any week: February carries three organiser-dated rows — Techarena in the first week, then the furniture fair and design week overlapping in the second. Stockholm Fintech Week runs 2027-03-17..18; its day 1 is a city-wide side-event programme and day 2 is the conference at Münchenbryggeriet, and it is the only row in this calendar that publishes a side-event programme. May carries Data Innovation Summit 2027 (18-20 May) and the marathon on 29 May. **No date is recommended here**; which week to use is a decision for the reader.

Date-commitment check, re-run for this revision: every `.md`/`.json` in `research/stockholm/2027` was tested, excluding `captures/` and this summary (which necessarily names the terms). Seventeen terms were tested — `recommend a date`, `recommended date`, `date recommendation`, `best week`, `best date`, `best time`, `most useful`, `single most`, `ideal date`, `ideal week`, `optimal date`, `preferred date`, `proposed date`, `target date`, `hold the date`, `commit to`, `works best` — across 11 files:

```
date-commitment check: 17 terms, 11 files, 3 raw matches, 0 assertive matches
all raw matches: calendar_conflicts.json — "not a date recommendation" (three disclaimers, lines 20, 41, 62)
scope: research/stockholm/2027/**/*.md and *.json, excluding captures/ and evidence_summary.md
```

The ranking phrases are in the term list because calendar prose can rank a week without ever using the word "recommend". The list is lexical only: it cannot catch a sentence that steers by describing a week as advantageous without using a ranking term (for example "a community day in that week draws on an audience already in town"). Every calendar inference and this summary are therefore read by hand as well as grepped, and this revision removes the two such constructions the round-2 review found (Techarena's ranking was already neutralised in round 1; the Data Innovation Summit inference and its uncited attendance figure were removed here). `city_input.json` has `"target_date": null` and `"date_window": "2027-01-01 to 2027-12-31"`; no week is ranked as the best or most useful time to run the event.

## 6. Community yield

Four active groups: **Stockholm Data Science** (2,046 members; 12 attendees on 2025-11-26 at Significs and 31 on 2026-05-06, the most recent in-person edition captured), **Swedish Bitcoin Meetups** (1,058; Stockholm Bitcoin Meetup #55 on 2026-12-03 at Sue Ellen), **AI Labs Live** (897; 35 at AWS Office on 2026-05-25, 80 at Almi in June 2025) and **Norrsken House Stockholm** (Stockholm Fixathon 2026 on 4-5 December 2026 at the house).

Seven intermittent: **AI Sthlm** (2,953 — one thin in-person 2026 session, otherwise online), **Stockholm AI-ML-Data Developers Group** (1,351 — all 2026 listings online), **Stockholm AI, ML and Computer Vision Meetup** (954 — online, 233 and 352 attendees, two dated January 2027 sessions), **Stockholm Data and AI Engineering Community** (161 — no dated event), **Stockholm AI Training by Agnar AI** (655 — all online), **Stockholm AI association** (no public member count; a members' Slack invite is the public route) and **Sting** (founder programmes, no public calendar captured).

Two dormant, kept as historical audience lists: **Knock Data Stockholm** (1,445; last event 2022-04-19) and **Stockholm Cryptocurrency Meetup** (47; last event 2018-05-10).

The honest shape: **the AI/data scene is deep and the Web3 scene is event-led.** The four largest groups are AI or data. The crypto side is one active monthly Bitcoin meetup in a bar plus a conference circuit; there is no recurring Stockholm Web3/DeFi meetup on Meetup that survived this search. No group page publishes sponsorship or co-host language, so `cohost_open` is false on all thirteen and the two strongest co-host candidates — Norrsken and the Stockholm AI association — are graded on their event programmes, not on a promise.

## 7. Holiday interaction (from the registry, not invented)

Source: the plan-event holiday registry edition 2026-11-28 — the **SE** public rows, the **SE:stockholm** school rows and one coverage row per scope, read-only. 2027 has 52 Saturdays; the first is 2027-01-02 and the last is 2027-12-25.

Swedish public holidays in 2027 and their weekdays:

- 2027-01-01 Nyårsdagen — Friday
- 2027-01-06 Trettondedag jul — Wednesday
- 2027-03-26 Långfredagen — Friday
- 2027-03-28 Påskdagen — Sunday
- 2027-03-29 Annandag påsk — Monday
- 2027-05-06 Kristi himmelsfärdsdag — Thursday
- 2027-05-16 Pingstdagen — Sunday
- 2027-06-06 Nationaldagen — Sunday
- 2027-06-26 Midsommardagen — **Saturday**
- 2027-11-06 Alla helgons dag — **Saturday**
- 2027-12-25 Juldagen — **Saturday**
- 2027-12-26 Annandag jul — Sunday

Stockholm school rows in 2027 as held in the SE:stockholm layer:

- Jullov — 2026-12-19..2027-01-10 (continues into the new year; Saturdays 2027-01-02 and 2027-01-09 fall inside)
- Sportlov — 2027-03-01..05 (Monday to Friday)
- Påsklov — 2027-03-30..04-02 (Tuesday to Friday)
- Lov vid Kristi himmelsfärds dag — 2027-05-07 (Friday)
- Sommarlov — 2027-06-12..2027-08-16 (Monday after the last school Saturday; ten Saturdays inside)
- Höstlov — 2027-11-01..05 (Monday to Friday)
- Jullov — 2027-12-22..2028-01-09 (Saturday 2027-12-25 inside)

What that means for candidate weekdays, stated without recommending any: three public holidays fall on Saturdays (2027-06-26, 2027-11-06, 2027-12-25), and the school layer puts thirteen Saturdays inside breaks (2027-01-02, 2027-01-09, the ten summer Saturdays from 06-12 to 08-14, and 2027-12-25). Mid-week school breaks (sportlov, påsklov, höstlov) are weekday blocks and do not touch a Saturday. The coverage rows attest 2027-01-01..2028-01-07 for both scopes, so the absence of a row is a finding about the registry rather than about the year — see gap 12.

## 8. Every gap, stated

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **Eleven of 21 rooms publish no price.** Convendum, Färgfabriken, ABF (two rooms), SU Bergsmannen, Nacka konferenscenter, Epicenter, Impact Hub, Nordic Light, Westmanska and Ulfsunda list capacity and equipment but no tariff, or price per person only.
3. **Eleven of 21 rooms publish no transit stop.** Sjöfartshuset (two rooms), SNS (two rooms), Cecil, ABF (two rooms), Nacka konferenscenter, Epicenter, Impact Hub and Ulfsunda print an address and no station. Each is a lead with a `location` question; a booking reply naming the stop would return it to `shortlist_ready`.
4. **Two rooms have no coordinate.** Westmanska's captured page prints the neighbourhood but no street number; the Nominatim lookup for Ulfsundavägen 1, Bromma returned no hit. Both carry `map_location_unknown`, which is informational only.
5. **Only two event windows are evidenced, and both stop at 17:00.** Nothing in this set publishes a 09:00-21:00 hire, so the preferred 12-hour day is unsupported everywhere and carried as a question.
6. **Alcohol and food delivery are unanswered on all 21 records.** Alcohol is an event-licence question and no record claims a hotel bar or a restaurant licence is a permission. Food delivery from an outside caterer is equally unaddressed.
7. **Platform lanes are closed, not used.** Venuu.se was read for discovery only and is not a registered platform, so no record cites it; Tagvenue returned 404 for Stockholm; Giggster and Space Cloud have no Stockholm coverage in the registry. Where a number exists only on venuu (Nordic Light "Coron" 52, Studio Biblom 35, Klarabiografen 78) it is a verification question or a rejection, never a record field.
8. **Kulturhuset Stadsteatern is not recorded.** The hire pages return 403 to curl; a headless-Chromium render showed the page but no room capacity or price. Klarabiografen appears only on a platform listing.
9. **Nalen, T5 Vardagsrummet and Studio Biblom Hjelte were rejected on capacity** (30, 30 and 35 theatre respectively). They are named in the discovery log so the rejection is auditable.
10. **Münchenbryggeriet, City Conference Centre and the big hotel conference floors were not recorded.** Münchenbryggeriet publishes 21 rooms from 280 m² with no room-level capacity for a 50-person layout; City Conference Centre did not answer; the hotels publish per-person packages rather than room rates.
11. **Calendar exclusions.** AWS Summit Stockholm 2027 is excluded because AWS's own page still shows the 2026 edition and the only 2027 date comes from a third-party aggregator. Two 2027 virtual talk-series dates (2027-01-14, 2027-01-21) are online and therefore not calendar rows. The Data Innovation Summit venue is not asserted because the organiser page prints the dates but not the venue.
12. **The registry carries no SE public row for 1 May 2027**, a Saturday inside the attested coverage window, and no Stockholm civic holiday row at all. Neither is filled here; both are declared gaps for the holiday card.
13. **Photo coverage is thin but not empty.** 42 images across 17 rooms; 4 rooms (SIS Nobel, Färgfabriken Lilla salen, Convendum Brahegatan 10, Westmanska Adlersparre) have no image that identifies the room, because their pages carry only facades, stock photography or venue-level images.
14. **Two venue-status conflicts are recorded, not resolved.** Wenner-Gren Center's owner says the building is complete "under the second quarter of 2027" while a directory says it opens in March 2027; Convendum's own page reports a completed company reconstruction. Neither is a research question this bundle can settle.
15. **No Google, no aggregator evidence.** Every record cites an operator page saved in `captures/`. A discovery surface (venuu, thatsup, conference aggregators) never appears as a record's `source_url`.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- SIS Konferens — https://www.sis.se/sis-konferens/ and https://www.sis.se/sis-konferens/vara-konferensrum/svartz-50-personer/
- 7A — https://7a.se/en/venues/aulan and https://7a.se/kontakt (address)
- Färgfabriken Evenemang — https://fargfabrikenevenemang.se/lokaler/ and https://fargfabrikenevenemang.se/
- Stockholms universitet — https://su.se/english/about-the-university/about-our-campus/book-conferences-and-meetings/venues-in-aula-magna
- Convendum — https://convendum.se/sv/konferens/
- Sjöfartshuset — https://sjofartshuset.se/en/spaces/skeppsbrorummet and https://sjofartshuset.se/en/spaces/stromsalongen
- SNS — https://www.sns.se/hyr-sns-konferenslokaler
- Cecil Coworking — https://cecilcoworking.se/konferens-och-moten/stockholm/ivar/ and https://cecilcoworking.se/kontakt/
- ABF-huset — https://abfstockholm.se/lokaler/palmesalen/ and https://abfstockholm.se/lokaler/sandlersalen/
- Nacka konferenscenter — https://www.nacka.se/valfard-samhallsservice/kulturhusetdieselverkstaden/boka-scen-och-lokal/nacka-aula-och-nacka-konferenscenter/nacka-konferenscenter/
- Epicenter — https://www.weareepicenter.com/sv/event/technium and https://www.weareepicenter.com/sv
- Impact Hub Stockholm — https://impacthubstockholm.com/en/
- Nordic Light Hotel — https://www.nordiclighthotel.se/
- Westmanska Palatset — https://westmanska.se/konferens/
- Ulfsunda Slott — https://ulfsundaslott.se/konferens/
- Closed venues — https://www.fabege.se/wgc and https://sup46.com/
- Communities — https://www.meetup.com/stockholm-data-science/, /machine-learning-stockholm/, /stockholm-ai-ml-data-developers-group/, /stockholm-ai-machine-learning-and-computer-vision-meetup/, /stockholm-data-and-ai-engineering-community/, /knock-data-stockholm/, /swedish-bitcoin-meetups/, /stockholm-cryptocurrency-meetup/, /ai-labs-live/, /stockholm-ai-training/; https://www.stockholm.ai/; https://norrsken.org/stockholm and https://events.norrsken.org/stockholm-fixathon-2026; https://www.sting.co/about
- Calendar — https://techarena.se/, https://strawberryarena.se/evenemang/annat/techarena-2027/, https://stockholmfintechweek.com/, https://datainnovationsummit.com/, https://www.stockholmfurniturefair.se/, https://stockholmdesignweek.com/, https://www.stockholmmarathon.se/, https://stockholmpride.org/
- FX — https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml
- Coordinates — https://nominatim.openstreetmap.org/search (per-venue queries in `captures/geo/summary.json`)
- Holidays — plan-event registry `references/school_holidays.json`, edition 2026-11-28 (read-only; SE and SE:stockholm rows)
