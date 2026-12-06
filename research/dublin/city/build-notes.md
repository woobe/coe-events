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

## Photo verification + summer-2027 gap update (card t_1880f02f, 2026-12-06)

**Job 1 — summer 2027 school holidays (existing Ireland data, no new dates).** The
store already carries the IE summer-2027 rows from the pinned registry edition
(`school_holidays-eee7c8a6.json`, SHA-256 `eee7c8a6…`): *Summer 2027 indicative range
(post-primary)* 2027-06-05..2027-08-22 and *(primary)* 2027-07-01..2027-08-22, alongside
the other 23 IE rows (25 IE rows total). What was stale was the declared `school_calendar`
gap text, which still claimed summer 2027 was unasserted and that no registry layer had
been installed. The gap text was rewritten (verified_at 2026-12-06) to state precisely
what remains open: the standardised 2027 breaks are carried; the summer break is shown as
the registry's indicative ranges; only school-specific precision remains open (the
Department does not standardise exact summer start/end dates and directs families to
check with the school), so no per-school bound is asserted. No holiday row was added,
edited or removed; the re-merge noop and prune checks below confirm the holiday layer is
untouched.

**Job 2 — venue photos (visually verified, then wired in).** 136 photo candidates were
collected from the photos subtrees of `research/dublin/2027/venues/*.json` (17 venues with
candidates; 3 store venues have none). Dated liveness re-check 2026-12-06 (browser UA,
25 s cap): 136/136 HTTP 200. Every candidate was then visually verified with
`vision_analyze` — one call per image, opened and described before any verdict; local
copies were used for hosts that block the fetcher client (imma.ie returns 404 to the
fetcher despite 200 on liveness). Result: **119 allowed / 17 withheld**. Withholds: IFI
film posters and film stills (4), IMMA room-layout schematics (3), food-only shots (2),
3D renders (2: Spaces Dublin, Wood Quay), one truncated PNG withheld with evidence (IMMA
`Untitled-design-12.png` — HTTP 200 but the body ends after 96 IDAT chunks with no IEND
across 4 consistent retries), plus poster/banner/stock rejects. Ten verdict records had
URL transcription slips (separator/digit typos and one off-by-one URL block for IMMA
idx 64–68); the observed texts were re-verified against the downloaded local copies and
the URL fields corrected to the canonical candidate URLs before the store merge.

The 119 allowed records were emitted directly in the renderer's photo schema
(`verified` = the dated liveness result, `checked_on` = 2026-12-06, `licence` = the venue
record's rights text carried verbatim, `rights_basis`, `source`, `view_kind`,
`observed`/`reason` from the verdict) into `city.json`'s `photos` field (17 venues, 119
records, London-migration schema). The full verdict artifact is
`research/dublin/2027/photo-verdicts.json` (allowlist / withheld / meta). A new run entry
`run-20261206-dublin-ie-b2` was prepended and `updated_at` bumped; nothing else in the
store changed.

**Page.** `summary/dublin-summary.html` re-rendered from the updated store: the summer
2027 break renders in the calendar and the photo tiles render (109 `<img>` tags, 61
unique srcs, all from the allowlist, 0 withheld-URL leaks; the 48 `alt=""` images are the
renderer's documented decorative venue-thumb strips, gallery tiles carry alt text).

**Gate results (2026-12-06), all pass:**

- Deterministic double render — **byte-identical** (SHA-256 `397c1ef4…` both passes).
- html5lib — **0 parse errors**; tag census identical to the published page (the `tr`
  open/close delta is the pre-existing inline-JS artifact London documented).
- Label gate G1–G6 @1440/390 — **all GREEN** (spans=24, views=22, labels
  expected=44 painted=44 red=0; key parity store=24 page=24).
- `tab_label_lint.py` — **OK** (41 pages carry the approved short tab labels).
- Flag-day proof — **40/40 non-Dublin published cities unmoved**: every other published
  store re-renders byte-identical to its pinned `page_sha256` and every pinned
  `store_sha256` still matches; only Dublin moved, as expected.
- `city_store.py --check` — **OK** (schema `city-store/1`, 21 venues); `validate_store`
  on the edited store — **0 errors** (pinned edition and supplement digests re-verified).
- `prune_holidays.py --check` — **all 8 checks OK** (holiday layer untouched).
- `holiday_gloss_lint.py` — **PASS** (0 non-Latin labels).
- `school_completeness.py --store … --city dublin-ie` — **PASS**: owned scope IE
  4 expected / 4 present / 0 gaps. The three comparison-lane diagnostics
  (GB-ENG:camden, GB-NIR, US-NY:nycps summer) are unchanged from the build baseline.

**Digests (manifest repin is manager-owned; not done here):**

- store `research/dublin/city/city.json`: `29bbb4af2141b3905f8b69b14d1f6010d781e8439c34740631547ee507de23f9`
- page `summary/dublin-summary.html`: `397c1ef4c15586c1a019c3fb265eec88ce69b2ce9e3132795961993deb3a4e2d`
- verdicts `research/dublin/2027/photo-verdicts.json`: `9dfeecd6d24a56b976fc841cae44bef41fd747d648b6c6933226f87ab7232fb1`
