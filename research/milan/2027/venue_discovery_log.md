# Venue discovery log — Milan 2027 (accessed 2026-12-01)

Research only: no store, no page, no publish, no git. Every figure in `venues.raw.json` was read from a live venue-owned page saved under `captures/`; platform and marketplace pages below were used for discovery only, never as evidence.

## Search passes

1. Italian price-led queries: `Milano affitto sala eventi 50 persone tariffa oraria conferenze`; `"affitto" sala conferenze Milano "50 posti" tariffa giornaliera euro IVA`; `auditorium Milano affitto tariffa oraria capienza 60 posti eventi tech`; `affitto sala teatro Milano tariffa giornaliera prezzi IVA esclusa convegni`.
2. English price-led queries: `Milano event space rental 50 people price per day coworking conference room`.
3. Brand queries: `Talent Garden Milano Calabiana event space rental price`; `Copernico Milano sale eventi capienza prezzo`; `BASE Milano via Bergognone affitto spazi eventi capienza`; `Fabbrica del Vapore Milano affitto spazi tariffario sale eventi`; `WeWork Milano event space sala eventi capienza prezzo`; `Politecnico di Milano affitto aule convegni tariffario esterni`.
4. Civic/cultural queries: `Società Umanitaria Milano affitto sale convegni tariffa`; `Fondazione Feltrinelli Milano affitto spazi auditorium tariffa`; `Palazzo Isimbardi Città Metropolitana Milano affitto sale tariffario`.

## District sweep

- **Porta Romana / Calabiana** — Talent Garden Calabiana (dead), ICS Symbiosis Ortles, Fondazione Milano Lattuada.
- **Tortona / Ex Ansaldo / Bergognone** — Factory Plus (Sala Arena, Sala Joule), BASE Milano, Superstudio Più area (no venue-owned capture).
- **Isola / Porta Nuova / Maggiolina** — Copernico Isola and Centrale (domain parked), Hotel Genius Downtown (Porlezza), Impact Hub Milano (Aosta).
- **Città Studi / Casoretto / Piola** — Campo Teatrale (Casoretto), Avanzi (Ampère), Politecnico perimeter (no published rate).
- **Centro / Brera / Cinque Vie** — FAST (Piazzale Morandi), Teatro Filodrammatici (Piazza Ferrari), Palazzo Affari (Lombroso, east edge).
- **Città Studi east / Lambrate / Villa San Giovanni** — Diadema Academy (Bolama), Teatro Spazio Tertulliano.
- **Sud / Vigentina / Corvetto / Rogoredo** — Fondazione Milano (Porta Vigentina), Teatro Corvetto, Stella33 Santa Giulia (Russolo), Zumbini 6 (Barona edge), EcoTeatro (Fezzan).
- **Nord-ovest / MIND / Rho** — Stella33 The Hive at MIND (room-level capacity not published), Fiera Milano Rho (no hall-level rate card).

## Platform lanes (each opened, counted, disposition recorded)

- **Tagvenue** — https://www.tagvenue.com/it/affitto-sala/milano → HTTP 404; the site offers Australia, Canada, Ireland, Singapore, UK, USA only. **No Italian inventory.** Disposition: closed, zero candidates.
- **Woolkye** — https://woolkye.com/sala-conferenze/milano → 30 sale conferenze in 15 strutture, "da 22 €/ora", most rooms 20-70 seats, 5 rooms at exactly 40. Search-result inventory only; none of its venue pages were venue-owned price pages, so no record was written from it. Disposition: discovery only; names noted (CiaoMi, Work&Co, Collabo Milano, AcademyClass).
- **Meeting Hub** — https://meeting-hub.net/sale/milano → "96 sale meeting e location per eventi a Milano: prezzi da 20 €", including Copernico Isola Sala 102 at €1,220/day. Aggregator; not venue-owned. Disposition: discovery only (it explains why Copernico appears nowhere in the record set).
- **Storefront** — https://www.thestorefront.com/search/milan/meeting → "4 to 40" people, "prices on request" for the 80-seat auditorium it lists. Disposition: discovery only.
- **Kokospot** — https://kokospot.com/offices → marketplace; Sala Corsi 60 platea, €-less. Disposition: discovery only.
- **Spacebase / Davinci / Office Club / Matchoffice / locationmilano.it / area.events / festeaziendalimilano.it** — listed in search results; not opened as evidence lanes because every candidate they name was chased to its venue-owned page or dropped. This is a declared gap, not a closed lane.

