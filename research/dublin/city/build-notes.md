# Dublin city store build — Run B Phase 2b

Build run: 2026-12-06 UTC. City slug `dublin-ie`. Research bundle `research/dublin/2027` (21 assessed venues, 18 communities, 8 dated calendar rows); run id `run-20261205-dublin-ie-b1`. No git commands, no change to approved `reviewed-inputs.json`, and no memory-bank edit in this card. The manager owns publishing.

## Pipeline

1. `build/prepare_reviewed_inputs.py` reads `research/dublin/2027/reviewed-inputs.json`, `venues.raw.json`, and the reviewer-approved `local_requirements.json`, writing only `build/reviewed-inputs.build.json`.
   - The 21 `venue_coordinates` entries derive from each raw venue's own recorded geocode evidence. Each claim quotes the recorded `geo_tier` text verbatim and carries that record's own geocode URL and access date. No coordinates were altered or newly geocoded.
   - Tier mapping is conservative: campus-wide and postcode-centroid evidence -> `area`; explicitly street-level evidence -> `street`; other named/building/listing pins -> `building`; no `exact_venue` points. This retains at most the location precision stated in the record. Coordinate tier counts: 15 building, 2 street, 4 area.
   - The manager-approved `research/dublin/2027/local_requirements.json` claims (language, alcohol, food, insurance; verified 2026-12-05) are copied into the build input unchanged. The approved reviewed-input file itself remains untouched.
   - Event context: the shared converter injects a global 12-hour preferred window; after conversion, `build/normalize_seed_event_context.py` checks the approved Dublin brief and seed base values (`duration_hours=8`, `start_local=09:00`) and removes only `preferred_duration_hours` and `preferred_end_local` from the Dublin seed. The final store therefore uses `fallback_end_local=17:00` with no preferred-duration claim. This is a Dublin-local generated-seed normalization; it does not alter the shared converter or approved input.
   - Photos are omitted: no reviewed photos are supplied by the approved input; no photo is invented. The converter carries only reviewed photos.
   - The summer-2027 gap remains explicit: Ireland does not standardise summer holidays, and no summer end date is asserted.
2. Registry edition verification: `references/editions/school_holidays-eee7c8a6.json`, SHA-256 `eee7c8a67f906002140b00a84878d7c5f31d9257727e3d9283b9105c17239753`. It contains 25 `IE` holiday rows and 8 `IE` coverage rows; `IE` exists and `IE:dublin` does not. No registry row was edited or fabricated.
3. Conversion command:
   `python3 ~/.hermes/skills/plan-event/scripts/research_to_city_run.py --bundle research/dublin/2027 --reviewed-inputs research/dublin/city/build/reviewed-inputs.build.json --registry ~/.hermes/skills/plan-event/references/editions/school_holidays-eee7c8a6.json --out-dir research/dublin/city/build --run-id run-20261205-dublin-ie-b1 --updated-at 2026-12-05T23:00:00Z`
   Result: 21 venues, 8 events, 0 shells, 18 communities, 58 sources.
4. Merge command:
   `python3 ~/.hermes/skills/plan-event/scripts/city_store.py --merge-run research/dublin/city/build/city-run.json --store research/dublin/city/build/seed.json --out research/dublin/city/city.json --report research/dublin/city/build/merge-report.json --registry ~/.hermes/skills/plan-event/references/editions/school_holidays-eee7c8a6.json --updated-at 2026-12-05T23:00:00Z`
   Result: refresh, `noop=false`, loss check clean, zero conflicts. Store carries 21 venues (14 `open`, 7 `lead`; 0 `closed`, 0 `eligible`), 18 communities and 8 events.
5. `prune_holidays.py` saves `city.pre-holiday-prune.json` and `holiday-supplement.json`. The 32 comparison IDs include `IE`; the host scope is also `IE`, so it is already represented among those IDs. The host rows are copied verbatim into the supplement and are also counted among the store's 344 total holiday rows / 88 coverage rows (319 other-base holiday rows + 25 IE host rows; 80 other-base coverage rows + 8 IE host rows). The final store lists the comparison IDs once, not a duplicated `IE` scope.
6. Re-merge noop proof used the same fixed `--updated-at` and wrote only to profile scratch. Report says `noop=true`, no conflicts; SHA-256 is identical for the store and replay: `cb994a5d1da9c3befd0eaeeca345b35e81f222d234b9e7efe0e51d11afa363d7`.

## Gates

- `python3 ~/.hermes/skills/plan-event/scripts/city_store.py --check research/dublin/city/city.json --registry ~/.hermes/skills/plan-event/references/editions/school_holidays-eee7c8a6.json` — **OK**, schema `city-store/1`, 21 venues.
- `python3 research/dublin/city/prune_holidays.py --check` — **all checks OK**: pruned holiday and coverage counts, jurisdiction IDs, 32 base IDs, host row/coverage accounting, supplement digest and edition digest.
- Re-merge noop — **`noop=true`, byte-identical** (SHA-256 `cb994a5d1da9c3befd0eaeeca345b35e81f222d234b9e7efe0e51d11afa363d7` for both files).
- `python3 ~/.hermes/skills/plan-event/scripts/holiday_gloss_lint.py research/dublin/city/city.json` — **PASS**, 0 non-Latin holiday labels, all glossed.
- `python3 ~/.hermes/skills/plan-event/scripts/school_completeness.py --store research/dublin/city/city.json --city dublin-ie` — **PASS**, owned scope `IE` has 4 expected / 4 present / 0 gaps. Three existing comparison diagnostics (`GB-ENG:camden`, `GB-NIR`, `US-NY:nycps` summer) remain reported as comparison-lane gaps; they do not affect the city verdict.

## Outputs

- `city.json` — canonical merged and pruned city store.
- `city.pre-holiday-prune.json` — pre-prune store backup.
- `holiday-supplement.json` — IE host layer from the pinned edition.
- `prune_holidays.py` — Dublin-local prune/check helper; Paris's helper is hardcoded to Paris and is read-only.
- `build/prepare_reviewed_inputs.py`, `build/normalize_seed_event_context.py`, `build/reviewed-inputs.build.json`, converter seed/run/report, merge report.

No broad test suite was run; this data-build card's pipeline and all requested data gates were run. No city page render or publishing was performed. Residual risk: coordinate precision-tier judgments are conservative and documented from each source record's own tier wording for reviewer verification.
