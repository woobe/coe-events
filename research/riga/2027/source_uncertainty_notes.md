# Source uncertainty notes — Riga 2027 (riga-lv)

Accessed 2026-12-30. Every row names the saved capture it came from.

## Blocked and shell sources (not evidence)

- `https://miragather.com/`, `https://miragather.com/?tab=side`, `https://miragather.com/ai`: Cloudflare 403 blocks saved as `captures/miragather_root.html`, `captures/miragather_side.html`, `captures/miragather_ai.html`. No event date or venue can be claimed from them.
- `https://aitinkerers.org/all_cities`: HTTP 200, 489 KB real page (`captures/aitinkerers_all_cities.html`, `captures_src/aitinkerers_all_cities.txt`) printing "AI Tinkerers | Global AI Events & Meetups 2026" and "Cities (287)", with "Riga" 0 and "Latvia" 0 occurrences; no challenge markup. Not a Riga event list and not a challenge shell.
- `https://www.rtu.lv/writable/public_files/RTU_event_hosting_eng.pdf` and `https://www.rtu.lv/lv/konferencu-zale-azenes-iela-6-11-stava`: extraction returned 514 chars with no usable structured room/price facts; no RTU room is scored.
- `https://regus.com/en-gb/latvia/riga/skanstes-iela-25-6463`: extraction returned 514 chars with no usable structured price; no Regus room is scored.
- `https://www.venueplace.com/en/venues` sitemap/search: `/en/venues/` count 0, `"city":"Rīga"` count 0, one escaped `\"city\":\"Rīga\"` with `\"name\":\"Laska V21\"`; no structured Riga search index usable (`parse_vp_riga.py` results: escaped name/city pairs 0, plain 0). Individual Venueplace room pages were saved separately when reached by web search.
- `https://miragather.com` / aggregator `miragather:403`; `photon:200` and `nominatim:200` available; Nominatim used for all 19 saved geocoder responses in `captures/geo/`.

## Contradictory and flagged captures

- `captures/venue_all_accor_closed.html`: misattributed "ALL - Accor Live Limitless" page mixing French/Accor text with a Riga address and no closure statement. Not counted as closed-venue evidence; noted in `venues.closed.json` `evidence.observed_facts`.
- `captures/venue_wellton_conf.html`: Wellton Riverside conference room page prints no address (`krastmala|11\. novembra|Wellton Riverside` grep returned empty). Wellton is not included in `venues.raw.json`; address would require a saved geocoder response.
- `captures/venue_monika_gravity.html`, `captures/venue_monika_aurora.html`, `captures/venue_monika_glory.html`: each prints a room-specific `Capacity: 5 - N Persons` line and a shared layout block including "Theater - 130". Only the room-specific Capacity line is used in `venues.raw.json`; the shared table is quoted in `evidence.extra_facts` and not promoted into a printed room capacity.
- `captures/venue_jokerklubs.html`: "DISTRIBUTION AND CAPACITY" row prints `48 72 200 120 200 48` (Large hall, 281 m2) and `20 24 30 30 16` (Small hall, 69 m2) with no column headers; whole rows quoted verbatim in `evidence.observed_facts` and `capacity_basis: venue_claim` (200 and 25 from the printed "up to 200 people" / "up to 25 people" sentences). No "up to 30 people" sentence is printed.
- `captures/venue_hirespace_workland.html`: prints "Up to 20 seated" in the HireSpace header and "meeting rooms for 2 to 10 people" in the venue description; both quoted verbatim, 20 recorded as `capacity_basis: venue_claim` with the conflict flagged in `evidence.extra_facts`. "€500 / Minimum spend" is recorded as an event minimum spend with a `booking_terms` question, not an hourly rate.
- `captures/venue_ballites.html`: Latvian text prints approximate prices ("aptuvenās telpu nomas cenas": "20 eiro" per hour, "30 eiro stundā" rooms plus territory, "50 eiro" kitchen). Recorded as approximate third-party listing figures with a `booking_terms` verification question.
- `captures/venue_konventa_ddr.html`, `captures/venue_konventa_offer.html`: EUR 59 per person and EUR 48 per person are full-day delegate packages, recorded with `cost_rate_unit: package` and not converted to hourly rates.

## Unprinted values and declared gaps

- Accessibility: 12 rooms print an access value quoted whole with evidence and scope ("Wheelchair accessible; Lift available" for NEIBURGS, Zuzeum; "Disabled Access" for Avalon Room, Roof Conference Room HireSpace page, Park Inn Ballroom ABC, Radisson Blu Daugava and Skanstes City A/B HireSpace pages; "Accessible for Guests with Disabilities" for Elefant 1 at hotel Practical Information level; "Fully accessible to people with reduced mobility, lifts and ramps, accessible restroom facilities" for Bolero). The other 18 rooms print no room-specific access value and carry a material `accessibility` question (`venues.raw.json`, `reviewed-inputs.json` gap `accessibility`).
- Transit: 3 rooms print a nearby named station — Avalon Room and Roof Conference Room (`Riga Central Railway Station`; `captures/venue_hirespace_avalon_room.html`, `captures/venue_hirespace_roof.html`) and MR-01 (`"Riga Train Station, 167 m (3 min walk)"`, `"Station Rīga Pasažieru, 186 m (3 min walk)"`; `captures/venue_spaces_novira.html`). The other 27 rooms have `transit: unknown` plus their exact printed proximity text in `evidence.transit_quote` and a `location` question (`venues.raw.json`).
- Event window: 20 rooms `unknown`, 7 `allows_to_5`, 3 `allows_to_6` (`venues.raw.json`). Joker Large Hall prints only "Price EVENING 1300.00 EUR" under "Price EVENING" with no clock interval; `event_window_status: unknown`, `opening_hours: null`, `closing_time: null`. MR-01 prints "Mon–Fri: 8h30–17h · Sat–Sun: closed | 24/7 access for members" and is `allows_to_5`.
- Photos: 30 withheld records, `empty_state_reason: no_downloaded_room_photo` (`photos.raw.json`).
- Dated 2027 Riga events: 0 attested. Two owner-calendar 2027 events in Lisboa (2027-02-27) and Boston (2027-03-13) are in `events_2027.json` as `excluded_other_city` with `captures/luma_decentralized_past.html`.
