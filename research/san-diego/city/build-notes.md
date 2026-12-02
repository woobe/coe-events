# San Diego store build — what was run

Build date 2026-12-02. Research bundle `research/san-diego/2027` (approved round
2: 30 venues, all shortlist_ready, 0 lead, 0 eligible, 0 closed), city slug
`san-diego-ca-us`. No commit, push or `memory_bank.md` edit in this card; the
manager publishes.

## Prerequisite: the skill profile

The layers card already carried `US-CA:sdusd` in
`references/editions/school_holidays-9be2c344.json` (86 scopes, 957 rows, 207
coverage), `SCOPE_PUBLIC_AUTHORITIES["US-CA:sdusd"] = ("US", "US-CA")`, the
`ca-sdusd` completeness shape and `tests/test_sdusd_holiday_rebuild.py`. This
card added the build-side pieces:

- `references/cities.json` — `san-diego-ca-us` record (United States, USD,
  `America/Los_Angeles`, English primary, 50 km metro radius, whole-2027
  planning window, six search aliases), 38 → 39 records.
- `scripts/validate_schema.py` — `CITY_SCHOOL_HOSTS["san-diego-ca-us"] =
  "US-CA:sdusd"`.
- `scripts/city_calendar.py` — `SPANS_AUTHORITIES["US-CA:sdusd"] = "San Diego
  Unified School District"`, so the host tab prints the board name.
- `scripts/city_page.py` — the `san-diego-ca-us` page profile (US layered
  calendar, five tabs US/UK/Canada/Germany/Ireland, lead labels, capacity and
  window evidence, store-derived holiday note, closed-venue table, map centre
  `[-117.1611, 32.7157]` at zoom 11.2).

## Pipeline (reproducible)

1. `build/make_reviewed_inputs.py` → `build/reviewed-inputs.converter.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations:
   * the 30 `building` Nominatim pins map to store precision `building`; each
     claim's `source_url` is the recording's own `geo_source` query and the
     locator names the saved `captures/geo/addr_*.json` response;
   * `declared_gaps` are 17 prose strings → `{kind, text, verified_at}`;
   * photo `alt` nulls become "" (no placeholder text ships as alt);
   * `local_requirements` arrived as two dated claim objects (alcohol, food).
     `verified_at` was copied from each entry's own `checked_on` (the store's
     claim contract names that field `verified_at`; no date invented), and the
     third required claim, **language**, was built from the City of San Diego's
     own site translation widget on the Casa del Prado page: header "Select
     Language" reveal lists 22 languages, footer "Powered by Google Translate |
     Translation Disclaimer". The value is a site-language observation about
     the City's own pages and never binds a privately hired room;
   * `holiday_registry` prose keys (`public_jurisdiction_id`, both comparison
     ids, `edition_note`) move into `notes`; only `host_jurisdiction_id` stays;
   * `event_context` row counts move into `notes`; the converter builds the
     paired brief from `city_input.json` (50 pax, 8 h fallback, 12 h preferred,
     09:00 start);
   * `sources` gain titles from the capture index, `checked_on` 2026-12-02 and
     `check_status`; the county temporary-events path returned a 404 body at
     access, so it is stored `failure_404`, never `checked`.
2. Conversion against the pinned edition `school_holidays-9be2c344`
   (SHA-256 `9be2c344…`, 86 scopes, 957 holiday rows, 207 coverage rows — the
   live registry's own bytes, which carry the corrected SDUSD February 2028
   verification question):

       research_to_city_run.py --bundle research/san-diego/2027 \
         --reviewed-inputs build/reviewed-inputs.converter.json \
         --registry …/school_holidays-9be2c344.json --out-dir build \
         --updated-at 2026-12-02T20:30:00Z \
         --run-id run-20261202-san-diego-ca-us-b1

   → 30 venues, 7 events, 11 communities, 56 sources.
3. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json` → 30 venue records, loss check
   clean, `noop=false`.
4. `prune_holidays.py` — backs up `city.pre-holiday-prune.json`, keeps the 32
   comparison ids plus `US-CA:sdusd`, and writes `holiday-supplement.json`. The
   sidecar carries 23 holiday rows / 3 coverage rows; `US` and `US-CA` are
   already members of the 32-id base, so the union is **33 scopes**, not 34.

## Holiday layer: 33 scopes / 367 rows / 91 coverage

- Scopes: **33** = 32 comparison ids + `US-CA:sdusd`; host scope
  `US-CA:sdusd`.
