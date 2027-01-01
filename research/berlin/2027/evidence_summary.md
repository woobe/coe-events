# Berlin 2027 R1 — evidence summary

Generated 2026-12-13 by jnr-research (task t_84d27185). Calendar 2027 only; no date recommended.

## Declared gaps (for a reader)

1. **aitinkerers.org/all_cities** — Cloudflare challenge shell (HTTP 403, "Just a moment..."); no berlin-de rows visible. Capture kept: `captures/discovery/aitinkerers-all-cities.html`.
2. **luma.com/decentralized_ai_events?period=past** — past-events list is client-rendered; the capture prints 8 past-event start timestamps but no event names or venues, so the owner's own past event names and venues are unknown from it. Capture kept: `captures/discovery/luma-decentralized-ai-past.html`.
3. **Venue street addresses** — the eventinc room pages (Meeet Mitte Pavillon, Stuhlkreis Mitte, Spielfeld rooms, König Galerie St. Agnes, The Wardrobe, Logenhaus, Meeet Wilmersdorf Pablo) print no street address; Nominatim name queries failed for Stuhlkreis, Spielfeld, König Galerie and The Wardrobe (pins unsourced), and resolved house nodes for Meeet-Mitte (Chausseestraße 86) and Meeet West (Konstanzer Straße 15). Logenhaus district conflict (eventinc: Wilmersdorf; Nominatim: Mitte/Spandauer Vorstadt) recorded, not resolved.
4. **Rollbergkiez space (eventlocations.com)** — HTTP 403 on 2026-12-13 (jina reader fallback also 403); every field unknown; kept as a lead with the 403 shells on disk.
5. **Prices** — no base rental figure printed for Betahaus, Forum Factory (both rooms), Techspace (from-price only), Stuhlkreis (example calculation only), Spielfeld rooms (add-on lines only), König Galerie, The Wardrobe, Logenhaus (add-on lines only), Meeet rooms, Pulsraum, Heimathafen, Colonia Nova (on request), Neuland, c-base, Rollbergkiez. Sophia Panoramaraum prices carry "Stand 01/2023" (stale).
6. **City-level local requirements** — Berlin alcohol-licence route, food-registration rule and working-language convention have no capture this run; declared unknown in `local_requirements.json` (venue-level lines are captured and quoted).
7. **Web3/data communities** — meetup.com group pages captured as client-rendered shells (title "Bending Spoons"); member counts/cadence/venues unknown except Global AI Berlin (1,921 members in capture).
8. **Photos** — view kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane); HTTP statuses best-effort live-checked on 2026-12-13 (0 = check failed).
9. **Transit/accessibility** — several venues print neither a station nor an accessibility statement; each carries an explicit question plus a declared gap in its record.
10. **Discovery gaps** — Block 1 Eventhalle, East Side Gallery, Checkpoint Charlie, LAELIA, SATELLITE OFFICE, Factory Berlin: search snippets only, no venue capture this run (dispositions in `candidates.json`). spacebase.de and hermiete.de answered 000 (connection failure); tagvenue 404; regus 961-byte shell.

## Counts (each asserted number names its file)

- Venue records: 22 (`venues/*.json`, 22 in `venues.raw.json`; closed: 0 — `venues.closed.json` note).
- Coordinates from saved geocoder responses: 16 of 22 (`captures/geo/*-nominatim.json`; unsourced pins: 6).
- Venues with a printed price converted at the dated FX rate: 6 (`venues.raw.json` estimated_cost_usd; FX 1.07961 EUR->USD, `captures/venues/fx-eur-usd-2026-12-13.json`, time_last_update_utc Sun, 13 Dec 2026 00:02:32 +0000).
- Communities: 12 (`communities.json`), all with contact routes.
- Dated 2027 events: 6 (`events.json`) + 3 excluded sources declared.
- Holiday interaction: 19 public-holiday 2027 rows + 14 Berlin school-break rows, verbatim (`holiday_2027.json`); 26 calendar conflicts (`calendar_conflicts.json`).

## Sources

- Event sources (checked every time, captured 2026-12-13): miragather.com, miragather.com/?tab=side, miragather.com/ai, aitinkerers.org/all_cities, luma.com/decentralized_ai_events?period=past — all under `captures/discovery/`.
- Venue primary captures: `captures/venues/<slug>/` (official pages, venuu, eventinc, placces, degewo PDF).
- Discovery/aggregator captures: `captures/discovery/` (eventinc listing + pages 2-4, venuu listings, event.com.de, regus shell).
- Geo: `captures/geo/<slug>-nominatim.json` + `captures/geo/capture_manifest.tsv`.
- FX: `captures/venues/fx-eur-usd-2026-12-13.json` (open.er-api.com).
- Registry (read-only): `/home/joe/.hermes/skills/plan-event/references/school_holidays.json` — layers `DE` and `DE-BE` as printed.
