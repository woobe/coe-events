# Toronto store build — what was run

Build date 2026-12-02. Research bundle `research/toronto/2027` (approved round 4:
24 rooms, 20 shortlist_ready / 4 lead, 0 closed), city slug `toronto-ca`. No git,
no commit, no push, no `memory_bank.md` edit in this card; the manager publishes.

## Prerequisite: the skill profile

`references/cities.json` had no `toronto-ca` stub even though the city card is
planned in the manifest, so `build/add_city_stub.py` added it (Canada, North
America, America/Toronto, CAD, bilingual false, 50 km, whole-2027 window;
search keys are the resolver's own normalization; hub evidence from five pages
captured 2026-12-02). Three further edits were needed:

- `scripts/city_page.py` — the `toronto-ca` page profile (Canada layered
  calendar, five tabs Canada/US/UK/Germany/Ireland, closed-venue table with
  citations, capacity/window evidence, store-derived holiday note).
- `scripts/city_calendar.py` — display labels `CA-ON` → Ontario and
  `CA-ON:tdsb` → Toronto District School Board. Without them the host tab
  would print bare jurisdiction codes.
- `scripts/validate_schema.py` already mapped `CITY_SCHOOL_HOSTS["toronto-ca"]
  = "CA-ON:tdsb"`; `scripts/school_completeness.py` already mapped that scope
  to shape `canada3`. No edit needed.

## Pipeline (reproducible)

1. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the built file's `notes`:
   * `holiday_registry.public_jurisdiction_id` and `.edition_note` are prose the
     converter's strict schema rejects; both move verbatim into `notes`.
     `host_jurisdiction_id` is `CA-ON:tdsb`; `CA` is its national parent and
     `CA-ON` its provincial public and province-wide school layer.
   * `event_context` carries the FX block (CAD/USD at 0.701415, ECB
     2026-12-01) the converter does not accept, so it moves into `notes`; the
     paired brief is built from `city_input.json` (50 pax, 8 h fallback, 12 h
     preferred, 09:00 start).
   * 24 venue coordinates are built from `venues.raw.json` itself: 18
     `building`, 6 `street`. Nothing is promoted.
   * `declared_gaps` are 13 prose strings → `{kind:"evidence", text,
     verified_at}`. All 13 are carried unchanged.
   * `local_requirements` arrived as four prose sentences (alcohol, food,
     insurance, language). The three dated claims the store requires were built
     from captured pages:
     - **alcohol** — the Legends Lounge Tagvenue listing prints "No alcohol
       provided by the venue", "BYO alcohol allowed", "You can bring your own
       alcohol free of charge" and "Unavailable: Corkage fee for BYO alcohol";
       the AGCO page is the Ontario route. It is a BYO route, not a licence, so
       value state is `unknown` and no licence holder is asserted.
     - **food** — the same listing prints "In-house catering" and "External
       catering allowed". Catering is answered on 13 of 24 (8 outside_allowed,
       5 in_house_only) and unknown on 11; delivery unknown on all 24.
     - **language** — the City of Toronto civic-centres page and every captured
       operator page are English only; no page prints a translation service, so
       no interpreting claim is made.
   * `sources` (26 URLs) gain `checked_on: 2026-12-02` and `check_status`. The
     converter's run ledger ends at 45 (the mandatory event sources and the
     three claim pages are added once each).
2. Conversion against the pinned edition `school_holidays-3778bbbb`
   (SHA-256 `3778bbbb…`, 86 scopes, 957 holiday rows, 207 coverage rows —
   byte-identical to the live registry):
   `research_to_city_run.py --bundle research/toronto/2027
   --reviewed-inputs build/reviewed-inputs.build.json --registry
   references/editions/school_holidays-3778bbbb.json --out-dir build
   --updated-at 2026-12-02T18:30:00Z --run-id run-20261202-toronto-ca-b1`
   → 24 venues, 5 events, 9 communities, 45 sources.
3. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json --registry … --updated-at
   2026-12-02T18:30:00Z` → 24 venue records, loss check clean, `noop=false`.
4. `prune_holidays.py` — backs up `city.pre-holiday-prune.json`, keeps the 32
   comparison ids plus the three Canadian host scopes, and writes the registry
   block (no supplement).

## Holiday layer: 32 scopes / 344 rows / 88 coverage

- Scopes: **32** = the 32 comparison ids the other cities carry. Those ids
  already include `CA`, `CA-ON` and `CA-ON:tdsb`, so the six-layer set is
  exactly the base and no supplement is written — the same shape Montreal and
  Vancouver ship.
- Rows: **344** = 10 `CA` + 15 `CA-ON` + 7 `CA-ON:tdsb` + the other 29 base
  scopes.
- Coverage: **88**.
- Host scope: `CA-ON:tdsb`; `CA` is its national parent, `CA-ON` its
  provincial public and province-wide school layer.
- The 24 French-language rows the base carries (Québec boards' `Jour de l'An`,
  `Congé des Fêtes`, `Relâche scolaire`) are not drawn on the Toronto page
  because the host school lane is the city's own TDSB subtree; the rendered
  page carries no French holiday label at all, so no gloss is owed. Accented
  Latin never triggers the v2.48 non-Latin gloss rule.

### Against Boston

Boston (`boston-ma-us`) is 34 scopes / 358 holiday rows / 86 coverage. Toronto
is 32 / 344 / 88. Every difference is explained:

- **Scopes −2.** Boston's two Massachusetts scopes (`US-MA`, `US-MA:bps`) sit
  outside the 32 comparison ids, so Boston adds them and a hashed supplement.
  Toronto's three host scopes are already base members, so it adds nothing.
- **Rows −14.** Boston's base slice (from its older edition `6fa2f1a3`) is 339
  rows plus 19 Massachusetts rows = 358. Toronto's base slice in the current
  edition is 344 rows and there is no supplement: the edition adds five rows
  across the base, not fourteen.
- **Coverage +2.** Boston's 83 base coverage rows plus three Massachusetts rows
  = 86; Toronto's current-edition base slice is 88 (five more than Boston's
  edition) with no supplement.

Ontario's own breaks are named in the store: `CA-ON` carries **March Break
(mid-winter break) 15–19 March 2027**, Winter Break 21 December 2026–1 January
2027, Easter Monday 29 March 2027, Summer Break 1 July–31 August 2027 and the
20 December 2027–2 January 2028 winter break; `CA-ON:tdsb` carries the board's
own **Mid-Winter Break 15–19 March 2027**, Good Friday 26 March, Easter Monday
29 March and the 30 June–6 September summer span. **TDSB professional activity
days are board-set single days under R.R.O. 1990, Reg. 304 s. 2 (3.1): the
pinned edition carries the board's multi-day breaks and prints no PA-day rows,
so no PA-day date is asserted and none is inferred from an address or from
prose.**

## Closed venue

`research/toronto/2027/venues.closed.json` is an empty array. **The bundle has
no closed venues**, and no `lifecycle: closed` record exists in the store. The
closed-venue lane was searched: no captured operator page announced a closure.

## Review round 1 corrections (2026-12-02, after the artifacts review)

The rendered page failed review on two defects while the store passed; both are
fixed in the renderer and the page, and the store bytes did not move.

- **P1 — Ontario's province-wide school layer is now in the host school lane.**
  `spans_countries` gives a board host its own subtree plus the one province or
  state layer whose id exactly matches the host's family (`CA-ON` beside
  `CA-ON:tdsb`); sibling districts are never pulled in by prefix. The page's
  Canada tab now prints federal rows, Ontario public rows, the province-wide
  `CA-ON` school rows and the TDSB rows. The 15–19 March 2027 bar is
  **March Break**, merges the Ontario and TDSB records into one bar (both
  authorities in the details and in `variants`), and the scope sentence counts
  **12 recorded school rows from Ontario and Toronto District School Board**.