## Venue-owned pages that produced records

| Venue | Page | Price printed |
|---|---|---|
| FAST Aula A / Morandi / Maggiore | fast.mi.it/centrocongressi | €840 / €1,500 / €2,450 + IVA day |
| Diadema Academy Auditorium | affitto-sala.com/portfolio/auditorium | €790 + IVA day, €620 half |
| Teatro Spazio Tertulliano | spaziotertulliano.it/affitto-teatro-milano.html | €790 whole day (09:00-23:30) + IVA |
| Campo Teatrale | campoteatrale.it/affitto-location-teatro | no figure in served HTML (JS calculator) |
| Hotel Genius Downtown | geniushoteldowntown.com/sala-meeting | €650 day VAT incl., €750 to 24:00 |
| Stella33 Santa Giulia Arena | stella33.com/ambienti/arena | €350 day, €300 half, €80/h |
| Factory Plus Arena / Joule | factoryplus.eu/gli-spazi-eventi | none |
| Zumbini 6 Auditorium | lacordata.it/zumbini-6-location-eventi-affitto-milano | from €255 day |
| Avanzi Coworking | avanzi.org/coworking | none |
| ICS Milan Symbiosis | icsmilan.com/.../affitta-i-nostri-spazi | €2,000 Sat whole day + IVA |
| Palazzo Affari Sala Meeting | sogemispa.it ... Disposizione n.13 (PDF) | amount glyphs do not extract; recorded as unknown |
| Teatro Corvetto | teatrocorvetto.it/affitta | none |
| Teatro Filodrammatici | teatrofilodrammatici.eu/affitto-teatro-milano | none |
| Fondazione Milano Lattuada | fondazionemilano.eu/sedi/location-per-eventi | none (Deliberazione 939/2024 named) |
| Fondazione Milano Villa Simonetta | same page | none |
| Impact Hub Milano Sala Creative | milan.impacthub.net/eventi-e-riunioni | none |
| EcoTeatro | ecoteatro.com/affitta-il-teatro | none |

## Venues investigated and deliberately not recorded

- **Talent Garden Calabiana** — every event-space URL 404s; snippets still quote €1,500/day (Green House) and €5,500/day (HUB). Dead pages are not evidence.
- **Copernico Isola / Centrale** — copernico.it serves a domain-parking page; prices survive only on aggregators.
- **BASE Milano** — no published room rates; the site is a cultural programme, not a rate card.
- **MEET Digital Culture Center** — no rental capacity or price published.
- **Fabbrica del Vapore** — spaces page returns HTTP 503 twice; no record.
- **Politecnico di Milano** — "Richiesta spazi" procedure with no published tariff; not a bookable commercial room.
- **Palazzo Isimbardi (Città Metropolitana)** — sale di rappresentanza are concessioned by decree; the 2026 tariff decree is an attachment not captured, so no price and no room capacity.
- **PoliHub, Le Village by CA, Teatro Pime** — hosts timed out.
- **Spazio Pin, PACTA, Kokospot rooms** — capacity/price live in booking widgets or are absent; not recorded.
- **Superstudio Più, Palazzo del Ghiaccio, Nhow, MiCo** — large-format or hotel venues whose pages publish inquiry-only terms; none produced a 50-seat price. Not opened to a captured rate card.

## Transit look-up (added in the round-1 rework)

Nearest stop was pressed on every operator's own pages rather than inferred from the address: congress and contact pages for FAST, Diadema, Campo Teatrale, Genius, Stella33, Factory Plus, Zumbini 6, Avanzi, Palazzo Affari (SoGeni contatti), Corvetto, Filodrammatici, Impact Hub (contatti), EcoTeatro, plus the venue's own "Come arrivare" block for Auditorium Lattuada. Seventeen of twenty records now quote a stop, tram line or station printed by the operator.

Three operators print the address and nothing else, and their other pages were opened to confirm it: **Teatro Spazio Tertulliano** (hire page, /contatti/, /dove-siamo/), **ICS Milan Symbiosis** (hire page, campus page) and **Auditorium Villa Simonetta** (Foundation location page, Foundation contact page, sitemap). For those three, transit is recorded as unknown with a `location` question and declared in gap 17; the scorer tiers them as leads because `location` is a material question kind.
