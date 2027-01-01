# Copenhagen 2027 R1 — evidence summary

Generated 2026-12-14 by jnr-research (task t_3c5546b6). Calendar 2027 only; no date recommended.

## Declared gaps (for a reader)

1. **Bare `DK` national public-holiday layer ABSENT** — the registry holds `DK:copenhagen` school rows only (10 school_holiday + 10 coverage rows); there is no bare `DK` national public layer. No public rows were invented and the registry was not edited. National public holidays for 2027 are therefore unknown from the registry. Cited edition that actually holds the rows: `references/editions/school_holidays-a7ca434d.json` (also `1838bd48`, `e03d9ce2`); the live `references/school_holidays.json` carries the same rows.
2. **Provisional school dates** — all ten `DK:copenhagen` rows carry grade `authority_flagged`: the Københavns Kommune plan is a *vejledende ferieplan*, and each Copenhagen school finalises its own plan, so the printed spans are the authority's provisional marker, never relabelled `dated_table`.
3. **aitinkerers.org/all_cities** — HTTP 403 Cloudflare challenge shell on 2026-12-14; no Copenhagen rows visible. Capture kept: `captures/discovery/aitinkerers-all-cities.html`. (The city page `copenhagen.aitinkerers.org` was captured separately as a community source.)
4. **luma.com/decentralized_ai_events?period=past** — past-events list is client-rendered; the capture prints 8 past-event start timestamps (2025-03-29 … 2026-10-10) but no event names, venues or Copenhagen rows, so the owner's own past events are unknown from it. Capture kept: `captures/discovery/luma-decentralized-ai-past.html`.
5. **Venue prices** — no printed base rental figure for Bella Sky, Crowne Plaza, Copenhagen Marriott/Pier, Scandic Copenhagen, Matrikel1, 25hours (both properties), Paper Paper, V74, Republikken, Spaces Ny Carlsberg Vej, Amalie6, BloxHub, Maker v10. Printed per-person or from-rates exist for Talent Garden (2,500 DKK/h), Zoku (970 DKK/pp 8h), Madklubben (1,400 DKK/pp full evening), Gammel Strand (679 DKK/pp full day), Green Island (125 DKK/pp) — each converted at the dated FX rate.
6. **Venue addresses** — Madklubben Vesterbro prints no street number ("situated on Vesterbrogade"); 25hours Indre By prints no street number (Nominatim: Pilestræde); Green Island prints no street address (Nominatim: Kalvebod Bølge, 1562); Scandic Sydhavnen address not printed in the captured Wayback page. Each carries a question.
7. **City-level local requirements** — the Copenhagen alcohol-licence route, food-registration rule and working-language convention have no capture this run; declared unknown in `local_requirements.json` (venue-level lines are captured and quoted).
8. **Web3/blockchain communities** — no dedicated Web3 community capture this run; coverage is thin (follow-up needed).
9. **Blocked primaries** — republikken.dk (454 shell; Wayback generic wrapper), amalie6.dk (000; Wayback "not archived"), bloxhub.dk (000; Wayback 404), spacesworks.com/en/dk/4989 (Incapsula shell), regus.com/da/dk/4989 (957-byte shell), liquidspace (403), scandichotels.com main (403; Wayback used), djmag.com Ved Siden Af (403; Wayback used), spacesworks meeting-rooms (Incapsula shell). Each kept as a soft-failure evidence file.
10. **Photos** — view kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane); `photos` arrays are empty pending the photo card.
11. **Transit/accessibility** — several venues print neither a station nor an accessibility statement; each carries an explicit question plus a declared gap in its record. DI Industriens Hus, Madklubben Vesterbro, Zoku, Paper Paper, Talent Garden, Crowne Plaza, Scandic Copenhagen, V74 print transit or accessibility lines (quoted in the records).
12. **Capacity alignment** — Crowne Plaza and Scandic Copenhagen print room tables whose column alignment is a leading-alignment inference (some rows print fewer values than the header); logged per record, never silently resolved.
13. **Discovery gaps** — workin.space, venuu, venuedirectory, eventflare, conferento, spacebase, findmeetingrooms, The Hub insight used as discovery/aggregator sources only (captures kept); every venue record cites its own primary capture.
14. **Data communities** — the brief also asks for data groups; `communities.json` holds no data-category record and no dedicated data-community capture was made this run (noted in `community_discovery_log.md`; follow-up needed).

## Counts (each asserted number names its file)

- Venue records: 23 (`venues/*.json`, 23 in `venues.raw.json`; open: 20, closed: 3 — `venues.closed.json`).
- Coordinates from saved geocoder responses: 23 of 23 (`captures/geo/*-nominatim.json`; unsourced pins: 0). Precision tier: address-level where the venue prints a street number, name/locality-level where it does not (logged per record).
- Venues with a printed price converted at the dated FX rate: 5 (`venues.raw.json` estimated_cost_usd; FX DKK->USD 0.144567, `captures/venues/fx-dkk-usd-2026-12-14.json`, time_last_update_utc Mon, 14 Dec 2026 00:02:31 +0000).
- `venues.shortlist.json` generated by `score_venues.py`: output md5 `224c939561782c478c6ffe0f02b87e40`; schema validator (`validate_schema.py venue`) exit code 0, row count 23; tiers eligible 0 / shortlist_ready 0 / lead 23.
- Communities: 15 (`communities.json`), all with contact routes.
- Dated 2027 Copenhagen events: 1 (`events.json`) + 3 excluded sources declared.
- Holiday interaction: 10 Copenhagen school-break rows + 10 coverage rows, verbatim (`holiday_2027.json`); 9 calendar conflicts (`calendar_conflicts.json`: 8 school-break-on-weekday interactions + the absent bare `DK` national layer). Of the 10 breaks only Første maj (2027-05-01) and Grundlovsdag (2027-06-05) fall on Saturdays in 2027 and print no weekday interaction; Kr. Himmelfartsferie spans Thu–Fri 2027-05-06..07 and IS one of the 8 weekday interactions (10 − 8 = 2 Saturday-only).

## Sources

- Event sources (checked every time, captured 2026-12-14): miragather.com, miragather.com/?tab=side, miragather.com/ai, aitinkerers.org/all_cities, luma.com/decentralized_ai_events?period=past — all under `captures/discovery/`.
- Venue primary captures: `captures/discovery/` (official pages, venuu, spacebase, hirespace, conferencehotelgroup, clubbable, mixmag, djmag Wayback, thehub-insight).
- Geo: `captures/geo/<slug>-nominatim.json` + `captures/geo/capture_manifest.tsv`.
- FX: `captures/venues/fx-dkk-usd-2026-12-14.json` (open.er-api.com).
- Community captures: `captures/communities/` (meetup, cphaihub, globalai, aitinkerers, local-ai).
- Registry (read-only): `/home/joe/.hermes/skills/plan-event/references/school_holidays.json` — layer `DK:copenhagen` as printed; edition `school_holidays-a7ca434d.json` cited.
