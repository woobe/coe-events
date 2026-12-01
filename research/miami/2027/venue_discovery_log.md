# Venue discovery log — Miami 2027 (Run A, accessed 2026-12-01)

Work root `/home/joe/repo_dev/coe-events`; research only — no store, page, render, publish, git or memory-bank change. Every fetch was `curl -L --compressed` with a desktop browser user agent; blocked JavaScript pages were retried with the Playwright headless shell. Captures are in `captures/`.

## Platform lane

`cities.json` has no Miami row (Miami is one of the ten new cities, not one of the 14 live stores), so the platform helper cannot resolve the city. Per the skill's fallback rule the exact note is:

> No active platform coverage in registry; standard web discovery used.

No Peerspace, Tagvenue, Eventective or Venue Report listing is cited as a record source anywhere in this bundle. Where an aggregator surfaced a candidate, the operator's own page was fetched and used instead; where no operator page printed the fact, the record stays unknown.

## Source-led sweep (what was opened, in order)

1. **Miami-Dade Public Library System.** The room-reservation page gave the tiered fee schedule and the no-charge rule for nonprofit, governmental and educational users. The Main Library and Miami Beach Regional branch pages gave the 120-seat auditorium and the 90/15-seat rooms, addresses and Saturday hours. Yielded three records.
2. **HistoryMiami Museum.** The corporate/non-profit page gave the Government Center transit sentence, the contact and the address, but no capacity or rate. The Miami DDA's January 2025 *Downtown Miami Venues* guide supplied the theater/North Lobby capacity table. Yielded two records and two transit confirmations.
3. **CoSuite Brickell-Miami.** One event-space page: a ~50-person lounge, quote-only, 800 Brickell Ave. Yielded one record.
4. **Element by Marriott Miami Brickell.** The events page: four rooms, a full capacity chart, free Wi-Fi, AV equipment list and address. Yielded two records.
5. **mindwarehouse.** The hourly-floor page and the space-details page: 60-capacity full floor, $175/hour weekend rate, 4-hour minimum, open catering, delivery exemption, alcohol rule, Government Center/First Street transit and the 111 NE 1st Street address. Yielded the highest-scoring record in the bundle.
6. **ICONIC Workspaces.** The meeting-rooms page: XL Theater up to 60 at $249/hour or $999/day, weekday 09:00-17:00 hours, after-hours by appointment, and the 150 SE 2nd Ave address in the page data. Yielded one record.
7. **Frost Science.** The rentals landing page, Conference Suite page and Breakout Rooms page: capacities, AV packages and the Constellation Culinary partnership, but no room rate. Yielded one record; the breakout rooms are noted as an alternate.
8. **The LAB Miami.** The host page lists six spaces and capacities; the contact page (headless shell) prints the two addresses (2750 NW 3rd Ave and 400 NW 26th St). Yielded four records.
9. **Rubell Museum.** The private-event page: seven spaces with capacities, Wi-Fi, open caterer rule, mandatory cleaning company and 1100 NW 23 St. Yielded one record.
10. **Superblue Miami.** The private-events page: 5,000 sq ft space over 300, smaller 20-150 formats, preferred but non-exclusive caterer, prep kitchen, 1101 NW 23 St. Yielded one record.
11. **New World Center.** The rent-overview page: full capacity chart and the exclusive TICED caterer, no rate. Yielded three records.
12. **1111 Lincoln Road.** The event-space page and the operator rate card PDF: 500 capacity, $15,000-$30,000 tiers, six approved caterers, exclusive AV, 08:00-23:59 window. Yielded one record, over budget and graded a lead.
13. **Newman Alumni Center.** The 2025-26 capacity-and-rate sheet PDF and the catering page: nine rooms with flat community/alumni/university rates, AV and staff included, authorized-caterer list and 15% food surcharge. Yielded four records.

## Opened and rejected, or blocked

- **Coral Gables Museum** — `coralgablesmuseum.org` returned a reCAPTCHA "Bot Verification" shell (974 bytes) on every curl and headless attempt; no capacity or rate could be read.
- **Pérez Art Museum Miami (PAMM)** — HTTP 403 Cloudflare on curl and an empty challenge on headless shell.
- **Miami Beach Convention Center** — HTTP 403 on the rentals and meetings pages; no room rate captured.
- **Books & Books** — HTTP 403.
- **Olympia Theater / Olympia Arts Miami** — the captured site is a community-arts programme page, not a rental rate card; no room terms.
- **The Moore Miami, O Cinema, Colony Theatre, University of Miami Student Center** — dead hosts or empty responses.
- **Mana Contemporary / Mana Wynwood** — operator pages print 400-5,000-capacity rooms, all far above the brief; not recorded as practical 50-person rooms.
- **Museum of Graffiti** — HTTP 403.
- **North Beach Bandshell** — the home page prints no rental terms; not recorded.
- **Miami Beach Botanical Garden** — private-events page prints no capacity or rate; not recorded.

## Conflicts carried, not resolved

- **1111 Lincoln Road rate card**: peak season (November-April) 1-250 guests $15,000; off season (May-October) 1-250 guests $20,000. The cheaper peak figure is recorded and the applicability is a verification question.
- **Newman Alumni Center**: three rate columns (community, alumni/non-profit, university departments) for the same room. The community rate is recorded; the applicable rate depends on the applicant's status.
- **Library fees**: the reservation page prices large rooms at $75/hour for for-profit users and states no charge for nonprofit, governmental and educational users. The estimate uses the for-profit rate; the applicable rate is a verification question.

## Closed venues

- **de la Cruz Collection** — the official site prints "The de la Cruz Collection is closed"; WLRN reports it permanently closed in the Design District after the founder's death. Kept in `venues.closed.json`.
- **O Cinema Wynwood** — the operator's current site lists South Beach and Little River only, and its Wynwood Facebook page says the location is closed. Kept in `venues.closed.json`.

Neither is a 2027 room and neither enters the scored set.

## Discovery surfaces that never became evidence

Web search was used only to find operator URLs and to locate addresses that the operator's JavaScript pages would not render to curl. No search snippet, directory page or aggregator listing appears as a record's `source_url`.
