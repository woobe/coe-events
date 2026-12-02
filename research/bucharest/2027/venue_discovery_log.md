# Venue discovery log — Bucharest 2027

Access date: 2026-12-02. Search ran in Romanian and English. No date was selected or proposed.

## Platform first pass

`venue_platform_instructions.py --registry references/venue_platforms.json --cities references/cities.json --city bucharest-ro` returned: **"No active platform coverage in registry; standard web discovery used."** No bookable marketplace in the installed registry covers Bucharest, so the platform budget became ordinary evidence-bound discovery.

## Discovery sources used (never as evidence)

Directories and brokers were used only to find room names and then discarded: `sali-conferinte.ro`, `ameveniment.ro`, `unevent.ro`, `ouido.ro`, `easyhotelrfp.com`, `brandevents.ro`, `hometalks.ro`, `findmeetingrooms.com`, `book.workin.space`, `hirespace.com`, `spacefly.ai`, `getcroissant.com`, `pluria.co`, `cvent.com`, `successfulmeetings.com`. Every record in `venues.raw.json` is built from the operator's own page or, where noted, from a mayoralty-approved tariff annex on a public council portal.

## Lanes that produced records

- Centru Civic / Unirii: ARCUB Hanul Gabroveni (Sala Mare, Sala Studio, Sala Atelier), Commons Unirii (The Studio, The Lounge), Impact Hub Bucharest, Nod Makerspace (event hall, Sala Inventikus), Timpuri Noi Square — The Venue.
- Calea Victoriei / Piața Romană: Education Point (Sala E, Sala F), Commons Romana — The Town Hall, Urban Hub — Events Hub, Grand Hotel Continental — Sala Grigorescu.
- Dorobanți / Aviatorilor: Capital Plaza (Sala Ion Mincu, Sala Mihail Kogălniceanu), Complex Herăstrău — Sala Gaudeamus.
- Floreasca / Barbu Văcărescu: Courtyard by Marriott Bucharest Floreasca — Sala Beta, Hotel Caro — conference rooms, Spaces Barbu Văcărescu.
- Cotroceni / Palatul Parlamentului: V7 Startup Studio Opera, Hotel AMBIANCE — conference room.

## Lanes attempted and blocked or excluded

- **One Hub Events (onehubevents.ro)** — the domain returned NXDOMAIN at access; a search snippet described a 50-seat room at 2,450 lei for a 09:00–21:00 full day, but no saved response exists. Not a record.
- **Palace of the Parliament / CIC (cic.cdep.ro)** — the official site failed TLS from the curation host (certificate chain). A Digi24 report describes about 5,000 EUR/day for Sala Unirii and 10 rentable rooms, but no per-room capacity or tariff page was captured. Not a record; declared as a gap.
- **Sheraton Bucharest, Crowne Plaza, Radisson Blu, Goethe-Institut, CCIR Business Center, Hotel Phoenicia, Pullman** — the event pages returned HTTP 403 or 404 to the curation host. No capacity or rate enters a record from those attempts; the failed bodies are in `captures/`.
- **Mindspace Victoriei** — the operator page prints neither a room headcount nor a rate; only a building address and a "book by the hour" line. Not a record.
- **Spaces Barbu Văcărescu** — kept as a lead because the address is in the cluster, but the page body served a JavaScript shell and no room data is in the saved response.
- **aSpace Floreasca / aSpace Aviatiei** — the published rooms are 8–20 seats, below the 50-person brief. Not records.
- **Activone** — the largest room prints 30 people; below the brief. Not a record.
- **Traininguri.ro (Sala Richard Bandler)** — 57 m², 33 theatre, below the brief. Not a record.
- **Cursuri Premium** — largest room prints 30 people; below the brief. Not a record.
- **Bittnet One Cotroceni Park** — six training rooms of 20–28 seats and a combined 100; no single 50-seat room and no printed rate. Not a record.
- **FABER Hala I** — 270 m² and a printed 785 lei/week, but the venue is in Timișoara, not Bucharest. Discarded after the address check.
- **Flow Hub (Str. Izbiceni 117–119)** — a priced 50+ event space at 1,500–2,500 RON/half-day, but the address is in Dămăroaia, outside the five clusters. Excluded and declared.
- **Halele Carol / Expirat** — the homepage served a JavaScript shell with no room, capacity or rental data. Not a record.
- **MyContinental (Calea Griviței 143B)** — Sala Berlioz prints 50 people but the hotel is at Gara de Nord, outside the five clusters. Excluded.
- **Union Plaza Hotel (Bulevardul Unirii 47C)** — three rooms with a 15–140 range printed, but no per-room headcount or rate. Not a record.
- **Hotel CH Bucharest (Bulevardul Mircea Vodă 21)** — a 58 m² room described as about 50 guests on the hotel's social post and a Cvent listing, but the operator conference page prints no headcount and no rate. Not a record.

## Coordinate handling

Each address was geocoded once against Nominatim with `format=jsonv2&limit=5&addressdetails=1&countrycodes=ro`, and the raw response saved to `captures/geo/<slug>.json`. All 22 records carry a point from a saved response. Ten are street-level responses (no house-number node in the saved body), four are address-level responses that name a neighbouring POI at the same street number, and eight are building-level. No coordinate was copied from a directory or guessed from a neighbouring building. The Commons Romana point comes from a structured re-query saved as `geo/commons_romana_structured.json`, because the free-text query returned a kindergarten at the same number first.
