# Venue discovery log — Los Angeles 2027

Access date: 2026-12-01. Every record's `source_url` is an operator page saved in `captures/`; discovery surfaces are listed here and never cited as evidence.

## Search terms used

- "downtown Los Angeles event space rental rates capacity 50 conference room hourly"
- "Pasadena venue rental fee schedule meeting room capacity 50 non-profit rate"
- "Santa Monica facility rental rates meeting room 50 people city of Santa Monica"
- "Culver City room rental rates community room capacity 50 event space"
- "Los Angeles Public Library meeting room reservation capacity 50"
- "Pasadena Public Library meeting room rental capacity fee"
- "Huntington Library venue rental fees", "La Kretz Innovation Campus event space rental rates LACI", "Miles Memorial Playhouse rental rates", "Annenberg Community Beach House rental fees"
- Site-scoped probes for `wework.com`, `huntington.org`, `culvercity.gov`, `lapl.org`, `santamonica.gov`, `acehotel.com`, `thehoxton.com`.

## Platform lane

- The plan-event venue-platform registry (`references/venue_platforms.json`, verified 2026-08-16) covers Giggster (New York only), Tagvenue (Boston and New York) and Space Cloud (Seoul). **No active platform coverage exists for Los Angeles**, and the city-resolver registry (`references/cities.json`) has no `los-angeles` record, so `venue_platform_instructions.py` refused the slug. Standard web discovery was used. Tagvenue, Peerspace, Breather, Splacer, The Vendry and Eventective appear in search results with LA inventory; none is cited, because the bundle rule is operator evidence only.

## Lanes opened and their disposition

- **La Kretz Innovation Campus / LACI (used).** `laincubator.org/event-space/` prints per-room capacity, features, half-day and full-day rates and the after-hours rule; the linked rental-services PDF prints the same table plus the after-hours and cleaning caveat. Supplies three records. `laci.org/space-rental/` (the older URL) returns 404.
- **Pasadena Public Library (used).** The branch page for La Pintoresca prints 48 seats, the free-use rule and 10:00-17:30 hours; the library's own Facilities List PDF prints 53 maximum seating, the Lamanda Park room at 36, and marks the Central Library and three branches "CURRENTLY UNAVAILABLE". Supplies two records and one closed record.
- **The Maxwell House, Pasadena (used).** The nonprofit page prints room capacities, hourly and 8-hour day rates, the equipment list and the BYO-catering rule. Supplies three records.
- **City of Santa Monica community meeting rooms (used).** `santamonica.gov/process-explainers/how-to-reserve-a-community-meeting-room` prints the room list with maximum capacities, small/large per-hour fees and the 08:00-23:00 booking window, and states alcohol is not permitted in parks. Supplies six records.
- **Miles Memorial Playhouse (used).** The city's rental submission form on `cityofsmculturalaffairs.smapply.us` prints $28/hour space, $50/hour technical support, $30/hour security over 20 guests, the 3-hour minimum and the 1 May 2027 opening date, but no seat count. Supplies one lead.
- **SmogShoppe / Marvimon (used).** The operator page prints 150 seated, 6,500 sq ft, a cinema screen and projector, and the Grand Hall / courtyard split, but no price. Supplies one record.
- **The Culver Hotel (used).** The meetings page prints seven spaces, a venue-wide 10-350 range, in-house catering and the AV list, but no room capacity or price. Supplies two leads.
- **First United Methodist Church Pasadena (used).** The facility page prints room capacities, the no-alcohol rule and the no-Sunday rule, but no rates. Supplies two records.
- **The California Endowment — Center for Healthy Communities (read and rejected).** `calendow.org/conference-center/los-angeles/` prints room capacities (Solis Hall 150 classroom, Solis B 60) and free space for eligible non-profits, but also prints "venues are not available evenings or weekends". A Saturday programme cannot use it, so no record was written; it is recorded here so the rejection is visible.
- **Boys & Girls Club of Pasadena and Pasadena parks (read and rejected).** Both publish per-hour rates but no room capacity on the captured page, so no record was written.
- **Millwick (read and rejected).** 175 seated and no price; well above a 50-person brief.
- **Art Share L.A. (read and rejected).** The rentals page prints no capacity and no price; the capacity figures found in third-party directories are not operator evidence.
- **City of Culver City PRCS (blocked).** `culvercity.gov` and `culvercity.org` rental pages and their rate/capacity PDFs return HTTP 403; the local headless browser crashed with a trace/breakpoint trap on every attempt. This is the largest gap in the Culver City cluster.
- **Los Angeles Public Library (blocked).** `lapl.org` rental and rate pages return HTTP 403 to curl. The Central Library's priced rooms (Meeting Room A/B at $300, Mark Taper Auditorium at $2,500) were visible in a search snippet only and are not recorded.
- **WeWork (blocked).** All four LA meeting-room pages return HTTP 403.
- **The Huntington (rate-limited).** `huntington.org` venue pages returned HTTP 429 on every attempt; no rate or capacity was captured.
- **Annenberg Community Beach House (blocked).** The city venue page and the beach-house site both served bot walls; the "10 to 400, one room up to 120" figures in a search snippet are not captured, so no record was written.
- **Others read and rejected or blocked:** Armory Center for the Arts (403), Music Center (403), The Belasco (429), City Club LA (301 only), Colburn School (no rates or capacities), NHM (404), Ace Hotel (403), The Hoxton (404), JACCC (404), BioscienceLA (no event-space page), Wende Museum (no rentals), South Pasadena (403), Santa Monica Playhouse (no response), Langham Pasadena (404), `thereef.com` (a Caribbean resort, not the LA venue).

## Deliberate exclusions

- No hotel ballroom is recorded from a capacity chart alone; the Culver Hotel rooms stay leads until a room-level figure is printed.
- No venue is recorded whose only capacity evidence is a third-party directory (The Vendry, Cvent, Peerspace, Tagvenue).
- No co-working chain is recorded from a membership page; none publishes a room-level rate for LA.
