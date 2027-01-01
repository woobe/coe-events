# Zurich 2027 R1 — evidence summary

Generated 2026-12-14 by jnr-research (task t_dd3f4bc7). Calendar 2027 only; no date recommended. R1 fix round applied 2026-12-14 (reviewer round-1 findings 1-5 corrected in one pass; gates re-run).

## Declared gaps (for a reader)

1. **Currency vs the brief.** The task brief says "Prices in EUR", but every Zurich venue prints **CHF**. Printed figures are recorded verbatim in CHF with the dated city FX rate (CHF->USD 1.159533, `captures/venues/fx-chf-usd-2026-12-14.json`, time_last_update_utc Mon, 14 Dec 2026 00:02:31 +0000) and the converted USD. An EUR->USD rate (1.07884, same date) is also captured for completeness.
2. **Zurich cantonal public holidays are not in the registry.** The approved `CH:zurich` layer is **school-only** (no `CH:zurich` public parent was added by fragment card t_1a848324). The Stadt Zürich ICS/PDF print cantonal feiertage (Berchtoldstag 2 Jan, Stephanstag 26 Dec, etc.), but they are not registry rows — declared as a gap, not copied as holiday rows.
3. **Christmas-break end-date discrepancy.** The Stadt Zürich Volksschule print (ZUR-SCH-01 ends 1.1.2027; ZUR-SCH-10 ends 31.12.2027) differs by one day from the canton Mittelschulen table (ends 2.1.2027 / 1.1.2028). Carried as verification questions on ZUR-SCH-01 and ZUR-SCH-10, not silently merged.
4. **aitinkerers Zurich events are 2026-dated only.** `zurich.aitinkerers.org` is a real page (HTTP 200, not a challenge shell this run) but its schema.org events are dated 2026 (e.g. 2026-07-01, 2026-04-09); no organiser-dated 2027 Zurich event appears.
5. **luma past-events list is client-rendered.** `luma.com/decentralized_ai_events?period=past` (HTTP 200, 122,006 bytes) carries 0 Zurich mentions; the owner's own past event names/venues are not visible as rows.
6. **Venue prices.** 12 of 22 venues print no usable room rate (cost unknown — request a written quote); the 10 priced venues carry printed figures, currency, FX rate/date and converted USD. Some printed CHF figures (Satellite, Giesserei, Headsquarter, Impact Hub, Bluelion) lack a clear single room-day-rate context and are recorded as cost-unknown with the figures quoted.
7. **Coordinates.** All 22 venues have a saved Nominatim response (`captures/geo/*-nominatim.json`); 0 unsourced pins. Precision tiers vary: address-level where the street address is printed (most — including StageOne, whose page prints "Elias Canetti-Strasse 146" / "CH-8050 Zürich", and Z.ONE, whose page prints "Leutschenbachstrasse 95, 8050 Zürich"); venue-name-level for EMA House (street address not printed in the capture); locality-level for Spacebase Oerlikon. StageOne discrepancy: the saved Nominatim name-geocode resolved "146, Birchstrasse" while the page prints Elias Canetti-Strasse 146 — recorded as a verification question; the pin follows the saved Nominatim response.
8. **Transit / accessibility.** Several venues print neither a station nor an accessibility statement; each carries an explicit question plus a declared gap in its record (`access_issues`, `transit.question`).
9. **Photos.** View kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane); HTTP statuses were not live-checked in this run (0 = not checked).
10. **Community member counts / cadence.** Meetup group pages are captured; member counts come from the capture text; cadence and co-host policy are unknown where not printed.
11. **City-level local requirements.** The Zurich/Kanton Zürich working-language, alcohol-licence and food-registration rules have no capture this run; declared unknown in `local_requirements.json` (venue-level food/drink lines are captured and quoted).
12. **Blocked / soft-failure sources.** LanguageMasters room-rental page HTTP 404 (soft-404 shell kept); Naboo HTTP 429 (rate-limit shell kept); Spacebase raw capture HTTP 202 challenge shell — an `r.jina.ai` reader fallback returned the listing text (kept beside the shell).
13. **memox hire window / seated layout / room size.** The HireSpace capture prints "Up to 50" and "From CHF 2,000 / Minimum Spend" (plus the embedded capacity:50 space JSON) but no hire window, seated wording, boardroom/theatre layout or room size — the booking widget is client-rendered. Window, seated capacity, layout and size are recorded as unknown with verification questions on the record.

## Counts (each asserted number names its file)

- Venue records: **22** (`venues/*.json`, 22 in `venues.raw.json`; closed: **0** — `venues.closed.json` note).
- Coordinates from saved geocoder responses: **22 of 22** (`captures/geo/*-nominatim.json`; unsourced pins: **0**).
- Venues with a printed price converted at the dated FX rate: **10** (`venues.raw.json` `estimated_cost_usd`; FX CHF->USD 1.159533, `captures/venues/fx-chf-usd-2026-12-14.json`, time_last_update_utc Mon, 14 Dec 2026 00:02:31 +0000).
- Communities: **10** (`communities.json`), all **10** with contact routes.
- Dated 2027 events: **7** (`events.json`) + **5** excluded sources declared (`events.json` `excluded_sources`).
- Holiday interaction: **1** CH federal public-holiday 2027 row + **10** CH:zurich school-break rows, verbatim (`holiday_2027.json`); **3** holiday-interaction rows (`calendar_conflicts.json`).
- Shortlist: `venues.shortlist.json` generated by `score_venues.py`, **md5 4cd92fb632a4d1dbc1f31b6fa06b8e82** (fix-round regeneration after four venue records corrected; previous md5 8d6a038dab882de360a92d2271674235 — the scorer embeds the corrected raw rows wholesale); validator (`validate_schema.py venue venues.raw.json`) **exit 0, 22 rows**; tiers eligible **0** / shortlist_ready **1** / lead **21**. Top selectable: Tessinerplatz (score 0.7493, shortlist_ready).

## Cluster split (from `venues.raw.json` notes)

- Old Town (incl. Old Town/City, Old Town edge): **5**
- Enge / Seefeld: **7**
- Oerlikon: **7**
- Zurich West (incl. Unterstrass) — adjacent, outside the three named clusters: **3**

## Sources

- Event sources (checked every time, captured 2026-12-14): miragather.com, miragather.com/?tab=side, miragather.com/ai, aitinkerers.org/all_cities + zurich.aitinkerers.org, luma.com/decentralized_ai_events?period=past — all under `captures/discovery/`.
- Venue primary captures: `captures/venues/<slug>/` (official pages, eventbutler, workin.space, hireSpace, eventlokale,raum.reformiert-zuerich, zuerich venues, seatsmatch).
- Discovery/aggregator captures: `captures/discovery/` (eventbutler Zurich list, workin.space Zurich list, zuerich.com event venues).
- Community captures: `captures/communities/` (meetup group pages, cryptomondayszurich.ch, swissgamehub.com, impacthub.ch).
- Geo: `captures/geo/<slug>-nominatim.json` + `captures/geo/capture_manifest.tsv`.
- FX: `captures/venues/fx-chf-usd-2026-12-14.json` and `captures/venues/fx-eur-usd-2026-12-14.json` (open.er-api.com).
- Registry (read-only): `/home/joe/.hermes/skills/plan-event/references/school_holidays.json` — layers `CH` and `CH:zurich` as printed; the frozen edition that holds the CH:zurich rows is `references/editions/school_holidays-a7ca434d.json` (sha256 a7ca434d6b1a00b0451a232dbcc61a4f25e04596e2ffe1eacade7e649fb60f8e), per `references/holiday-coverage-ledger.json` `registry_edition`.