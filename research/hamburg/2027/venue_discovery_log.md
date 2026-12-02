# Venue discovery log — Hamburg 2027

Access date: **2026-12-02**. Every claim in `venues.raw.json` traces to a file in `captures/`; this log records how the candidate set was assembled and what was rejected.

## Method

1. German-language discovery searches per cluster: Tagungsraum and Eventraum queries for Altstadt/Neustadt, HafenCity/Speicherstadt, St. Pauli/Altona, Eimsbüttel/Eppendorf and Barmbek/City Nord.
2. Operator page first for every candidate (room table, capacity, price list, catering and AV statements). Where the operator page prints a price list as a PDF, the PDF was saved and text-extracted rather than quoted from a search snippet.
3. Capture-as-you-go: response body plus a local text extraction into `captures/`, URL mapped in `captures/INDEX.md`.
4. Geocode every printed address with Nominatim; save each response under `captures/geo/` and derive the precision tier from the response.
5. Score with `score_venues.py --budget-usd 5000 --target-attendance 50 --event-date 2026-12-02`.

## Lanes opened

- Chamber and campus operators: Treffpunkt Handwerkskammer Hamburg (14-room price table), HSBA Campus75 (7-room price table).
- Museums and cultural venues: Museum für Kunst und Gewerbe (`/mieten`), Altonaer Museum (SHMH `Vermietung`), Internationales Maritimes Museum (`/event/`), Kampnagel, Zeise Kinos, W3 Altona.
- Speicherstadt and HafenCity: Dialoghaus Hamburg, ElbFaire, NORD EVENT Speicherstadt Loft, 25hours HafenCity, Ameron Speicherstadt.
- Hotels: Hotel Hafen Hamburg, Empire Riverside, Gastwerk.
- Seminar and coworking operators: Seminarraum in Hamburg (SiH, City Nord), Universal Rooms (Mühlenkamp and Hohe Bleichen), betahaus, Mindspace, MindRoom.
- Civic and neighbourhood venues: Kulturhaus Eppendorf / Kunstklinik, Zinnschmelze Barmbek, Halle 424, Nochtspeicher, Werkstatt 3, Frappant.

## Dispositions

- **30 live rooms kept** across five clusters: Altstadt/Neustadt ten, HafenCity/Speicherstadt seven, St. Pauli/Altona seven, Eimsbüttel/Eppendorf two, Barmbek/City Nord four.
- **0 closed venues**: no captured page announced a closure, so `venues.closed.json` is empty.
- **Excluded after capture**:
  - Kampnagel — the hire page names five rooms available in the first construction phase (November 2026 to mid-June 2028): Halle k6, Foyer k6, »Links vorbei«, KX (80 seats) and 6a (80 seats). Capacities and prices are on request and the page prints no price or room-level hire rate, so it is not carried as a scored record.
  - 25hours HafenCity — the `/meetings` response is the global "The Circle" page with other cities' rooms; no Hamburg room table was captured.
  - NORD EVENT Speicherstadt Loft — prints 20 to 250 guests for the whole loft but no per-room capacity or price.
  - Halle 424 — a concert hall programme page; no hire page with capacity or price.
  - Nochtspeicher — a concert programme page; no hire page.
  - Universal Rooms Mühlenkamp — Winterhude, outside the practical clusters, and the largest printed layout is 70 people across the whole floor.
  - betahaus — the captured site now lists Berlin premises only.
  - Mindspace Hamburg — a coworking page with no event-room table.
  - MindRoom Speicherstadt — the domain did not answer from the curation host.
  - Museum der Arbeit — the `/vermietung` path did not answer.
  - Kulturhaus Eppendorf — the domain did not answer; the operating Kunstklinik page was captured instead.

## Price evidence

Seventeen records carry a printed day price: four HWK rooms (390 to 800 EUR gross), four HSBA rooms
(1,000 to 2,930 EUR net), two MKG rooms (3,000 and 3,500 EUR), the W3 Saal (395 EUR net), two
Kunstklinik rooms (200 and 500 EUR inclusive), two Zinnschmelze rooms (280 and 850 EUR net), and two
SiH rooms (256 EUR net each). Thirteen records print no usable price (Dialoghaus twice, ElbFaire
three times, Maritimes Museum twice, Hotel Hafen Hamburg three times, Altonaer Museum twice and Zeise
once) and carry `cost_unknown` questions.

Hotel Hafen Hamburg prints per-person conference packages (63 and 76 EUR) but states that room hire is
not included; no package price is stored as a room price. Zeise prints a 240 EUR screening price for
up to 20 people, which is not a 50-person day rate and is recorded as context, not as cost.

## Failed lanes

- HTTP 404: MKG `/veranstaltungsraeume` and `/museum/raeume-mieten`, Imm-hamburg `/eventlocation/` and `/raeume-mieten/`, betahaus `/hamburg/`, Zeise `/wegbeschreibung-parken`, nextMedia `/kontakt/`, Hamburg Startups `/kontakt/`.
- No response (DNS or connection): Gastwerk, Ameron Speicherstadt, Kulturhaus Eppendorf, Altonaer Museum's own domain.
- Parked domain: frappant.de.
- JavaScript-only shells with no room data: 25hours `/meetings` (global page), Mindspace.
