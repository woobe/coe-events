# Venue discovery log — Stockholm 2027

Access date **2026-12-01**. Sources read in Swedish and English. Work root `/home/joe/repo_dev/coe-events`, research only.

## Lanes opened

| Lane | Opened | Result |
|---|---|---|
| Venue-owned sites (search + direct fetch) | yes | the only lane that produced scored records |
| Venuu.se (Swedish booking platform) | yes, discovery only | used to find Stockholm rooms and cross-check names; its prices were **not** used as record evidence because venuu is not a registered platform in `references/venue_platforms.json` |
| Tagvenue | yes — `https://www.tagvenue.com/uk/conference-rooms/stockholm` returned HTTP 404 | lane closed, no Stockholm inventory at that URL |
| Giggster / Space Cloud | not applicable | registered coverage is New York and Seoul; no Stockholm coverage in the registry |
| Stockholm municipality and county fee schedules | partly | Nacka's cultural-committee fee schedule is linked from the room page but the tariff table itself was not readable in this run |
| Nominatim (coordinates) | yes | 14 of 15 address lookups returned a hit; `Ulfsundavägen 1` returned none |

## Search route (English and Swedish)

`konferenslokal Stockholm 50 personer hyra pris heldag` · `eventlokal Stockholm 50 personer konferens teknik wifi projektor pris` · `Stockholm coworking event space hire 50 people price SEK` · `hyra föreläsningssal auditorium Stockholm 50 platser universitet` · `ABF-huset Stockholm hyra lokal Sveavägen 41 konferens pris` · `Epicenter Stockholm event space hire capacity price` · `Färgfabriken Stockholm hyra lokal evenemang pris kapacitet` · `7A Posthuset konferens priser lokal aulan dagshyra` · `Dieselverkstaden Nacka hyra lokal konferens pris` · `Stockholms universitet boka konferenslokal pris Aula Magna` · `Nalen Stockholm hyra lokal pris` · `Clarion Hotel Sign konferens lokaler kapacitet pris` · `Wenner-Gren Center konferens lokaler pris` · plus direct fetches of operator pages listed in `captures/INDEX.md`.

## Candidate funnel

**Accepted as a scored record (21 rooms).** SIS Konferens Svartz, Bruhn, Svartz+Bruhn and Nobel (four rooms, one venue); 7A Posthuset Aulan; Färgfabriken Lilla salen; Stockholms universitet Aula Magna Bergsmannen; Convendum Brahegatan 10; Sjöfartshuset Skeppsbrorummet and Strömsalongen; SNS Stor konferenssal and Loungen; Cecil Coworking Ivar; ABF-huset Palmesalen and Sandlersalen; Nacka konferenscenter; Epicenter Technium; Impact Hub Stockholm; Nordic Light Hotel conference floor; Westmanska Palatset Adlersparre; Ulfsunda Slott Rikssalen.

**Rejected, with the reason (nothing here is silently dropped).**

- **Nalen** — the conference rooms are 12–32 m² and print "Biosittning: upp till 30 personer"; below the 40-seat floor, so no record.
- **T5 Vardagsrummet** (Tomtebogatan 5) — 30 theatre / 25 seated; only the platform listing carries the capacity and price, so no record.
- **Studio Biblom Hjelte** — 35 seated / 70 standing, platform-only evidence; no record.
- **Münchenbryggeriet** — 21 rooms from 280 m² upward, no room-level capacity for a 50-person layout and no tariff; cited only as the Stockholm Fintech Week venue.
- **Kulturhuset Stadsteatern** — the hire pages return HTTP 403 to `curl`; a headless-Chromium dump of `/sv/hyra-lokal` rendered the page without room capacities or prices. No record. Klarabiografen (78 seats) appears only on a platform listing.
- **City Conference Centre** — `cityconferencecentre.se` returned no response in this run (connection failure), so no record; declared gap. Stockholm Waterfront was not opened as a lane.
- **Ersta konferens, Skogshem & Wijk, Hotel Kung Carl, Stallmästaregården** — host connection failures or 404 on the captured paths; no record.
- **KTH lecture halls** — `kth.se/places` is JavaScript-only and the room page used here returned 404; KTH's booking rules are internal-first, so no record.
- **Uppsala/Arlanda conference hotels and Lidingö venues** — outside the Stockholm metro core; not opened.
- **Wenner-Gren Center** — temporarily closed for renovation, reopens in 2027; separated into `venues.closed.json`, not scored.
- **SUP46** — ceased coworking in 2020, no physical venue; separated into `venues.closed.json`.

## What the market looks like

Stockholm's priced inventory is concentrated in association, foundation, university and municipal conference suites (SIS, SNS, Sjöfartshuset, SU, ABF, Nacka) plus coworking-brand rooms (7A, Cecil, Convendum, Epicenter, Impact Hub). Hotels publish per-person conference packages rather than room rates, and the design-led venues publish neither. That is why 11 of 21 records carry `cost_basis: unknown` with a confirm-cost question rather than a guessed figure.

Two structural limits show up in the data, not in the prose: **capacity is printed far more often than transit** (10 of 21 rooms name a stop on their own pages), and **almost nothing prints bookable hours** (2 of 21, both Sjöfartshuset, and both close at 17:00). Both limits are the reason the shortlist split is 8/13 rather than higher.
