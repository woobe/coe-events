# Edmonton 2027 R1 — evidence summary

Generated 2026-12-14 by jnr-research (task t_b8bc5a36). Calendar 2027 only; no date recommended.

## Declared gaps (for a reader)

1. **aitinkerers.org/all_cities** — Cloudflare challenge shell (HTTP 403, "Just a moment..."); no Edmonton rows visible. Capture kept: `captures/discovery/aitinkerers-all-cities.html`. The Edmonton chapter page `edmonton.aitinkerers.org` is live (HTTP 200) but lists past 2026 meetups only — no dated 2027 event.
2. **luma.com/decentralized_ai_events?period=past** — past-events list is client-rendered; the capture prints 8 past-event start timestamps (2025-03-29..2026-10-10) with city labels (New York, San Francisco, Tokyo, Vienna, Warsaw) but no event names or venues, so the owner's own past event names and venues are unknown from it. No Edmonton event, no 2027 date. Capture kept: `captures/discovery/luma-decentralized-ai-past.html`.
3. **No Edmonton-city organiser-dated 2027 event** from the named event sources: miragather home (401 records) has 12 Canada events (Toronto/Montreal/Vancouver/Calgary), none city=Edmonton; the single Alberta event "Alberta Family Office and High Net Worth Conference" (2027-05-20) is city=["Calgary"], timezone America/Edmonton — excluded (city=Calgary). miragather /?tab=side carries the same content. miragather /ai (416 records) has 7 Canada events, none Edmonton. See `events.json` excluded_sources (6 declared).
4. **Transit and accessibility** — Eventective venue pages print neither a nearest LRT/ETS station nor a step-free/lift statement for most rooms; each venue carries an explicit transit question and an accessibility question plus a declared gap. Venues that print "ADA/ACA Accessible" are recorded `printed_accessible`; the rest are `unknown`.
5. **Screen, recording, event window, Wi-Fi** — Eventective pages print a "Wireless Internet/Wi-Fi" amenity (Wi-Fi `confirmed`) but no projector/screen statement, no recording policy and no opening/closing hours; screen/recording/event-window are `unknown` with questions.
6. **Prices** — only venues whose Eventective page prints a "$X to $Y for 50 Guests/People" line carry a converted USD cost; the rest are `cost_unknown` with a confirm-cost question. Printed ranges are quoted verbatim; the low end is stored.
7. **City-level local requirements** — the Edmonton alcohol-licence route, food-registration rule and working-language convention have no capture this run; declared unknown in `local_requirements.json` (venue-level amenity lines are captured and quoted).
8. **Geocode** — `ecvo` (Elm Business Park, 9426 51 Ave) failed both Nominatim queries; its pin is marked unsourced. `the-villa-by-nerval` resolves to Capilano/Greater Hardisty (T6A) while its printed postal code is T6B — conflict recorded, not resolved. `university-of-alberta-botanic-garden` has a location conflict (Eventective venue-wide T6G 2E1 vs Nominatim Parkland County T7Y) — kept as a lead.
9. **Web3 community coverage** — `WEB3 CFL` (meetup.com/web3cfl) city is not confirmed as Edmonton in the capture; kept with a verify question. Meetup group pages are client-rendered; member counts/cadence are unknown.
10. **Out-of-cluster / below-target leads** — 13 leads declared in `candidates.json` dispositions (Jasper Place, West Edmonton, Parkview, Clareview, Mill Woods-north, Beverly Heights, Blatchford, Ellerslie-industrial, plus below-target capacity-20/25/30 rooms and the over-budget Villa by Nerval).

## Counts (each asserted number names its file)

- Venue records: 29 (`venues/*.json`, 29 in `venues.raw.json`; closed: 0 — `venues.closed.json` note). Clusters: downtown 11, university-area 5, south-edmonton 13.
- Candidate leads: 42 (`candidates.json`; 13 dispositions).
- Coordinates from saved geocoder responses: 29 of 29 (`captures/geo/*-nominatim.json`; unsourced pins: 0 — `ecvo`).
- Venues with a printed price converted at the dated FX rate: 17 (`venues.raw.json` estimated_cost_usd; FX CAD->USD 0.695663, `captures/venues/fx-cad-usd-2026-12-14.json`, time_last_update_utc Mon, 14 Dec 2026 00:02:31 +0000).
- Communities: 10 (`communities.json`), 9 with a public contact route.
- Dated 2027 events: 0 (`events.json`) + 6 excluded sources declared.
- Holiday interaction: 22 public-holiday 2027 rows (CA + CA-AB, with weekday) + 17 EPSB school-break rows, verbatim (`holiday_2027.json`); 24 calendar conflicts (`calendar_conflicts.json`).
- Validator: `validate_schema.py venue venues.raw.json` exit 0. Scorer: `score_venues.py` exit 0; `venues.shortlist.json` md5 f12f576268eac236550db9e2f6d2459e; tiers eligible 0 / shortlist_ready 19 / lead 10.

## Sources

- Event sources (checked every time, captured 2026-12-14): miragather.com, miragather.com/?tab=side, miragather.com/ai, aitinkerers.org/all_cities, luma.com/decentralized_ai_events?period=past — all under `captures/discovery/`.
- Venue primary captures: `captures/venues/<slug>/eventective.html` (Eventective Edmonton meeting/party venue pages); aggregators `captures/discovery/` (eventective listings, giggster, peerspace 403 shell, uniquevenues 403 shell).
- Community captures: `captures/communities/`.
- Geo: `captures/geo/<slug>-nominatim.json` (OpenStreetMap Nominatim). FX: `captures/venues/fx-cad-usd-2026-12-14.json` (open.er-api.com).
- Registry: `~/repo_dev/hermes-skills/plan-event/references/school_holidays.json` (CA, CA-AB, CA-AB:edmonton rows verbatim; editions 1838bd48/a7ca434d/e03d9ce2 hold the identical 41-row set, hash 33c2528b13333b71).
