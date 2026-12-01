# Evidence summary — Milan 2027, Run A (deep, from scratch)

Access date for every source: **2026-12-01**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no publish, no commit. Currency EUR, sources read in Italian and English.

## 1. What was produced

- `venues.raw.json` — **20 venue records**, schema 2.4, all validated in one run, all 20 with a numeric coordinate traceable to a saved Nominatim body.
- `venues.shortlist.json` — scorer output: **0 eligible / 13 shortlist_ready / 7 lead** (budget USD 5,000, attendance 50, 8-hour fallback window). Three rooms (Spazio Tertulliano, ICS Symbiosis, Villa Simonetta) are leads only because their nearest transit stop is not published; the other four leads are capacity gaps.
- `communities.raw.json` — **11 records**: 6 active, 2 intermittent, 3 dormant.
- `calendar_conflicts.json` — **7 organiser-verified 2027 rows**: 3 `related` (AI and Web3 audience events), 4 `major_other` (logistics).
- `photos.raw.json` — photo inventory for all 20 rooms: operator-published image URLs only, each HEAD-checked on 2026-12-01 (status, content type, bytes), each with a `view_kind` and a `withheld` reason where the image is a logo, a shared area or another room. **One room (Diadema Academy) reaches three verified tiles of the room itself; no other room does**, so no photo strip is claimed beyond that.
- `fx_evidence_2026-12-01.md` — ECB basis dated 2026-11-30, fetched 2026-12-01, EUR 1 = USD 1.0894, with three hand recomputations and reverse checks.
- `captures/` — **87 capture files plus `INDEX.md`**, and **8 blocked/dead-host records (including one stored 503 body)** under `captures/blocked/`; **18 geocode bodies** under `captures/geo/`. The index maps every capture to its URL and its role.
- `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.

## 2. Real yield, and why it looks like this

Milan is an **intermediated market with a large public-cultural layer**. The rooms that publish a price on their own site split into three shapes: association and school auditoriums with a printed tariff (FAST, Diadema Academy, ICS Symbiosis), theatres with a printed day band (Spazio Tertulliano), and business centres with an online rate card (Stella33, Hotel Genius). The strongest coworking-event brands publish capacity but no money (Factory Plus / ex Cariplo Factory, Impact Hub, Avanzi) or have retired the pages that carried their prices (Talent Garden Calabiana), and one of the best-known hubs — Copernico — now serves a domain-parking page.

Consequences for the brief:

- **Price is not the constraint.** The nine records with a published figure run from USD 277.80 (Zumbini 6, "from" 255 EUR/day) to USD 2,669.03 (FAST Aula Maggiore, 2,450 EUR + IVA/day) — at most 53% of the soft USD 5,000 budget. Nothing in this set is over budget on rent alone; the budget question is AV, catering and staffing.
- **Capacity is the constraint in the other direction.** Eight records seat more than twice the brief (123 to 497 seats: Aula Morandi, Aula Maggiore, Joule, ICS, Corvetto, Filodrammatici, Lattuada, EcoTeatro). They stay visible and rank low because oversize is a fit problem, not an evidence problem.
- **The 09:00-21:00 window is published by three records only**: Spazio Tertulliano (09:00-23:30, 790 EUR + IVA whole day), Hotel Genius (08:30-24:00 "giornata + serata", 750 EUR VAT included) and Campo Teatrale (10:00-24:00, price not in the served HTML). Diadema Academy and ICS both close at 18:00, which supports 09:00-17:00 and not the evening extension. The other 15 publish no hours and carry an `event_window` question.
- **Alcohol is a licence question everywhere.** Not one of the 20 pages publishes an alcohol permission for a rented room. Nine advertise some form of in-house food service; none addresses outside food delivery.
- **Transit is quoted for 17 of 20 rooms.** Each of those records carries the nearest metro/tram stop as printed on an operator page — FAST at M1 Palestro or M3 Turati/Montenapoleone (contact page), Diadema at M1 Villa San Giovanni, Campo Teatrale at MM2 Udine-Lambrate, Hotel Genius at Cadorna/Cairoli, Stella33 at Rogoredo, Factory Plus at Porta Genova, Zumbini 6 at MM2 Romolo, Avanzi at MM2 Piola, Palazzo Affari at M3 Porta Romana/M4 Repetti, Corvetto at MM3 Corvetto, Filodrammatici at M1+M3 Duomo, Lattuada at M3 Crocetta/Porta Romana, Impact Hub at M5 Cenisio, EcoTeatro at M1 Gambara/Bande Nere/M4 Tolstoj. Three rooms print no stop anywhere on their own pages — Spazio Tertulliano, ICS Symbiosis and Villa Simonetta — and carry transit as unknown with a `location` question and a declared gap.
- **Technical readiness is better than the Japanese sets.** Six records have a confirmed screen and nine confirmed Wi-Fi, and one venue — Diadema Academy — publishes an installed laser projector, a separate AV control room and a camera, which is why it leads the scoring.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 13
lead: 7
top selectable: Diadema Academy — Auditorium (score 0.8156, tier shortlist_ready)
```

