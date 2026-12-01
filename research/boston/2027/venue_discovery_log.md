# Venue discovery log — Boston 2027

Access date 2026-12-01. Work root `/home/joe/repo_dev/coe-events/research/boston/2027`. Research only.

## Clusters and the 28 retained records

- **Kendall / East Cambridge (11):** CIC Cambridge — Venture Café, Mosaic, Santo Domingo; MIT Samberg Conference Center — Conference I; The Foundry — Red Multi Room; Multicultural Arts Center — Theater and Gallery; Microsoft New England (NERD) Conference Center; Cambridge Center for Adult Education — Multipurpose Room; Cambridge Public Library — Valente Branch Program Room; Cambridge Community Center — Common Room.
- **Downtown / Back Bay / Leather District (9):** Boston Public Library — McKim Conference Room B, Orientation Room, Commonwealth Salon; NonProfit Center — Conference Center East, West, Wayne Glynn Community Room; CIC Boston — Event Space; Workbar Back Bay — Event Space; Hampshire House — Third Floor.
- **Seaport / Fort Point (4):** District Hall — Single Bay, Full Assembly, Lounge; Artists for Humanity EpiCenter.
- **Somerville (4):** Arts at the Armory — ROOTED Café, Mezzanine, Performance Hall; Somerville Public Library — Central Library Auditorium.
- **Closed (1, separate file):** Impact Hub Boston (previous location; "New location coming soon!").

## Dispositions

- **Retained as leads by design:** Artists for Humanity EpiCenter and Somerville Public Library Auditorium (no printed capacity), MIT Samberg (no printed seat count), Microsoft NERD (no per-room capacity), every room without a station on one of its own operator pages (16 records) — the quality gate moves a transit-unknown room to `lead`, so they are visible but not selectable. The Foundry names stations but stays a lead on its alcohol question.
- **Rejected: Boston Convention & Exhibition Center and Hynes Convention Center.** Both are far above a 50-person brief in every hall and publish no small-room rate; recorded in the calendar as logistics events instead (PAX East, Anime Boston).
- **Rejected: The Foundry full-building rental.** $8,000 for a 6-hour day, above the soft budget and far above the brief; the Red Multi Room is the retained Foundry record.
- **Rejected: Multicultural Arts Center commercial weekend rate.** $6,900 per 8-hour Friday/Saturday day, above the soft budget; the non-profit $2,200 day is the recorded cost and the commercial rate is carried in the gaps.
- **Rejected: Workbar Downtown (24 School Street).** Same operator, same published $250/hour starting rate and same 20-100 capacity language as Back Bay; one Workbar record is kept to avoid a duplicate.
- **Not recorded — blocked or no evidence:** Greentown Labs (Cloudflare), MassRobotics (no event-space page found), WeWork/Spaces (generic pages, no room-level rates), The Engine and LabCentral (no public rental page captured), Cambridge Public Library Main Library (220-seat room whose booking requires the same Cambridge 501(c)(3) route; the Valente 50-seat room is the closer match), Harvard i-lab (public event-space page not found; the site 404s on the guessed rental URL).
- **No evidence for a second closed venue.** No captured Boston operator page marked a room permanently closed in 2026-2027, so only Impact Hub is in `venues.closed.json`. This is an honest empty lane, not a missing search.

## Platform lanes (opened for discovery, never used as a record source)

- **Peerspace Boston** — https://www.peerspace.com/venues/boston--ma/event-venue — opened 2026-12-01; the listing page reports 36 gathering venues and an average $157/hour. Disposition: discovery only; no Peerspace listing is cited as a record because the operator page is the required source.
- **Eventective Boston** — https://www.eventective.com/boston-ma/meeting-venues/ — opened 2026-12-01; reports 188 meeting venues, 99 with listed pricing, most holding 125-500 guests. Disposition: discovery only; not cited.
- **Tagvenue and The Vendry** — surfaced in search results (Hampshire House Thayer Room capacity, NonProfit Center room capacity) but not opened as captures; their claims were only used to locate the operator page, never as evidence.
- **Kendall Square Association venue directory** — surfaced Microsoft NERD; the operator page and the City of Cambridge inventory are the cited sources.

## Notes

- The Boston Public Library's community-rooms page was captured twice: an AWS WAF challenge page (202, 1994 bytes) and a reader capture through r.jina.ai. The reader capture is the cited file.
- The Mass.gov ABCC page returned 403 to curl and was read through r.jina.ai; the Boston.gov one-day licence page was fetched directly.
- Photon was unreachable from this host, so every coordinate comes from the US Census Bureau geocoder; responses are in `captures/geo/`.
