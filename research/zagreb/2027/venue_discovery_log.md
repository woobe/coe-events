# Venue discovery log — Zagreb 2027

- 25 rooms in `venues.raw.json` across four requested clusters: Donji grad 6, Gornji grad–Medveščak 7, Novi Zagreb 6, Trešnjevka 6.
- Cluster grouping note: Trešnjevka includes four adjacent Trnje (Kanal / Veslačko naselje) rooms; each `evidence.district` prints the official City of Zagreb district from the saved geocoder response.
- Priced rooms: 22; unpriced leads: 3. Printed units: 8 day, 1 event, 9 hour, 4 package.
- Coordinate provenance: 25 sourced rooms backed by 14 distinct saved Nominatim responses in `captures/geo/`; 0 unsourced rooms (0).
- Excluded lead (no invented capacity): Paviljon 15 – Kongresni centar Zagrebačkog velesajma (`captures/venue_cev_paviljon15.html`) prints "Guest capacity Not yet confirmed. Ask the venue about your room layout.", "Opening hours Contact the venue to confirm event hours." and "Its accessibility attributes include a wheelchair-accessible entrance and a wheelchair-accessible car park.", with no price.
- Excluded/closed: 1 record in `venues.closed.json` (Sudski tumači EuroCon Zagreb, liquidation / not operating since March 2016, `captures/venue_eurocon_closed.html`).
- Blocked/JS-shell captures not counted as evidence: Regus Zagreb (848 bytes), Spaces Zagreb (1,163 bytes), BIRD Incubator rent-space (0 bytes, HTTP/2 error), Game Changer Zagreb 6.0 (0 bytes, HTTP/2 error).
- VAT disclosure: HOK price list dated 2023-04-05 and Impact Hub events page both print prices excluding VAT (+25%); ZICER 2026/12 price list prints "Sve cijene u EUR · PDV uključen". HUB385 EUR 44.40/h is a "from" rate with 26% anniversary discount valid to 2027-02-28, excl. VAT, min 2 hours.
- Sourced access windows: 14 rooms (`allows_to_6`), 11 `unknown`, 0 `cannot_to_5`; `opening_hours` populated on 15 records and `closing_time` on 11. BIZkoshnica venue-wide "Events 8 – 22h", ZICER "16:00-8:00h" evening rate band and NET CITY 24h-with-caveat hours are quoted whole in their records.
- Fetch ledger: 139 rows including two successful HTTP 200 rows for `community_croai_clubs.html` (110,325 bytes) and `community_croai_events.html` (101,093 bytes) matching the saved captures; the earlier HTTP/2 failure rows remain as audit trail.
