# Evidence summary — Madrid 2027, Run A (deep, from scratch)

Access date for every source: **2026-12-01**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no publish, no commit, no memory-bank edit. Currency EUR, sources read in Spanish and English.

## 1. What was produced

- `venues.raw.json` — **24 venue records from 17 operators**, schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **24 of 24 with a numeric coordinate** traceable to a saved Photon response under `captures/geo/` (23 building tier, 1 street tier).
- `venues.shortlist.json` — scorer output: **0 eligible / 13 shortlist_ready / 11 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **1 separated venue**: Google for Startups Campus Madrid, closed at the end of 2025 according to Google's own blog. Not scored, never selectable.
- `communities.raw.json` — **13 records**: 3 active, 7 intermittent, 3 dormant; **13 of 13 carry a public contact route**; none claims co-host openness.
- `calendar_conflicts.json` — **7 organiser-dated 2027 rows**: 2 `related` (Tech Show Madrid, South Summit), 5 `major_other` (FITUR, ARCOmadrid, MBFWMadrid, Madrid Marathon, MADRING F1).
- `photos.raw.json` — photo inventory for all 24 rooms: **28 verified operator images kept across 13 rooms**, 11 rooms with no image that identifies the room, each with a recorded reason.
- `fx_evidence_2026-12-01.md` — ECB basis dated 2026-12-01, EUR 1 = USD 1.0907, with sixteen hand recomputations and reverse checks.
- `captures/` — **93 directory entries at its top level including `INDEX.md`**: 85 HTML pages, 2 PDFs and their text extractions, 1 XML, **21 files under `geo/`** (19 address responses plus `summary.json` and one failed lookup), and 1 failed-render log under `blocked/`.
- `city_input.json`, `reviewed-inputs.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.

## 2. Real yield, and why it looks like this

Madrid is a **two-speed market**: coworking and business-centre rooms publish a day price, and cultural, university and brand venues split between publishing a tariff and publishing only a phone number.

- **Price is rarely the constraint.** Sixteen of 24 rooms print a figure. The priced set runs from **USD 172.33** (The Shed Sala Jasper, a 2-hour block at 158 EUR) to **USD 6,871.41** (CentroCentro Auditorio Caja de Música at 6,300 EUR), and only two records cross the soft budget: the CentroCentro 262-seat auditorium and the UC3M Rectorado Aula Magna (5,000 EUR). The cheapest genuine 50-seat days are CN Lagasca at **USD 414.47** (45 pax, 380 EUR) and CMI Sala 6 at **USD 588.98** (50 pax, 540 EUR including IVA).
- **Capacity is published more reliably than hours.** Only 11 of 24 rooms print a bookable window, and **only the three UC3M halls publish the exact preferred 09:00-21:00 interval** ("un horario comprendido entre las 9:00 y las 21:00 horas en días laborables"). CentroCentro's Gloria Fuertes and Caja de Música rooms print 08:00-22:00; CN prints 08:00-20:00 weekdays; The Shed prints 08:00-23:00 weekdays; Impact Hub prints 09:00-18:00 weekdays. The other thirteen rooms publish no hours at all.
- **Transit is the weakest field.** Six rooms name a station on their own pages — CN (Núñez de Balboa, lines 5 and 9), CMI (Puerta de Toledo, line 5), The Shed (Velázquez line 4, Príncipe de Vergara lines 2 and 9), Espacio Neutro (Ventas / El Carmen), Utopicus The Garage (Avenida de América, lines 4/6/7/9) and Utopicus Madnum (Méndez Álvaro, line 6). The other eighteen carry a location question rather than an inferred stop.
- **Technical readiness is uneven.** A screen or projector is confirmed on 12 rooms and Wi-Fi on 11. **Recording is confirmed on one room only** — UC3M's Salón de Grados in the Auditorio Padre Soler, which prints "Se puede realizar la grabación y distribución por Internet de los actos" — and likely on two more (CN's 20 EUR camera add-on and Utopicus Madnum's "retransmisiones en streaming con soporte técnico profesional").
- **Alcohol and food delivery are licence questions everywhere.** Not one of the 24 pages publishes an alcohol permission for a rented room (24/24 unknown) and not one publishes an outside-food rule (24/24 unknown). Twelve rooms advertise in-house or on-request catering.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 13
lead: 11
top selectable: CMI Higher Education — Sala 6 (score 0.7564, tier shortlist_ready)
```

