# Evidence summary — Rome 2027, Run A (deep, from scratch)

Access date for every source: **2026-12-01**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no memory-bank edit. Currency EUR, sources read in Italian and English.

## 1. What was produced

- `venues.raw.json` — **26 venue records from 15 operators**, schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **26 of 26 with a numeric coordinate** traceable to a saved Photon response under `captures/geo/` (9 building tier, 17 street tier).
- `venues.shortlist.json` — scorer output: **0 eligible / 24 shortlist_ready / 2 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **empty array**: no Rome venue in this run was evidenced as closed. The file exists so the absence is explicit.
- `communities.raw.json` — **12 records**: 6 active, 4 intermittent, 2 dormant; **11 of 12 carry a stored public contact route**; none claims co-host openness.
- `calendar_conflicts.json` — **2 organiser-dated 2027 rows**: 1 `related` (Rome Future Week), 1 `major_other` (Rome Marathon).
- `photos.raw.json` — photo inventory for all 26 rooms: **19 verified operator images kept across 14 rooms**, 12 rooms with no image that identifies the room, each with a recorded reason.
- `fx_evidence_2026-12-01.md` — ECB basis dated 2026-12-01, EUR 1 = USD 1.0907, with seven hand recomputations and reverse checks.
- `captures/` — 81 top-level files including `INDEX.md`: operator pages, two PDFs and their text extractions, the FX XML, the two legal pages, and **18 files under `geo/`** (17 address responses plus `summary.json`).
- `city_input.json`, `reviewed-inputs.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.

## 2. Real yield, and why it looks like this

Rome is a **quote-first market with two published-price islands**. Institutional and cultural venues publish capacity and equipment but withhold price; commercial conference centres publish price and capacity but withhold hours.

- **Price is the exception.** Seven of 26 rooms print a figure: the three Palazzo Panisperna options (1,390 / 1,890 / 2,090 EUR + IVA for an 8-hour day), the two Diadema spaces (270 EUR and 250 EUR + IVA for a day) and the two Sapienza tariff lines (Sala Santa Rita 500 EUR + IVA for 08:00-20:00 and the Aula Multimediale 1,000 EUR/g). Nineteen rooms publish no price at all. The priced set runs from **USD 272.68** (Diadema Terrazza Tiburtina) to **USD 2,279.56** (Panisperna Piano Nobile), and **no record crosses the USD 5,000 soft budget**.
- **Capacity is published more reliably than hours.** Twenty rooms print a seated capacity, five print a venue claim, one prints none. Only **three records evidence a hire window**: Sala Santa Rita prints "8.00 – 20.00 (giornaliero) € 500,00 + IVA" (closing 20:00, so 09:00-17:00 is supported and 09:00-21:00 is not), and the two Diadema spaces print weekday reception "dalle 9:00 alle 13:00 e dalle 13:30 alle 17:30" (closing 17:30, weekend by quote). **No room publishes the preferred 09:00-21:00 interval.**
- **Transit is the weakest field.** Only **five room records at three venues name a station on their own pages**: Diadema's two rooms ("di fronte all'uscita della metropolitana Pietralata (Linea B)"), Acquario Romano's two rooms ("a pochi passi dalla stazione Termini e dal metrò") and Cattolica ("scendere alla fermata 'Gemelli'"). The other 21 carry an explicit unknown rather than a stop inferred from the address.
- **Technical readiness is uneven.** Screen or projector is confirmed on **17** rooms, Wi-Fi on **9**. **Recording is confirmed on three rooms only** — the Frentani rooms print "Registrazione audio/video" and "Streaming multipiattaforma" — and likely on eight more (the Sapienza rooms price recording at 36.60 EUR/hour, the cinema rooms project by definition, Cattolica prints "video proiezione/registrazione").
- **Alcohol and food delivery are licence questions everywhere.** No captured page publishes an alcohol permission for a rented room (26/26 unknown). No page publishes an outside-food rule (26/26 unknown). Thirteen rooms advertise in-house catering or a kitchen; the bar, bistrot and campus bar are never read as permissions.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 24
lead: 2
top selectable: Centro Congressi Frentani — Sala Latini (score 0.8300, tier shortlist_ready)
```

Top five by score (from `venues.shortlist.json`):

```
0.8300  Centro Congressi Frentani — Sala Latini       cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.8300  Centro Congressi Frentani — Sala Taurini      cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7700  Centro Congressi Frentani — Sala Sabelli      capacity_40_49,cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7375  Casa del Cinema — Sala Cinecittà              cost_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7375  Casa del Cinema — Sala Fellini                cost_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
```