- **P2 — the printed access window is now painted.** This store records
  `fields.access_window.value` on 20 of 24 rooms and has no structured
  `programme_windows`; the `printed_access_window` profile flag carries that
  printed span into the paired access cell while the mark stays `?` (no 12 h
  programme claim). The 20 rooms show their printed text; only the four rooms
  with no recorded window keep `no published window`. The store's separate
  accessibility-statement gap (16 printed / 8 absent step-free, lift or
  entrance statements) is unchanged and is not the same count.

## Gates

- `city_store.py --check research/toronto/city/city.json` (pinned edition and
  the default live registry): **OK** (schema city-store/1, 24 venues).
- `prune_holidays.py --check`: every count equals its array — holidays_pruned,
  coverage_pruned, jurisdiction_ids, base_ids_32, host_in_base,
  host_rows_equal_base, host_coverage_equal_base, no_supplement,
  edition_digest all OK (344/344, 88/88, 32 ids, base 344/88).
- `school_completeness.py --store research/toronto/city/city.json`:
  **PASS** for the owned scope `CA-ON:tdsb` (shape `canada3`, 3 expected /
  3 present / 0 declared / 0 gaps). The ten base comparison diagnostics every
  six-layer store carries (ES:madrid/summer, GB-ENG:camden/summer,
  GB-NIR/summer, HU/autumn, IT:milano/summer, US-FL:mdcps/summer,
  US-MA:bps/summer, US-NY:nycps/summer and the two Vietnamese lunar-new-year
  rows) are diagnostics, not gating scopes.
- `holiday_gloss_lint.py research/toronto/city/city.json`: **PASS** (0
  non-Latin store labels; no French label renders on the page).
- `city_page.py --store … --out summary/toronto-summary.html --school-completeness`
  → 1,545,807 bytes, sha256
  `ef8badae573f5bde331c134ecd67ac43ab6a7d4fd2b0c227d711c611a1ce4612`.
- Manifest: the Toronto entry stays `status: planned` in this card per the
  manager's review-round instruction; only both digests are repinned (store
  `7ccd40fb…`, page `ef8badae…`). The manager sets the status at publish. The
  file's original one-space indentation and byte layout are preserved; no other
  city's entry is touched.
- `city_index.py --site-root .` then `--check`: **ok — every input agrees and
  both pages are current**; live manifest 39 records / 31 published, **North
  America 8 published** because Toronto is still `planned`. On publish the
  Toronto card links `summary/toronto-summary.html` (20 venues) and North
  America becomes nine. The earlier handoff's 34/30 and “nine cities” were
  stale against this live manifest.
- Label gate `tests/calendar_label_gate.py --input-page
  summary/toronto-summary.html --city toronto-ca --store
  research/toronto/city/city.json`: **0 red**.
  `labels: expected=38 painted=38 red=0
  forms={'full': 37, 'marker': 5, 'short': 2}`;
  key parity store=22 page=22 missing=0 extra=0; G1/G2/G3/G4/G5/G6 GREEN,
  G4 asserted with five merged bars (`canada-12`, `canada-13`, `canada-15`,
  `canada-16`, `canada-17`, two variants each). Data gaps named by the gate:
  no office-only closure rows; no recorded span in 2027-04.
- `grep 'data-gloss="missing"' summary/toronto-summary.html` → **0**.

## Page shape

- Tabs: `Canada` (host), `US`, `UK`, `Germany`, `Ireland` — five, because a
  Canadian city replaces its own comparison tab rather than repeating it.
- The Canada layer prints federal rows, Ontario rows (Family Day, March Break,
  Easter Monday, Thanksgiving), TDSB school rows and the five 2027 city events.
- Closed venues table: none. The profile states that no Toronto venue was
  evidenced as closed.
- Page audit: `lang="en"`, one `h1`, every image carries `alt` (38 images),
  three table captions, skip link present.

## Disk

`df` after the build: `/` (overlay) 102 G used, **20 G available**, 84 %;
`/home/joe/data` 455 G used, 477 G free. `cleanup-small-volume.sh` was run.
