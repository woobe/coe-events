# Vilnius 2027 R1 — evidence summary

Generated 2026-12-13 by jnr-research (task t_3056e18e). Calendar 2027 only; no date recommended.

## Declared gaps (for a reader)

1. **LT national public holidays** — the registry carries no bare 'LT' jurisdiction id; LT:vilnius is school-only. The national public layer is left to a separate registry card before any build.
2. **Fragment vs registry coverage** — the approved fragment's pending coverage row LT-VIL-COV-02 (2027-09-01..2028-01-07, absence_kind 'pending') is not in the registry coverage array (registry carries LT-VIL-COV-01 only). The fragment remains the named school authority per the card body.
3. **cities.json stub** — no vilnius-lt stub exists this run (onboarding card pending); venue_platform_instructions.py exits 2 for 'vilnius-lt' (error: unknown city 'vilnius-lt'). Standard web discovery was used (venue_platforms.json carries 0 LT entries); the string 'No active platform coverage in registry; standard web discovery used.' is the script's no-coverage note for known cities (berlin-de control output), not the vilnius-lt rejection output.
4. **aitinkerers.org/all_cities + /ai-meetups** — HTTP 403 Cloudflare challenge shells ('Just a moment...'); no Vilnius rows visible; the Vilnius chapter status is unknown.
5. **luma.com/decentralized_ai_events?period=past** — client-rendered: 8 past-event start timestamps printed (2025-03-29 .. 2026-10-10), no event names or venues, no 2027 events.
6. **miragather.com** — 0 Vilnius/Lithuania rows across home, ?tab=side and /ai (310 events, 98 cities; 0 raw 'Vilnius'/'Lithuania' occurrences in each capture).
7. **spacesworks.com (Spaces – Vilnius, Gedimino)** — Incapsula shell (1,161 bytes) + r.jina.ai reader 403; no venue capture this run.
8. **tagvenue.com** — HTTP 404; **radissonblu.com** — HTTP 403 (the govilnius page is the primary capture); **go Vilnius litexpo slug** — HTTP 404 (Litexpo appears only as the printed venue of the DigiTech Summit 2027 event).
9. **Cvent-listing-only venues** — Hotel Congress, Stikliai, Merchant's Club, Shakespeare Boutique, Domus Maria, Mabre Residence, Grotthuss, Hotel Conti, Zemaites: listing rows only, no individual venue capture this run (declinations in candidates.json).
10. **govilnius capacity columns** — the Meeting Spaces table columns are unlabeled; the column order is inferred from About-text corroboration (see source_uncertainty_notes.md); every govilnius-sourced capacity carries needs_human_verify.
11. **Prices** — only Vilnius Town Hall prints a rate (EUR 194/h Chamber Hall and the full price list); every other venue is quote-on-request or unknown. The AI Summit ticket figures are client-rendered on ai.lt.
12. **City-level local requirements** — working language, alcohol-licence route and food-registration rule have no capture this run; declared unknown in local_requirements.json (venue-level lines are captured and quoted).
13. **Web3/data communities** — meetup.com pages are client-rendered shells; no Vilnius data-science group captured; Imaguru Vilnius contact/address unknown.
14. **Photos** — view kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane); HTTP statuses best-effort live-checked (0 = check failed).
15. **Transit/accessibility** — several venues print neither a station nor an accessibility statement; each carries an explicit question plus a declared gap in its record (Regus Old Town is the exception: wheelchair-accessible + near main train/bus stations printed).
16. **PyCon Lithuania 2027** — organiser page prints 'Autumn 2027' (no exact date) vs aggregator '28 Apr 2027'; excluded from events.json with the conflict recorded.
## Counts (each asserted number names its file)

- Venue records: 20 (`venues/*.json`, 20 in `venues.raw.json`; closed: 0 — `venues.closed.json` note). Clusters: old-town 11, naujamiestis 4, snipiskes 2, adjacent 3 (`candidates.json`).
- Coordinates from saved geocoder responses: 19 of 20 (`captures/geo/*-nominatim.json`; unsourced pins: 1 — AIRINN, no Nominatim results).
- Venues with a printed price converted at the dated FX rate: 1 (`venues.raw.json` estimated_cost_usd; FX 1.07961 EUR->USD, `captures/venues/fx-eur-usd-2026-12-13.json`, time_last_update_utc Sun, 13 Dec 2026 00:02:32 +0000) — Vilnius Town Hall (Chamber Hall).
- Communities: 7 (`communities.json`), all with contact routes.
- Dated 2027 events: 4 (`events.json`) + 4 excluded sources declared.
- Calendar rows: 19 (`calendar_conflicts.json`: 12 US public_holiday_on_candidate_weekday + 7 LT:vilnius school_break); holiday interaction 12 US public rows + 7 LT:vilnius school rows verbatim (`holiday_2027.json`).
## Sources

- Event sources (checked every time, captured 2026-12-13): miragather.com, miragather.com/?tab=side, miragather.com/ai, aitinkerers.org/all_cities, luma.com/decentralized_ai_events?period=past — all under `captures/discovery/`.
- Venue primary captures: `captures/discovery/` (go Vilnius venue pages, town hall, Artis, cvent Regus, Cyber City, SIMBIOCITY, AltSpace, vu.lt, Talent Garden, Imaguru) — see `venue_discovery_log.md`.
- Geo: `captures/geo/<slug>-nominatim.json` + `captures/geo/capture_manifest.tsv`.
- FX: `captures/venues/fx-eur-usd-2026-12-13.json` (open.er-api.com).
- Registry (read-only): `/home/joe/.hermes/skills/plan-event/references/school_holidays.json` — layers `US` (public) as printed; school authority: `references/holiday-fragments/lt-vilnius.json` (approved fragment, card t_b4beea8c).