The two leads, and why they are leads rather than shortlist options:

```
Impact Hub Roma — Open Space            35 seated / 45 standing: below the seated brief, with a material capacity question
Sapienza — Aula Multimediale            1,000 EUR/day printed, but no capacity published anywhere: material capacity question
```

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 26
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 26/26 (9 building tier, 17 street tier)
geo responses saved: 17 address queries + summary.json
records with a printed price: 7   unpriced: 19
records naming a transit stop on their own page: 5 (3 venues)   unknown: 21
event-window status sourced: 3 (Sala Santa Rita closes 20:00; both Diadema spaces close 17:30)
screen confirmed: 17   Wi-Fi confirmed: 9   recording confirmed_good: 3   likely_good: 8
alcohol unknown: 26/26   food-delivery unknown: 26/26
over soft budget: 0
capacity basis: seated 20 / venue_claim 5 / unknown 1
communities: 12 (6 active, 4 intermittent, 2 dormant) with 11 stored contact routes
calendar rows: 2
```

Photos (`photos.raw.json`):

```
rooms inventoried: 26
verified operator images kept: 19
rooms with >=1 verified image: 14
rooms with 0: 12
```

`view_kind` is asserted only where the operator's own alt text or filename names the room, or where the image sits on the operator's page for that room; nothing is labelled from a visual inspection. The twelve rooms with no kept image are the WEGIL-rate rooms not photographed on the spazi page, the Sapienza rooms, the Palazzo delle Esposizioni rooms, the Acquario Sala Centrale, Impact Hub, Copernico, Roma Eventi and part of the Frentani/Cattolica sets; their pages either load galleries through JavaScript or carry site chrome only. A human should eyeball any strip before it is rendered.

## 5. Calendar yield

Two organiser-dated 2027 rows, each read from the organiser's own page:

- **Rome Future Week 2027** — 2027-09-20..26, Rome (the organiser prints "quinta edizione dal 20-26 settembre" and describes "eventi diffusi sull'innovazione e il futuro"; no single venue is printed). Topic/audience relevance to a Decentralized AI Day: `related`, relevance `ai`, severity `medium`.
- **Run Rome The Marathon 2027** — 2027-03-14, Rome (the organiser prints the date in the page heading and the title metadata). Logistics record: `major_other`, relevance `other`, severity `none`; the street-closure question is carried as a verification question because the page prints the route profile but not a closure map.

Two further candidates could not be taken from an organiser page and are not recorded: **Festa del Cinema di Roma 2027** (19-31 October, visible only in the organiser's social bio; romacinemafest.it returned HTTP 502 on every attempt) and **Maker Faire Rome 2027** (makerfairerome.eu returned HTTP 403 on every path). No date was invented for either.

The shape, recorded without ranking any week: March carries the marathon on the 14th; late September carries the innovation week; October is where the film festival would sit if its organiser page becomes reachable. **No date is recommended here**; which week to use is a decision for the reader.

Date-commitment check, run for this revision: every `.md`/`.json` in `research/rome/2027` was tested, excluding `captures/` and this summary. Seventeen terms were tested — `recommend a date`, `recommended date`, `date recommendation`, `best week`, `best date`, `best time`, `most useful`, `single most`, `ideal date`, `ideal week`, `optimal date`, `preferred date`, `proposed date`, `target date`, `hold the date`, `commit to`, `works best`:

```
date-commitment check: 17 terms, 12 files, 2 raw matches, 0 assertive matches
all raw matches: calendar_conflicts.json — "not a date recommendation" (a disclaimer); reviewed-inputs.json — "no recommended date" (a disclaimer)
scope: research/rome/2027/**/*.md and *.json, excluding captures/ and evidence_summary.md
```

The list is lexical only: it cannot catch a sentence that steers by describing a week as advantageous without using a ranking term. Every calendar inference and this summary were therefore read by hand as well as grepped. `city_input.json` has `"target_date": null` and `"date_window": "2027-01-01 to 2027-12-31"`; no week is ranked as the best or most useful time to run the event.

## 6. Community yield

Six active groups. **PyData Roma Capitale** (387 members; 2026-10-21 at Sourcesense with RomaJS, 2026-11-27 at Punk Roma) is the most active data chapter and already co-hosts. **Mindstone Rome AI Meetup** (107 members; 2026-09-23, 2026-10-22 and 2026-11-19 at Talent Garden Ostiense) is the most reliably in-person AI meetup. **Startup Grind Rome** runs a live chapter calendar (September investor session, December dinner). **urbe.eth** runs UrbeTalks and ETHRome (2026 edition 11-13 September at Urbe Hub). **RomaJS** meets the third Wednesday of the month with a Discord and a talk CFP. **OpenSearch Project Rome** (92 members; 2026-03-30 at Talent Garden, 2026-12-02 at Sourcesense) rotates between two host companies.

Four intermittent: **Rome AI, Machine Learning and Computer Vision Meetup** (504 members, but the recent and upcoming editions in the capture are online network webinars), **Web3Privacy Now Rome** (episodic, tied to ETHRome), **LVenture Group / LUISS EnLabs** (the hub where several groups meet, no dated event of its own) and **Roma AI Club** (25 members, one listed event).

Two dormant, kept as historical lists: **Machine Learning/Data Science Meetup** (2,394 members, last event 2022-10-03) and **Blockchain Roma** (1,039 members, last event 2025-03-22 and that one online; last in-person 2023-02-28).

The honest shape: **the AI and data scene is real and in-person but small; Web3 is concentrated in one hub; the largest audiences are dormant.** Mindstone and PyData are the only groups with three or more dated 2026 in-person editions. No group page publishes sponsorship or co-host language, so `cohost_open` is false on all twelve and the strongest co-host candidates are graded on their event programmes, not on a promise.

## 7. Holiday interaction (from the registry, not invented)

Source: the plan-event holiday registry edition **b0d07329** — the **IT** public rows and one IT coverage row, read-only. The registry has **no IT:rome (or Lazio) school scope**, so no Roman school break is asserted. 2027 has 52 Saturdays; the first is 2027-01-02 and the last is 2027-12-25.

Italian public holidays in 2027 and their weekdays, as held in the IT layer:

- 2027-01-01 Capodanno — Friday
- 2027-01-06 Epifania — Wednesday
- 2027-03-29 Lunedì di Pasqua — Monday
- 2027-04-25 Liberazione dal nazifascismo — Sunday
- 2027-05-01 Festa del lavoro — **Saturday**
- 2027-06-02 Festa della Repubblica — Wednesday
- 2027-08-15 Assunzione di Maria — Sunday
- 2027-11-01 Ognissanti — Monday
- 2027-12-08 Immacolata Concezione — Wednesday
- 2027-12-25 Natale di Gesù — **Saturday**
- 2027-12-26 Santo Stefano — Sunday

What that means for candidate weekdays, stated without recommending any: **two public holidays fall on Saturdays** (2027-05-01 and 2027-12-25) and the 26 December holiday falls on the Sunday after the second. Spring is dense — 29 March, 25 April and 1 May fall inside five weeks, with the 25 April and 1 May pair six days apart on a Sunday and a Saturday. The registry's IT coverage row attests 2027-01-01..2028-01-07, so the public layer is complete for the year. There is **no Rome civic row**: the city's patron saints (29 June, Santi Pietro e Paolo) are not in the registry, so no city day is asserted. Roman school holidays are unknown for the whole year because the scope does not exist — see gap 9.

## 8. Every gap, stated

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **Nineteen of 26 rooms publish no price.** Their cost is unknown, not zero, and each carries a `cost_unknown` question.
3. **Twenty-one of 26 rooms publish no transit stop.** Five rooms at three venues name one — the two Diadema rooms (Pietralata, Linea B), the two Acquario Romano rooms (Termini) and Cattolica (Gemelli). Each of the others is an explicit unknown; no stop is inferred from an address.
4. **Coordinates are a geocoder product, not a door.** Photon (Komoot) was used; 9 pins are building tier and 17 are street tier. Via Panisperna 207 resolved to the adjacent church block (San Lorenzo in Panisperna) and Via del Poggio Laurentino 118 to the street; both are declared map inputs. No exact-venue coordinate is claimed anywhere.
5. **Only three hire windows are evidenced, and none is 09:00-21:00.** Sala Santa Rita closes at 20:00; the Diadema rooms close at 17:30 on weekdays and quote weekends separately. The preferred 12-hour hire is unsupported on every room.
6. **Alcohol and food delivery are unanswered on all 26 records.** Alcohol is an event-licence question routed through a temporary SCIA with Roma Capitale SUAP; no record claims that a bar, bistrot or campus outlet is a permission. Outside catering is a separate per-venue question.
7. **Platform lanes are closed, not used.** The plan-event venue-platform registry has no Rome coverage; the Tagvenue and Peerspace Rome lanes returned no usable inventory; no record cites a platform listing.
8. **Talent Garden Roma and The Social Hub Roma are not recorded.** Both serve room inventories through JavaScript; curl and headless Chromium returned no room-level capacity or price.
9. **The registry has no IT:rome school scope**, so Roman school holidays are unknown for the whole year; it also has no Rome civic row (29 June), so no city day is asserted. The IT public coverage row attests 2027-01-01..2028-01-07.
10. **The calendar is thin.** Two organiser-dated rows are captured; the film festival and Maker Faire could not be read from their organisers at access (HTTP 502 and 403).
11. **One room publishes no capacity figure, and one is sold as a range.** Sapienza's Aula Multimediale prints a price and no capacity, so it sits in the lead tier with a material capacity question. Cattolica publishes a 20-330 room range, carried as 330 `venue_claim`, so it scores `shortlist_ready` (0.5375) with a `room_assignment` question asking which room a 50-person booking receives. Neither capacity is inflated to 50.
12. **Photo coverage is thin but real.** 19 images across 14 rooms; 12 rooms have no image that identifies the room because their pages load galleries through JavaScript or carry only site chrome.
13. **One community has no stored contact route.** OpenSearch Project Rome's only routes are Meetup URLs whose path contains the string "search", which the bundle rule refuses; the route exists on the page but is not stored, and the record carries a question saying so.
14. **No closed venue is evidenced.** Binario F and WeWork Rome were searched; no operator closure statement was captured, so `venues.closed.json` is an empty array rather than a guessed entry.
15. **No aggregator evidence.** Every record cites an operator page, an organiser page or an official document saved in `captures/`. Discovery surfaces never appear as a record's `source_url`.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- Palazzo Panisperna — https://www.cgroma.it/le-sale/, https://www.cgroma.it/sala/opzione-monti/, https://www.cgroma.it/sala/esclusiva-piano-nobile/
- Diadema — https://affitto-sala.com/wp-content/uploads/2026/10/Diadema-Roma-Listino-Affitto-Aule-2026-FINALE.pdf and https://diadema.academy/academy/sedi-diadema-academy/roma/
- Sala Santa Rita — https://www.comune.roma.it/web/it/scheda-servizi.page?contentId=INF1169270
- WEGIL — https://wegil.it/gli-spazi/
- Sapienza — https://www.uniroma1.it/sites/default/files/field_file_allegati/allegato_a_-_tariffario.pdf and https://spsc.web.uniroma1.it/it/centro-congressi
- MAXXI — https://www.maxxi.art/en/organizza-il-tuo-evento
- Palazzo delle Esposizioni — https://www.palazzoesposizioniroma.it/pagine/servizi-per-le-aziende and https://www.esposizioni.eu/informazioni-tecniche/auditorium
- Casa del Cinema — https://casadelcinema.it/it/struttura and https://casadelcinema.it/organizza-evento
- Acquario Romano — https://www.acquarioromano.it/eventi-acquario/
- Frentani — https://www.congressifrentani.it/portal/sale/ and the room pages (sala-taurini, sala-latini, sala-sabelli)
- Copernico — https://www.coperni.co/index.php/it/services/roma/clubhouse-barberini/sala-ludovisi
- Direzionale EUR — https://direur.it/centro-uffici/sala-barberini/
- Roma Eventi — https://www.roma-eventi.com/ita/piazza-di-spagna/sala-conferenze-roma-centro.html
- Cattolica — https://roma.unicatt.it/m/elenco-centro-congressi-europa
- Impact Hub Roma — https://rome.impacthub.net/affitto-spazi-roma/
- Communities — meetup.com pages for rome-ai-machine-learning-and-computer-vision-meetup, mindstone-rome-ai-meetup, pydata-roma-capitale, opensearch-project-rome, machine-learning-data-science-meetup, blockchain-roma, roma-ai-group; https://romajs.org/; https://startupgrind.com/rome; https://community.codemotion.com/urbe.eth; https://luma.com/kpcrvvlm; https://www.lventuregroup.com/
- Calendar — https://romefutureweek.it/, https://www.runromethemarathon.com/
- Legal — https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1999;482 and https://www.comune.roma.it/web/it/scheda-servizi.page?contentId=INF44858&pagina=3
- FX — https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml
- Coordinates — https://photon.komoot.io/api/ (per-address queries in `captures/geo/summary.json`)
- Holidays — plan-event registry, edition b0d07329 (read-only; IT rows only)