- Rows: **367** = 344 base + 23 `US-CA:sdusd` (`US`'s 12 federal rows and
  `US-CA`'s 18 California rows are inside the 344).
- Coverage: **91** = 88 base + 3 `US-CA:sdusd`.
- Every `holiday_registry` count equals its array: 367/367 holidays, 91/91
  coverage, 33 ids, base 32, base rows 344, base coverage 88, host rows 23,
  host coverage 3, supplement digest and edition digest match.

### Against San Francisco

| | San Francisco | San Diego |
|---|---|---|
| Edition | `school_holidays-e37cb4cc` | `school_holidays-9be2c344` |
| Scopes | 34 | 33 |
| Holiday rows | 392 | 367 |
| Coverage rows | 83 | 91 |
| Host lane rows / coverage | US 12/1 + US-CA 24/4 + SFUSD 6/3 = 42/8 | US 12/1 + US-CA 18/3 + SDUSD 23/3 = 53/7 |

The 25-row / 8-coverage difference is three things, none of them a date
dispute:

- **Base generation.** SF pinned the v2.22-era 36-ID union and carries 34
  scopes; the current 32-id base swaps SF's twelve Asian/European/Thai scopes
  (`AT`, `AT:vienna`, `CZ`, `CZ:prague`, `JP`, `JP:tokyo`, `KR`, `KR:seoul`,
  `PL`, `PL:mazowieckie`, `TH`, `TH:bangkok`) for ten newer ones (the seven
  Quebec boards, `DE`, `US-NY`, `US-NY:nyc`). Net −2 scopes, but those Asian
  scopes were the dense lanes (DE-BE 25, DE-BY 26, IE 25, KR 21, TH 18, JP 18).
- **California lane.** SF's store keeps 24 US-CA rows because it folds the 2027
  Superior Court holiday schedule (six extra rows) into the state layer; the
  pinned edition's US-CA slice is 18 rows, which is what SD carries.
- **School lane.** SDUSD publishes a whole-year calendar (23 rows: winter, MLK,
  two Presidents Day observance days, two non-instructional days, spring,
  Memorial, Juneteenth observed, summer complement, Independence observed,
  Labor, Veterans plus 12 November, Thanksgiving, winter, and the 2028 tail)
  where SFUSD's store carries its six breaks. More rows, same kind of claim.

### The spring-break difference

- **SFUSD 2027-28 Spring Recess: 24–31 March 2028.**
- **SDUSD 2027-28 Spring Break: 27–31 March 2028** — the district's grid marks
  Monday–Friday 27–31 March 2028 as a contiguous NI block and prints no break
  name in the grid; the label follows its own 2026-27 Family Resource Guide,
  so the row is flagged `needs_human_verify`. SDUSD's break starts three
  calendar days later on the Monday and ends the same day.
- The 2026-27 pair also differs: SFUSD 26 March–2 April 2027, SDUSD 29 March–2
  April 2027.

## Gates

- `city_store.py --check city.json --registry …/school_holidays-9be2c344.json`:
  **OK** (schema city-store/1, 30 venues).
- `prune_holidays.py --check`: **OK** — holidays_pruned, coverage_pruned,
  jurisdiction_ids, base_ids_32, host_rows, host_coverage, supplement_digest,
  edition_digest all equal (367/367, 91/91, 33 ids, base 344, base coverage 88).
- `school_completeness.py --store …`: **PASS**, owned scope `US-CA:sdusd` shape
  `ca-sdusd`: expected 4 / present 4 / declared 0 / gaps 0. Three
  comparison-lane diagnostics remain the same base gaps every six-layer store
  carries (GB-ENG:camden summer, GB-NIR summer, US-NY:nycps summer).
- `holiday_gloss_lint.py`: **PASS** — 0 non-Latin labels.
- `city_page.py --store … --out summary/san-diego-summary.html
  --school-completeness` → 1,618,791 bytes, sha256 `a0faf067…`. A render to a
  scratch path is byte-identical (`a0faf067…`), so the render is deterministic.
  This page is built on the corrected calendar engine (card `t_a9b053f5`,
  `_spans_period_base` keeps the longest component's name): the 27 May–8 August
  2027 SDUSD bar now reads **Summer Break**. Its three one-day SDUSD closures
  (Memorial Day 31 May, Juneteenth observed 18 June, Independence Day observed
  5 July) stay merged into that period and appear only as variants — the
  approved alternative in `t_a9b053f5`, chosen because excluding single-day rows
  would also split Austin's and Singapore's correct bars.
- Manifest: `san-diego` entry (region `north-america`, country `us`), status
  still `planned`; both digests equal the delivered files (store `0b9a8976…`,
  page `a0faf067…`). The status flip and the index render are manager-owned
  (2026-12-02 20:38 ruling, restated in review round 1 as F2).
- `city_index.py --check`: **ok**. The rendered index currently shows **11
  North America cities** because Denver was published in the meantime; San Diego
  is not in it yet. Flipping this entry to `published` and re-running
  `city_index.py --site-root .` makes it 12.
- Label gate `tests/calendar_label_gate.py --input-page
  summary/san-diego-summary.html --city san-diego-ca-us`: **0 red**.
  `labels: expected=59 painted=59 red=0
  forms={'full': 57, 'marker': 13, 'short': 2, 'omitted': 1}`; key parity
  store=41 page=41; G1/G2/G3/G4/G5/G6 GREEN; data gap named by the gate: no
  office-only closure rows in the store. The gate derives its expected labels
  from the page payload, so a payload-vs-store name mismatch is invisible to it;
  the `us-28` name is checked against the store row by hand here and by the
  `t_a9b053f5` audit of all 38 pages.
- `tab_label_lint.py`: **OK** — `US | UK | Canada | Germany | Ireland`.
- `tests/test_sdusd_holiday_rebuild.py` + `tests/test_city_page.py`: 128
  passed.

## Page shape

- Tabs: `US` (host), `UK`, `Canada`, `Germany`, `Ireland` — five, because a US
  city replaces its own comparison tab rather than repeating it.
- The US layer prints federal rows, California rows, San Diego Unified student
  holidays and breaks, and the seven 2027 city events.
- Closed venues table: **zero rows** — the bundle records no closed venue, so
  the section says none was recorded and no record is deleted or invented.
- Page audit: `lang="en"`, one `h1`, every image carries `alt` (0 missing),
  226 external anchors all `target="_blank"`; 225 carry
  `rel="noopener noreferrer"` and the one exception is the vendored MapLibre
  attribution link, closed table caption present.

## Disk

- `/` overlay 127G, 102G used, 20G available (85%); `/home/joe/data` 932G,
  461G used, 472G available (50%) after `cleanup-small-volume.sh`.
