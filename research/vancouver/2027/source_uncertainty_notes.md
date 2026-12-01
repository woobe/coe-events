# Source uncertainty notes — Vancouver 2027

Access date 2026-12-01. These notes describe evidence limits; they do not upgrade any limit into a fact.

## Currency

- The Bank of Canada Valet series is a **daily average** USD/CAD rate. The latest observation at access was 2026-11-30 (1.4275); the 2026-12-01 observation had not yet been published.
- The ECB 2026-12-01 file implies USD/CAD 1.4257 from its EUR legs, 0.13% below the Bank of Canada figure. Both files are saved; the Bank of Canada rate is used for every USD conversion.
- Venue pages print GST and tax inconsistently ("plus GST", "+TAX", or unstated). No tax is added; each record says what the page prints and asks for the all-in total.

## Coordinates

- Nominatim was not used for Vancouver; Photon (Komoot) was used directly and all 14 responses are saved under `captures/geo/` with `summary.json`.
- Photon prioritises points of interest over address points. Several responses name a different business at the same address: "Axe Capoeira Kerrisdale" and "Axe Capoeira Strathcona", "Internet Archive Canada" at 330 West Pender, "SBGC Clothing" at 316 West 5th Avenue, "Memorial West Park" at 4747 Dunbar, "Kitsilano War Memorial Community Centre" at 2690 Larch. In each case the housenumber and street match the operator's printed address, so the coordinate is the **building address**, not a door and not the named tenant.
- Mount Pleasant's "1 Kingsway" returned a street feature with no house number; that record is street-tier.
- No coordinate is claimed at exact-venue precision.

## Capacity

- West End Community Centre states "All room capacities are based on standing room only of total area", so its two records carry `capacity_basis: standing` and a room-assignment question about a seated layout.
- Beaumont's Main Hall seats 130 but the record prices the 31-60 workshop tier; the capacity carried is the hall's 130, with the tier and layout in the question.
- Heritage Hall prints a 200-person maximum for the whole ballroom; the record carries 200 `venue_claim` and a room-assignment question about a 50-person layout.
- CDM's Atrium prints "60 people comfortably - 75 MAX" with no seated count; the record carries 60 `venue_claim`.
- Mount Pleasant's Multipurpose Room 2 prints a split-level room ("Main Floor: – Area (sq ft) 2nd Floor: 1350 2nd Floor Capacity: 50") and a maximum of 50; the record carries 50.

## Rate evidence

- Hourly rates are materialised at 8 hours (09:00-17:00). The venues publish no 8-hour package, so the USD day figures are conversions of a printed hourly rate, not quotes; each record's `rate_estimate_note` states the multiplication.
- The CDM brochure's Atrium rate block prints several figures without a legible row mapping; no Atrium price is asserted.
- SFU's current venue page prints no room rate; older per-room pages that search indexes still quote with rates return HTTP 404, so no SFU price is asserted from an index snippet.
- Heritage Hall's Saturday block (09:00-midnight, CAD 3,440 March-December) is the only printed Saturday price; a shorter Saturday hire is not priced on the page.

## Hours and hire windows

- Community-centre "hours of operation" are programme hours, not necessarily rental hours. Hillcrest, West End, Kerrisdale and Dunbar all price after-hours staffing, so a building close time is not a hard rental stop; each record states the printed hours and asks for the bookable window.
- Only Kerrisdale, Coal Harbour and Heritage Hall print a window that reaches 18:00; Dunbar's weekend close (16:00) is the only printed window that rules out a 17:00 finish.

## Food and liquor

- The BC LCRB page states the Special Event Permit route, fee and certification; it does not say who holds the permit for a hired room.
- The VCH page states that temporary food premises at special events require approval and that home-prepared food is not allowed; it does not set a rule for an outside caterer or delivery into a hired room.
- Venue pages that print "alcohol may be served with a valid licence/permit" are recorded as a route, never as a permission held by the venue.
- Hillcrest prints that alcohol is not permitted "during centre operating hours"; after-hours service is not addressed and stays unknown.
- No page in the bundle publishes a yes/no food-delivery permission for a hired room; Heritage Hall adds only that deliveries are the renter's responsibility. Delivery permission therefore stays unknown on all 27 records.

## Access behaviour

- Several operator pages respond only to a browser user agent, and some still block: `vancouver.ca` (Cloudflare 403 to curl, headless Chromium crashed), `vpl.ca` (403), `robsonsquare.ubc.ca` (JavaScript browser verification). These are declared as gaps, not filled from search snippets.
- Meetup serves server-rendered content for known groups but returns a "Group not found" shell for unknown slugs; the dead lookups are saved so a reviewer can see which slugs were tried.

## Calendar

- All six calendar rows come from the organiser's own page. Invest Canada '27 prints city and dates but no building; the record says so.
- nwHacks 2027 (16-17 January, UBC Life Sciences Institute) is organiser-dated but was deliberately not recorded as a calendar row (student hackathon, neither a topic match nor a city-logistics event); the check is noted in `evidence_summary.md`.
- No 2027 date is invented for events whose organiser page still shows the current year (Jazz Festival, Startup Week, Pride, Auto Show).

## Holidays

- Registry edition a573c1a2 is read-only; no holiday date is taken from any other source.
- The CA national coverage rows cover 2027-01-01..2027-10-10 and 2027-10-12..2028-01-07. 2027-10-11 is covered by the CA-BC Thanksgiving row, not by the national layer.
- The CA-BC:vsb summer coverage row (2027-07-01..2027-09-05) is flagged `needs_human_verify` in the registry because the end bound is drawn from two calendars; that flag is carried into the bundle's gap list rather than resolved by research.