Top five by score (from `venues.shortlist.json`):

```
0.8156  Diadema Academy — Auditorium                        availability_unconfirmed
0.7625  Palazzo Affari — Sala Meeting (SoGeni / Foody)      cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7375  Campo Teatrale — Sala teatrale                      cost_unknown,screen_unknown,wifi_unknown,availability_unconfirmed
0.7184  FAST Centro Congressi — Aula A                      screen_unknown,availability_unconfirmed,duration_unconfirmed
0.6981  Teatro Spazio Tertulliano — Sala                    screen_unknown,wifi_unknown,availability_unconfirmed
```

The seven leads, with the material gap that makes each non-selectable:

```
Hotel Genius Downtown — Sala Meeting   capacity 40, layouts print 30 platea
Stella33 Santa Giulia — Arena          capacity 40, below the 50 brief
Zumbini 6 — Auditorium                 capacity not published (230 mq only)
Impact Hub Milano — Sala Creative      capacity 30, below the 50 brief
Teatro Spazio Tertulliano — Sala       nearest transit not published (location question)
ICS Milan Symbiosis — Auditorium       nearest transit not published (location question)
Fondazione Milano — Villa Simonetta    nearest transit not published (location question)
```

Four of the seven are capacity leads; three are transit leads and would return to `shortlist_ready` the moment an operator page or a booking reply names the nearest stop.

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one Milan record has all four at once, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Coordinates, photos, captures and FX (verification output)

```
venue records: 20
numeric coordinates: 20/20
matched to a saved geocode response: 20/20
distinct geo bodies: 17 (+1 shared by three FAST rooms, +1 shared by two Factory Plus rooms)
```

Validator exit codes: `venue_exit=0`, `community_exit=0`, `calendar_exit=0` (all `PASS:`).

Date-commitment check across every `.md`/`.json` in `research/milan/2027` (captures excluded, and this summary excluded because it necessarily names the terms it checks): five phrases were tested — the two "date" phrases that would imply a recommendation, the "candidate" pair, and the commitment phrase — and **every one returned zero files and zero hits**:

```
date-window wording check: 5 terms tested, 0 files matched, 0 hits
scope: research/milan/2027/**/*.md and *.json, excluding captures/ and evidence_summary.md
```

`city_input.json` has `"target_date": null` and `"date_window": "2027-01-01 to 2027-12-31"`; no Saturday is named, ranked or proposed anywhere.

FX: `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`, fetched 2026-12-01, reference date **2026-11-30**, **EUR 1 = USD 1.0894**. Three hand recomputations with reverse checks are in `fx_evidence_2026-12-01.md` (840 → 915.10; 2,000 → 2,178.80; 350 → 381.29).

Photos (`photos.raw.json`):

```
rooms inventoried: 20
verified operator images kept: 17
rooms with >=1 verified operator image of the room: 10
rooms with 3 verified tiles (strip-ready): 1  (Diadema Academy — Auditorium)
rooms with 0: 10
images withheld with a recorded reason: 134
```

`view_kind` is asserted only where the operator's own alt text or filename names the room and an indoor view (`interior`); nothing is labelled `exterior` because no operator caption named an outside view. This is a keyword classification over operator captions, not a visual inspection — a human should eyeball the Diadema strip before it is rendered.

## 5. Calendar yield

Three organiser-dated 2027 events for an AI×Web3 audience, all read from the organiser's own page:

- **AI Festival 2027** — 2027-02-11..12, Superstudio Maxi, Milan (aifestival.it).
- **Milano Blockchain Week 2027** — 2027-05-20..22, Museo della Scienza e della Tecnologia, Via San Vittore 21 (milanoblockchainweek.com; "by the team behind ETHMilan").
- **AI WEEK 2027** — 2027-05-25..26, Fiera Milano Rho (aiweek.it).

One date conflict sits above these rows: the Regione Lombardia 2027 international-fair calendar (captured at `captures/regione_fiere_internazionali_2027.pdf`, row 42) lists AI WEEK at Rho on 18/05/2027-19/05/2027, while the organiser's own site prints 25-26 May 2027. The organiser date is the one carried in `calendar_conflicts.json`; the regional entry is recorded as a conflict, not overwritten.

Four logistics rows, all organiser-dated: **Wizz Air Milano Marathon 2027** on 2027-04-04; **Salone del Mobile.Milano 2027** on 2027-04-13..18 at Fiera Milano Rho; **women's fashion week** 2027-02-23..03-01 and 2027-09-21..27 (Camera Moda).

