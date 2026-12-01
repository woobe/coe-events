# Venue discovery log — Vancouver 2027

Access date: 2026-12-01. Every record's `source_url` is the operator page saved in `captures/`; discovery surfaces are listed here and never cited as evidence.

## Search terms used

- "Vancouver event space rental 50 people hourly rate"
- "Vancouver community centre room rental rates 2026 multipurpose room capacity 50"
- "Vancouver conference meeting room rental day rate downtown 40 people"
- Site-scoped searches for `site:sfu.ca Harbour Centre room rental rates`, `site:meetup.com Vancouver` community groups, and organiser searches for 2027 event dates.

## Lanes opened and their disposition

- **Community-centre associations (used).** `kitscc.com`, `dunbarcentre.org`, `hillcrestcommunitycentre.com`, `kerrisdalecc.com`, `mountpleasantcc.ca`, `westendcc.ca` (West End and Coal Harbour). Each publishes a room table with capacity and an hourly rate; several publish food and liquor rules. These supply 19 of the 27 records.
- **City of Vancouver's own pages (blocked).** `vancouver.ca/parks-recreation-culture/*-room-rentals.aspx` (Coal Harbour, Creekside, Hillcrest, Thunderbird) returned HTTP 403 with a Cloudflare "Attention Required" page to curl, with and without browser headers. The local headless Chromium (`chromium-1234` and `chromium-1255`, `--headless=new --no-sandbox`) crashed with a trace/breakpoint trap on every attempt, so the render lane is closed. The 403 bodies are saved as `cov_*.html` and the crash as `cov_coal_harbour_err.txt`.
- **SFU Meeting, Event and Conference Services (partly used).** The current venue page (`sfu.ca/mecs/venues/vancouver/harbour-centre.html`) prints capacities, equipment, Wi-Fi, catering and Waterfront Station, and is used for three rooms. The older per-room pages under `/mecs/facilities/harbour-centre/...` (which search indexes still quote with rates) return HTTP 404; the 404 bodies are saved as `sfu_*.html`. No rate is asserted from an index snippet.
- **Centre for Digital Media (used).** `thecdm.ca/space-rentals` points to a 12-page event brochure PDF; the PDF was downloaded and its text extracted locally, which supplies the Classrooms A&B rate and the Atrium capacity.
- **Heritage Hall (used).** `heritagehallvancouver.ca/rent-the-hall-2/` prints the full rate grid, the caterer and bar rules, the liquor-licence documents and the 09:00 access rule. The 2025 rate-sheet PDF is also saved.
- **The Beaumont Studios (used).** `thebeaumontstudios.com/venue-pricing/` prints 2026 hourly rates, capacity tiers, staffing and cleaning fees, and floor plans with capacity annotations.
- **UBC Robson Square (blocked).** `robsonsquare.ubc.ca` served a UBC Cybersecurity JavaScript browser-verification wall; no rental page could be read. Declared gap.
- **Vancouver Public Library (blocked).** `vpl.ca/rentals`, `vpl.ca/rentals/alice-mackay-room` and `vpl.ca/facilities/meeting-rooms/branches` returned HTTP 403 to curl. The search snippets describe the Alice MacKay Room (3,000 sq ft, up to 200 seats) and a private-weekday-events rule, but a snippet is not evidence, so no record was written.
- **Venue platforms (not used).** Peerspace, Tagvenue, Giggster, Eventective, Deskpass and Renthese appear in search results with Vancouver inventory and price averages. None is cited: the bundle rule is operator evidence only, and the platform pages are either blocked or list third-party spaces.

## Candidates read and rejected, with the reason

- **Britannia Community Centre** (`britanniacentre.org/room-rentals/`) — rooms are listed but rates are withheld: "For room and gym rentals please call the Facility Support Clerk for rates and availability." No capacity table either. Not recorded.
- **Roundhouse Community Arts & Recreation Centre** (`roundhouse.ca/facilities-rentals/`) — "There are many rate categories for room rentals at the Roundhouse depending on the nature of the event... reach out to the Rental Coordinator." No printed rate, so no record.
- **False Creek Community Centre** (`falsecreekcc.ca/facilities-rentals/`) — room names and a 360 tour, but the rates sit inside a seasonal recreation-guide PDF with no room-level capacity table on the page. Not recorded.
- **Sunset Community Centre and Moberly Arts & Cultural Centre** (`mysunset.net`) — facility pages list rooms but print no rates.
- **Strathcona Community Centre** (`strathconacc.ca/about/rentals`) — prints 2026 hourly rates ($35-$65) and square footage but **no capacity figure** for any room; capacity would have to be inferred, so none of the three rooms is recorded.
- **West Point Grey / Aberthau Mansion and Jericho Arts Centre** — pages describe the facilities but print no room table with capacity and rate in the captured text.
- **Hastings Community Centre** — home page returned 200 but carries no rental links in the captured HTML.
- **The Permanent** (`thepermanent.ca/venue-rental`) — 130 seated / 250 standing, 330 W Pender Street, but "For current prices please inquire"; the room is 2.6x the brief and unpriced, so it was not carried into the 27.
- **Museum of Vancouver** — venue-rental page lists spaces and a preferred-caterer note but no capacity or rate; not recorded.
- **The Polygon Gallery** — 180 seated / 600 reception, liquor minimum spends of $2,500-$3,500 and a bar monopoly; too large and too constrained for a 50-person free day.
- **SFU Morris J. Wosk Centre for Dialogue** — a 154-seat auditorium and strategy rooms are printed with capacities but no rates on the current site; not carried.
- **SFU Segal Building, Goldcorp Centre, Labatt Hall and Challenge Theatre** — capacities printed, rates not; Labatt (100) and Challenge (200) are also larger than the brief.
- **Studio 1398 / ANZA Club** — domains (`studio1398.ca`, `anzaclub.ca`) did not resolve; no operator page.
- **HiVE Coworking** — still operating from Suite 300, 420 West Hastings after a 2024 relocation; its former 128 West Hastings space is advertised by a realtor as "Previously HiVE Coworking". A relocation is not a closure, so it is not in `venues.closed.json`.

## Result

27 records from 10 operators (11 operator pages): 22 priced and 5 unpriced; 26 `shortlist_ready`, 1 `lead`, 0 `eligible`. No closed venue was evidenced, so `venues.closed.json` is an empty array.