Top five by score (from `venues.shortlist.json`):

```
0.7564  CMI Higher Education — Sala 6                        availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6608  Aticco Madrid — Workshop Teatro                      wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.5979  Aticco Madrid — Conference Room                      wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.5976  CentroCentro (Palacio de Cibeles) — Sala Gloria Fuertes  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.5750  Impact Hub Madrid — Sala Atenas (Alameda)            cost_unknown,screen_unknown,availability_unconfirmed,final_quote_required
```

The eleven leads, with the material gap that makes each non-selectable:

```
AIL Spaces — Auditorio / seminario            which room and seat count a 50-person booking receives (153-pax product page)
Cink Coworking — Aula 60                      capacity is a tariff band, not a named room
CN Centros de Negocios — Sala (Lagasca)       page prints 50 in its table and 45 in its body
Colegio Ágora — Sala polivalente              page prints "entre 40 o 50 personas"
Círculo de Bellas Artes — Sala María Zambrano page prints "entre 110 y 140 personas"
Espacio Neutro — Sala Blanca                  aforo 80 is a venue claim with no layout stated
Espacio Pablo VI — Ágora                      100 "en formato teatro" on a page with no plan
Matadero Madrid — El Taller                   no aforo published anywhere by Madrid Destino
The Shed Coworking — Sala Jasper              maximum 40 in auditorio, below the 50 brief
Utopicus — Auditorio Madnum                   270 seats, no tariff
Utopicus — Auditorio The Garage               130 seats, no tariff
```

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 24
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 24/24 (23 building tier, 1 street tier)
geo responses saved: 19 address queries + summary.json; 1 lookup failed and 0 records depend on it
records with a printed price: 16   unpriced: 8
records naming a transit stop on their own page: 6   unknown: 18
event-window status sourced: 11 (all 11 close at 18:00 or later; 3 print the exact 09:00-21:00 interval)
screen confirmed: 12   Wi-Fi confirmed: 11   recording confirmed_good: 1   likely_good: 2
alcohol unknown: 24/24   food-delivery unknown: 24/24
over soft budget: 2
```

Photos (`photos.raw.json`):

```
rooms inventoried: 24
verified operator images kept: 28
rooms with >=1 verified image: 13
rooms with 0: 11
```

`view_kind` is asserted only where the operator's own alt text or filename names the room, or where the image sits on the operator's dedicated page for that room; nothing is labelled from a visual inspection. The eleven rooms with no kept image are Colegio Ágora, the three CentroCentro rooms, Matadero El Taller, the four Impact Hub rooms, Círculo María Zambrano and Espacio Neutro Sala Blanca; their pages either load galleries through JavaScript or carry only facades and site chrome. A human should eyeball any strip before it is rendered.

## 5. Calendar yield

Two organiser-dated 2027 events for a related audience, each read from the organiser's own page:

- **Tech Show Madrid 2027** — 2027-10-27..28, IFEMA pavilions 7-9 (ifema.es and techshowmadrid.es print the dates, the pavilions and the 10:00-19:00 hours; the co-located halls include Big Data & AI World and Cloud & AI Infrastructure).
- **South Summit Madrid 2027** — 2027-06-02..04, Madrid (the organiser prints the dates and "una nueva sede en Madrid. La anunciaremos muy pronto", so no venue is asserted).

Five logistics rows, all organiser-dated: **FITUR 2027** 2027-01-20..24 at IFEMA; **ARCOmadrid 2027** 2027-03-03..07 at IFEMA; **Mercedes-Benz Fashion Week Madrid** 2027-03-15..18 at IFEMA; **Zurich Rock 'n' Roll Madrid Marathon** 2027-04-25 through the city; **Formula 1 Lenovo Gran Premio de España (MADRING)** 2027-09-10..12 on the IFEMA circuit.

The shape, recorded without ranking any week: January opens with FITUR's eleven pavilions; March carries three IFEMA events in a row (ARCO 3-7, MBFW 15-18) with a date conflict on MBFW recorded; April has the marathon on the 25th; June has South Summit in the first week; late October has Tech Show; September has the Grand Prix. **No date is recommended here**; which week to use is a decision for the reader.

Date-commitment check, run for this revision: every `.md`/`.json` in `research/madrid/2027` was tested, excluding `captures/` and this summary. Seventeen terms were tested — `recommend a date`, `recommended date`, `date recommendation`, `best week`, `best date`, `best time`, `most useful`, `single most`, `ideal date`, `ideal week`, `optimal date`, `preferred date`, `proposed date`, `target date`, `hold the date`, `commit to`, `works best` — across 12 files:

```
date-commitment check: 17 terms, 12 files, 1 raw match, 0 assertive matches
all raw matches: reviewed-inputs.json — "no recommended date" (a disclaimer in the notes)
scope: research/madrid/2027/**/*.md and *.json, excluding captures/ and evidence_summary.md
```

The list is lexical only: it cannot catch a sentence that steers by describing a week as advantageous without using a ranking term. Every calendar inference and this summary were therefore read by hand as well as grepped. `city_input.json` has `"target_date": null` and `"date_window": "2027-01-01 to 2027-12-31"`; no week is ranked as the best or most useful time to run the event.

## 6. Community yield

Three active groups: **PyData Madrid** (2,172 members; in-person edition 2026-09-24 at Orange Digital Center, San Bernardo 101), **Madrid AI Builders** (1,024; 65, 62 and 44 attendees on 2026-12-04, 2026-11-13 and 2026-10-30 at Level Bar Generator, San Bernardo 2) and **Mindstone Madrid AI Meetup** (990; 17 attendees at Celonis on 2026-05-26).

Seven intermittent: **Madrid AI, Machine Learning and Computer Vision Meetup** (671; cross-group sessions, partly online), **AI Performance Engineering Meetup** (2,456; every session Online, 2-4 attendees), **ODSC AI Madrid** (3,844; cross-group online sessions), **Madrid AI Developers Group** (1,854; 4-8 attendees, online venue fields), **Spain AI** (10,000+ community claim, no dated Madrid event on the captured page), **Alastria** (500+ member organisations, no dated public meetup) and **Tetuan Valley** (Startup School programmes, no dated public event).

Three dormant, kept as historical lists: **Crypto Plaza** (1,258; last listed event 2025-07-23), **CryptoMondays Madrid** (42; relaunch 2025-11-24) and **DeFi Madrid** (91; last event 2021-11-12).

The honest shape: **the AI and data scene is deep and Meetup-native; Web3 is event-led and fragmented.** The four largest groups all clear 1,800 members, but the biggest counts belong to groups whose events are online or cross-group; Madrid AI Builders is the only group with three consecutive 40+ in-person editions. Crypto Plaza has the strongest physical claim (a 120-person room at Méndez Álvaro 9, "20 eventos" a month claimed) and a Meetup page silent since July 2025. No group page publishes sponsorship or co-host language, so `cohost_open` is false on all thirteen and the strongest co-host candidates are graded on their event programmes, not on a promise.

## 7. Holiday interaction (from the registry, not invented)

Source: the plan-event holiday registry edition **b27c1aec** — the **ES** public rows, the **ES:madrid** school rows and one coverage row per scope, read-only. 2027 has 52 Saturdays; the first is 2027-01-02 and the last is 2027-12-25.

Spanish public holidays in 2027 and their weekdays, as held in the ES layer:

- 2027-01-01 Año Nuevo — Friday
- 2027-01-06 Epifanía del Señor — Wednesday
- 2027-03-26 Viernes Santo — Friday
- 2027-05-01 Fiesta del Trabajo — **Saturday**
- 2027-10-12 Fiesta Nacional de España — Tuesday
- 2027-11-01 Todos los Santos — Monday
- 2027-12-06 Día de la Constitución Española — Monday
- 2027-12-08 Inmaculada Concepción — Wednesday
- 2027-12-25 Natividad del Señor — **Saturday**

Madrid school rows held in the ES:madrid layer (coverage attested 2027-01-01..2027-06-30 only):

- Vacaciones de Navidad — 2026-12-23..2027-01-06 (Saturday 2027-01-02 falls inside)
- Días no lectivos de enero — 2027-01-07..08 (Thursday and Friday)
- Día no lectivo — 2027-02-12 (Friday)
- Día no lectivo — 2027-02-15 (Monday)
- Día no lectivo — 2027-03-19 (Friday)
- Vacaciones de Semana Santa — 2027-03-20..28 (Saturdays 2027-03-20 and 2027-03-27 fall inside)
- Día no lectivo — 2027-03-29 (Monday)

What that means for candidate weekdays, stated without recommending any: **two public holidays fall on Saturdays** (2027-05-01 and 2027-12-25), and the school layer puts **three Saturdays inside breaks** (2027-01-02, 2027-03-20, 2027-03-27). Mid-week school breaks in February and the Semana Santa block are weekday blocks and do not touch a Saturday except where the block includes one. The ES coverage row attests the full year; the ES:madrid row stops at 2027-06-30, so **Madrid school holidays in the second half of 2027 are unknown**, not absent — see gap 11. The registry carries no Madrid civic row (San Isidro, La Almudena), so no city day is asserted.

## 8. Every gap, stated

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **Eight of 24 rooms publish no price.** The four Impact Hub Madrid rooms, both Utopicus auditoriums, the Círculo de Bellas Artes room and Espacio Pablo VI Ágora are quote-only on their own sites; their cost is unknown, not zero.
3. **Eighteen of 24 rooms publish no transit stop.** Only CN, CMI, The Shed, Espacio Neutro, Utopicus The Garage and Utopicus Madnum name a station. Each of the other eighteen is a lead with a `location` question; a booking reply naming the stop would return it to `shortlist_ready`.
4. **The geocoder is not the usual one, and four street numbers are map inputs rather than operator claims.** Nominatim refused this host (HTTP 403) and Photon was used instead; 23 pins are building tier and one (Impact Hub Europa, Calle Javier Ferrero 10) is street tier. For Matadero (Plaza de Legazpi) and the three UC3M halls (Getafe and Leganés campus addresses) the street number is the campus/site address used for the coordinate lookup; the captured operator pages print the site name but not the number, and each record says so. Matadero's pin is the named complex node, not a door. No exact-venue coordinate is claimed anywhere.
5. **Only 11 event windows are evidenced, and only three publish 09:00-21:00.** Thirteen rooms publish no hours, so the preferred 12-hour hire is unsupported there and carried as a question.
6. **Alcohol and food delivery are unanswered on all 24 records.** Alcohol is an event-licence question; no record claims that a hotel bar or a restaurant licence is a permission. Food delivery from an outside caterer is equally unaddressed.
7. **Platform lanes are closed, not used.** The plan-event venue-platform registry has no active Madrid coverage; Tagvenue's Madrid URL returned 404; Peerspace Madrid returned 403. No record cites a platform listing.
8. **Sala Ágora was rejected after reading: it is not in Madrid.** The operator's own home page places it at the World Trade Center Almeda Park in Cornellà de Llobregat (Barcelona). Its three rooms and clear tariffs are excluded from the Madrid set.
9. **La Nave Madrid is not recorded.** HTTP 403 to curl and a 310-byte headless shell; Spain's biggest innovation hub has no capacity or price in this bundle.
10. **Calendar conflicts are recorded, not resolved.** South Summit's venue is "por anunciar" on the organiser page while third-party listings say La Nave; MBFWMadrid is 15-18 March per IFEMA and 17-22 March per a fashion listing. The organiser date is carried in both cases.
11. **The ES:madrid school scope stops at 2027-06-30**, so Madrid school holidays in the second half of 2027 are unknown. The ES public layer has nine 2027 rows and **no row for 15 August 2027**, a Sunday; the registry's coverage row attests the full year, so the omission is a registry gap and no date is invented. There is no Madrid civic holiday row at all.
12. **Photo coverage is thin but not empty.** 28 images across 13 rooms; 11 rooms have no image that identifies the room because their pages load galleries through JavaScript or carry only facades.
13. **Three capacity conflicts are recorded rather than resolved**: CN Lagasca (50 in its table, 45 in its body), Colegio Ágora (40-50), AIL Spaces (33-151 m² product page, 153 pax maximum, 70-person acoustic reference).
14. **One closed venue is separated.** Google for Startups Campus Madrid closed at the end of 2025 per Google's own blog; it is not scored.
15. **No aggregator evidence.** Every record cites an operator page or an organiser PDF saved in `captures/`. Discovery surfaces (Tagvenue, Peerspace, event listing sites, search snippets) never appear as a record's `source_url`.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- Aticco — https://aticco.com/espacios-eventos-madrid/ and https://aticco.com/aticco-maria-molina/
- CN Centros de Negocios — https://cncentrosdenegocios.com/business-center/alquiler-de-salas-de-reuniones/sala-de-conferencia-madrid/
- Cink — https://cinkcoworking.es/salas-formacion-madrid/
- Colegio Ágora — https://www.colegioagora.es/alquiler-de-espacios/
- CMI Higher Education — https://cmi.es/alquiler-de-espacios/
- AIL Spaces — https://www.alquiler-aulas-madrid.com/producto/espacio-auditorio-seminario/
- CentroCentro / Madrid Destino — https://www.madrid-destino.com/espacios/sala-jorge-garcia-berlanga, https://www.madrid-destino.com/espacios/sala-gloria-fuertes, https://www.centrocentro.org/centrocentro/espacios and the tariff PDF https://www.madrid-destino.com/sites/default/files/2025-07/2025%20TARIFAS%20COMERCIALES%20C.A.%20Act.%20Julio%2025.pdf
- Matadero — same tariff PDF (Matadero section, p.13)
- UC3M — https://www.uc3m.es/isec/condiciones-y-precios-de-uso-espacios-uc3m and https://www.uc3m.es/sdic/espacios/espacios-para-eventos
- The Shed — https://www.theshedcoworking.com/salas-para-eventos-madrid/
- Espacio Neutro — https://alquilerespaciosmadrid.com/tarifas/ and https://alquilerespaciosmadrid.com/sala-blanca/
- Impact Hub Madrid — https://madrid.impacthub.net/eventos-reuniones/alquiler-salas-madrid-muy-grandes, https://madrid.impacthub.net/noticia/nuevas_salas_eventos_centro_madrid/ and https://madrid.impacthub.net/servicios-precios/
- Utopicus — https://utopicus.es/auditorio-garage and https://utopicus.es/auditorio-madnum
- Círculo de Bellas Artes — https://www.circulobellasartes.com/alquiler-de-espacios/ and https://www.circulobellasartes.com/espacio/sala-maria-zambrano/
- Espacio Pablo VI — https://espaciopablovi.es/agora
- Closed venue — https://blog.google/intl/es-es/noticias-compania/la-nueva-etapa-de-google-for-startups-en-espana/
- Communities — https://www.meetup.com/pydata-madrid/, /madrid-ai-builders/, /madrid-ai-machine-learning-and-computer-vision-meetup/, /ai-performance-engineering-meetup-madrid/, /odsc-madrid-data-science/, /mindstone-madrid-ai-meetup/, /madrid-ai-developers-group/, /crypto-plaza/, /cryptomondayses/, /defi-madrid/; https://www.spain-ai.com/; https://alastria.io/; https://www.tetuanvalley.com/
- Calendar — https://www.ifema.es/madrid-tech-show, https://www.techshowmadrid.es/quienes-somos, https://www.southsummit.io/es/content/madrid, https://www.ifema.es/fitur/noticias/lanzamiento-2027, https://www.ifema.es/arco/madrid, https://www.ifema.es/mbfw-madrid, https://rocknrollmadridrun.com/informacion-general/, https://www.madring.com/notas-prensa/gran-premio-nueva-fecha
- FX — https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml
- Coordinates — https://photon.komoot.io/api/ (per-address queries in `captures/geo/summary.json`)
- Local requirements — https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229 and https://sede.comunidad.madrid/comunicaciones-declaraciones/inicio-actividad-restauracion
- Holidays — plan-event registry, edition b27c1aec (read-only; ES and ES:madrid rows)