The shape: May 2027 is unusually dense — a three-day blockchain conference at a central science museum, then a 700-speaker AI conference at Rho three days later. That is the strongest single audience window in the 2027 Milan calendar and also the week with the highest hotel and venue pressure.

## 6. Community yield

Six active groups: **PyData Milano** (1,562 members, 42 and 39 attendees at its last two meetups), **Python Milano** (1,185; 51 attendees at a March 2026 AI/MCP talk), **Data Science Milan** (2,460), **Milano Chatbots Meetup** (2,337), **[Gen]AI Italy** (no public member count; met at Talent Garden Calabiana on 2026-11-18), **Crypto Milan** (14). Two intermittent: **WiMLDS Milano** (671, private group, events hidden) and **Startup Global / Startup Milano** (175, 14 attendees in January 2026). Three dormant but retained as historical audience lists: **Machine Learning Milan** (3,355, silent since 2023-02), **Big Data & AI Milano** (892, silent since 2022-11), **Algorand Milano** (104, one 2019 event).

The honest shape: **the AI/data scene is deep and the Web3 scene is event-led, not meetup-led.** Milan's crypto audience shows up at Milano Blockchain Week, not at a recurring meetup — the only active Meetup Web3 group found has 14 members. No group page publishes co-host or sponsorship language, so no record claims co-host openness.

## 7. Holiday interaction (from the store, not invented)

Source: the plan-event holiday registry edition 2026-11-28 — the **IT** public rows and the **IT:milano** school rows, read-only. 2027 has 52 Saturdays; the first is 2027-01-02 and the last is 2027-12-25.

Italian public holidays in 2027 and their weekdays:

- 2027-01-01 Capodanno — Friday
- 2027-01-06 Epifania — Wednesday
- 2027-03-29 Lunedì di Pasqua — Monday
- 2027-04-25 Liberazione — Sunday
- 2027-05-01 Festa del lavoro — **Saturday**
- 2027-06-02 Festa della Repubblica — Wednesday
- 2027-08-15 Assunzione — Sunday
- 2027-11-01 Ognissanti — Monday
- 2027-12-08 Immacolata Concezione — Wednesday
- 2027-12-25 Natale — **Saturday**
- 2027-12-26 Santo Stefano — Sunday

Milan school holidays in 2027 as held in the IT:milano layer:

- Vacanze natalizie — 2027-01-02..05 (Saturday to Tuesday), continuing the 2026-12-23..31 row
- Vacanze di carnevale — 2027-02-08..09 (Monday, Tuesday)
- Vacanze pasquali — 2027-03-25..27 (Thursday to **Saturday**), plus the single day 2027-03-30 (Tuesday, the day after Lunedì dell'Angelo)

What that means for candidate weekdays, stated without recommending any: two public holidays fall on Saturdays (2027-05-01, 2027-12-25), and two school-layer days sit on Saturdays (2027-01-02, 2027-03-27). The school coverage row ends at **2027-06-08** (last day of lessons), so the 2027 summer break is not in the store. The registry contains **no Milan civic holiday row**, so Sant'Ambrogio (7 December) is not asserted here — it is a declared gap, not a fact.

## 8. Every gap, stated

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **11 of 20 venues publish no price.** Campo Teatrale's calculator is client-side; the Palazzo Affari figure does not extract from the captured PDF; Factory Plus, Avanzi, Impact Hub, the two Fondazione Milano rooms, Corvetto, Filodrammatici, EcoTeatro and Zumbini list no rate.
3. **Talent Garden Calabiana is unrecorded.** Every event-space URL now 404s. Snippets still quote 1,500 EUR/day (Green House) and 5,500 EUR/day (HUB) — that is not evidence and is not in the bundle.
4. **Copernico is unrecorded.** copernico.it serves a parking page; its prices survive only on aggregators (Sala 102, 50 theatre, 1,220 EUR/day per Meeting Hub).
5. **Fabbrica del Vapore is unrecorded.** The Comune's spaces page returned HTTP 503 twice; no room claim is carried.
6. **PoliHub, Le Village by CA, Teatro Pime** timed out and produced no record.
7. **BASE Milano and MEET** publish no rental capacity or rate card, so neither is a record.
8. **Politecnico di Milano and Palazzo Isimbardi** are concessioned by internal procedure; no published tariff was captured, so no record.
9. **SMAU Milano 2027 is not a calendar row.** The organiser's home page prints 3-4 November 2027; the Regione Lombardia 2027 international-fair calendar (captured at `captures/regione_fiere_internazionali_2027.pdf`, row 70) prints 02/11/2027-03/11/2027. Two official sources disagree by a day, and the schema's relevance enum has no value for a general innovation fair — so it is declared here rather than forced into a row.
10. **Milano Digital Week 2027 and Codemotion Milan 2027 have no published date** and are excluded; ETHMilan says only "coming back in 2027".
11. **Alcohol** is unanswered on all 20 records; **food delivery** is unanswered on all 20.
12. **Four of 20 records cannot seat 50**: Zumbini 6 (no published seat count, recorded 0), Impact Hub Sala Creative (30), Hotel Genius (40, and only 30 in platea) and Stella33 Arena (40). They are four of the seven leads and the bundle's honest capacity gap.
13. **The Milan school layer stops at 2027-06-08**, and the registry holds no Milan civic holiday, so summer school breaks and Sant'Ambrogio are absent by omission, not by finding.
14. **Platform lanes are partly closed.** Tagvenue was opened and has no Italian inventory; Woolkye, Meeting Hub, Storefront and Kokospot were read for discovery only and produced no venue-owned evidence. Spacebase, Davinci, Office Club, Matchoffice and the Italian location directories were not opened as lanes — a declared gap.
15. **No closed venue was found.** No record in this set is marked closed or permanently shut; the separation is therefore empty, and the nearest thing to it is the parked Copernico domain noted at gap 4.
16. **Photo coverage is thin.** Only one room (Diadema Academy) has three verified operator images of the room itself; 10 rooms have at least one and 10 have none that depict the room rather than a logo, foyer or another room. `view_kind` is a keyword classification over operator captions, never a visual inspection, and no image was downloaded or copied into the repository.
17. **Nearest transit is unverified for three rooms.** Teatro Spazio Tertulliano, ICS Milan Symbiosis and Auditorium Villa Simonetta print their address but no metro, tram or station on any page captured (hire, campus, location and contact pages all checked on 2026-12-01). Each records transit as unknown, carries a `location` question, and is tiered as a lead by the scorer; a booking reply naming the stop would return it to `shortlist_ready`. The other 17 records quote a stop or tram line from an operator page.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- FAST Centro Congressi — https://fast.mi.it/centrocongressi/ and https://fast.mi.it/contatti/
- Diadema Academy — https://affitto-sala.com/portfolio/auditorium/
- Teatro Spazio Tertulliano — https://www.spaziotertulliano.it/affitto-teatro-milano.html
- Campo Teatrale — https://www.campoteatrale.it/affitto-location-teatro/
- Hotel Genius Downtown — https://www.geniushoteldowntown.com/sala-meeting/ and /contatti/
- Stella33 — https://stella33.com/ambienti/arena/ and https://stella33.com/spazi/milano-spark-business-district/
- Factory Plus — https://factoryplus.eu/gli-spazi-eventi/ (cariplofactory.it redirects here)
- Zumbini 6 (La Cordata) — https://www.lacordata.it/zumbini-6-location-eventi-affitto-milano/
- Avanzi — https://avanzi.org/coworking/
- ICS Milan Symbiosis — https://www.icsmilan.com/it/about/campus/ics-symbiosis/affitta-i-nostri-spazi
- Palazzo Affari (SoGeni) — https://sogemispa.it/assets/servizio-clienti/Disposizione%20n.13-signed.pdf and https://sogemispa.it/contatti (transit)
- Teatro Corvetto — https://teatrocorvetto.it/affitta/
- Teatro Filodrammatici — https://teatrofilodrammatici.eu/affitto-teatro-milano/ and /contatti/
- Fondazione Milano — https://fondazionemilano.eu/sedi/location-per-eventi-fondazione-milano and https://fondazionemilano.eu/auditorium-lattuada-corso-di-porta-vigentina-15-a (Lattuada transit)
- Impact Hub Milano — https://milan.impacthub.net/eventi-e-riunioni/ and https://milan.impacthub.net/contatti/ (transit)
- EcoTeatro — https://www.ecoteatro.com/affitta-il-teatro/
- Communities — https://www.meetup.com/pydata-milano/, /python-milano/, /data-science-milan/, /milano-chatbots-meetup/, /it-it/ai-milan/, /crypto-milan/, /milan-women-in-machine-learning-and-data-science/, /startup-milano/, /bigdata-ai-milano/, /machine-learning-milan/, /algorand-milano-blockchain-meetup/
- Calendar — https://www.aifestival.it/, https://milanoblockchainweek.com/, https://www.aiweek.it/, https://www.milanomarathon.it/, https://www.salonemilano.it/en/, https://www.cameramoda.it/it/, and the Regione Lombardia 2027 international-fair calendar (Allegato A, decreto n. 12526) captured as `captures/regione_fiere_internazionali_2027.pdf`
- FX — https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml
- Coordinates — https://nominatim.openstreetmap.org/search (per-venue query strings in `evidence.geo` and `captures/geo/summary.json`)
- Holidays — plan-event registry `references/school_holidays.json`, edition 2026-11-28 (read-only; IT and IT:milano rows)
