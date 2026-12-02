# Austin store build — what was run

Build date 2026-12-02. Research bundle `research/austin/2027` (approved round 3:
22 venues, 19 shortlist_ready / 3 lead / 0 eligible, 3 closed in their own
file), city slug `austin-tx-us`. No git, no commit, no push, no
`memory_bank.md` edit in this card; the manager publishes.

## Prerequisite: the skill profile

`references/cities.json` carried no Austin record, so the converter refused the
slug. `build/add_city_record.py` adds `austin-tx-us` — United States, USD,
`America/Chicago`, English only, 50 km metro radius, whole-2027 planning window,
and six search aliases — shaped exactly on Miami and Boston. `validate_schema.py`
already mapped `CITY_SCHOOL_HOSTS["austin-tx-us"] = "US-TX:austinisd"` and held
`US-TX:austinisd` in the scope union. Two skill edits were needed:

- `scripts/city_calendar.py` — `US-TX` → `Texas` in
  `SPANS_JURISDICTION_LABELS` and `US-TX:austinisd` → `Austin Independent School
  District` in `SPANS_AUTHORITIES`, so the host tab prints names, not scope
  codes.
- `scripts/city_page.py` — the `austin-tx-us` page profile (US layered calendar,
  five tabs US/UK/Canada/Germany/Ireland, lead labels, capacity and window
  evidence, store-derived holiday note, closed-venue table with citations).

`school_completeness.py` already carried the `tx-austinisd` shape `north4`.

## Pipeline (reproducible)

1. `build/make_reviewed_inputs.py` → `build/reviewed-inputs.converter.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the derived file's `notes`:
   * the 22 Census `address_range_interpolation` pins map to store precision
     `street`; each claim's `source_url` is the geocoder query built from the
     entry's own `query` string and the locator names the matched address and
     the saved response file;
   * `declared_gaps` are 19 prose strings → `{kind, text, verified_at}`;
   * photo `alt` values pass through (all are operator strings, so the null
     guard applies to none);
   * `local_requirements` arrived as four prose sentences (access, alcohol,
     food, insurance). The three dated claims the store requires were built
     from captured operator pages: alcohol from 800 Congress's info-specs page
     ("800 Congress does not allow events to provide their own alcohol" and
     "TABC certified bar staff are required to serve"), food from the same
     page's outside-catering clause, and language from the City of Austin AARC
     page's own sixteen-language translate widget. Each `value` stays inside
     its quote and names who it binds; the TABC licence and City of Austin
     food-permit lanes were not captured and remain named gaps;
   * `holiday_registry` prose keys (`public_jurisdiction_id`, `edition_note`)
     move into `notes`; only `host_jurisdiction_id` stays;
   * `event_context` row counts move into `notes`; the converter builds the
     paired brief from `city_input.json` (50 pax, 8 h fallback, 12 h preferred,
     09:00 start).
2. Conversion against the pinned edition `school_holidays-3778bbbb`
   (SHA-256 `3778bbbb…`, 86 scopes, 957 holiday rows, 207 coverage rows):

       research_to_city_run.py --bundle research/austin/2027 \
         --reviewed-inputs build/reviewed-inputs.converter.json \
         --registry …/school_holidays-3778bbbb.json --out-dir build \
         --updated-at 2026-12-02T18:10:00Z \
         --run-id run-20261202-austin-tx-us-b1

   → 22 venues, 6 events, 12 communities, 43 sources.
3. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json` → 22 venue records, loss check
   clean, `noop=false`.
4. `prune_holidays.py` — backs up `city.pre-holiday-prune.json` (86 scopes, 957
   rows, 207 coverage from the edition), keeps the 32 comparison ids plus
   `US-TX` and `US-TX:austinisd`, and writes `holiday-supplement.json` (40
   holiday rows, 4 coverage rows, sha256 `5f9447c1…`).
5. `build/closed_venue_run.py` + `city_store.py --merge-run
   build/closed-venues-run.json` — carries the three closed records with
   `lifecycle: closed`: Vuka — Bouldin Creek, Vuka — North Loop and the Austin
   Convention Center. Store now 25 venue records (19 shortlist_ready / 3 lead /
   3 closed).

## Holiday layer: 34 scopes / 384 rows / 92 coverage

The card names "the 32 comparison ids as base plus `US`, `US-TX` and
`US-TX:austinisd`". `US` is already a member of the 32-id base (it carries its
federal rows inside the 344), so the union is **34 scopes**, not 35. The two
Texas scopes live in a hashed supplement, exactly as Boston's two
Massachusetts scopes do.

- Scopes: **34** = 32 comparison ids + `US-TX` + `US-TX:austinisd`; host scope
  `US-TX:austinisd`.
- Rows: **384** = 344 base + 22 `US-TX` + 18 `US-TX:austinisd`.
- Coverage: **92** = 88 base + 1 `US-TX` + 3 `US-TX:austinisd`.
- Every `holiday_registry` count equals its array: 384/384 holidays, 92/92
  coverage, 34 ids, base 32, base rows 344, base coverage 88, host rows 40,
  host coverage 4, supplement digest and edition digest match.

### Against Boston (same 34-scope shape, different edition)

Boston is **34 scopes / 358 rows / 86 coverage** on edition `6fa2f1a3`;
Austin is **34 / 384 / 92** on `3778bbbb`. The 26-row / 6-coverage difference
is two things, neither of them a scope:

- **Edition drift, +5 rows / +5 coverage.** The 32-id base slice grew between
  `6fa2f1a3` (339 rows / 83 coverage) and `3778bbbb` (344 / 88). Every city on
  the newer edition carries those five.
- **Host lanes, +21 rows / +1 coverage.** `US-TX` is 22 rows / 1 coverage
  against `US-MA`'s 15 / 1 (+7 / 0); `US-TX:austinisd` is 18 rows / 3 coverage
  against `US-MA:bps`'s 4 / 2 (+14 / +1). The AISD lane is four times Boston
  Public Schools' row count because it stores the full 2026-27 and 2027-28
  calendars and splits the summer gap into a third coverage row.

### Texas: closures, skeleton crew, optional and named-only

The US-TX lane is broader than the federal list and is not one kind of day:

- **State offices closed:** 1 January, 18 January, 15 February, 31 May,
  6 September, 11 November, 25 November and 25 December.
- **Legal holiday not moved:** 4 July falls on a Sunday; the state prints the
  legal date and no substitute weekday, so it is not an office-closure weekday.
- **Skeleton crew (state holiday, not a full closure):** 19 January
  (Confederate Heroes Day), 2 March (Texas Independence Day), 21 April
  (San Jacinto Day) and 27 August (Lyndon Baines Johnson Day).
- **Optional:** 26 March (Good Friday), 2-3 October (Rosh Hashanah),
  11 October (Yom Kippur) and 31 March (Cesar Chavez Day, agency remains open).
- **Named-only or non-legal dates:** 19 June (Emancipation Day in Texas, falls
  Saturday and is not observed), 24 December (Christmas Eve), 26 December
  (day after Christmas) and 26 November (Friday after Thanksgiving). None is
  counted as an office closure.
- **Recognition day, not a closure:** Columbus Day (11 October) keeps offices
  open under the statute and has no US-TX closure row.

The Austin ISD lane prints **5 January 2028** as a Campus Staff Development /
Student Holiday: the 2027-28 calendar prints "January 5 Campus Staff
Development / Student Holiday" and marks 6 January as the first class day. It
is a student holiday, not a break, and the page paints it.

## Gates

- `city_store.py --check city.json --registry …/school_holidays-3778bbbb.json`:
  **OK** (schema city-store/1, 25 venues).
- `prune_holidays.py --check`: **OK** — holidays_pruned, coverage_pruned,
  jurisdiction_ids, base_ids_32, host_rows, host_coverage, supplement_digest,
  edition_digest all equal (384/384, 92/92, 34 ids, base 344, base coverage 88).
- `school_completeness.py --store research/austin/city/city.json`: **PASS**.
  Owned scope `US-TX:austinisd` shape `north4`: expected 4 / present 4 /
  declared 0 / gaps 0. Three comparison-lane diagnostics remain the same base
  gaps every six-layer store carries (GB-ENG:camden summer, GB-NIR summer,
  US-NY:nycps summer).
- `city_page.py --store … --out summary/austin-summary.html
  --school-completeness` → 1,547,998 bytes, sha256 `e636faa4…`. A second render
  to a scratch path is byte-identical (`e636faa4…`), so the render is
  deterministic.
- Manifest: new `austin` entry (region `north-america`, country `us`),
  `status: published`, both digests repinned (store `88a5191f…`, page
  `e636faa4…`). No planned stub existed, so the entry was added as published.
- `city_index.py --site-root .` then `--check`: **ok** — 34 published cities;
  **North America renders 10 cities** (Miami, Boston, Montreal, New York,
  San Francisco, Vancouver, Los Angeles, Seattle, Toronto, Austin).
- Label gate `tests/calendar_label_gate.py --input-page
  summary/austin-summary.html --city austin-tx-us`: **0 red**.
  `labels: expected=63 painted=63 red=0
  forms={'full': 62, 'marker': 18, 'short': 1}`; key parity store=45 page=45;
  G1/G2/G3/G4/G5/G6 GREEN; data gaps named by the gate: no office-only
  closure rows in the store; no recorded span in 2027-08.
- `tab_label_lint.py`: **OK** — `US | UK | Canada | Germany | Ireland`.

## Page shape

- Tabs: `US` (host), `UK`, `Canada`, `Germany`, `Ireland` — five, because a US
  city replaces its own comparison tab rather than repeating it.
- The US layer prints federal rows, Texas rows (skeleton-crew and optional
  labels kept distinct), Austin ISD student holidays and breaks, and the six
  2027 city events.
- Closed venues table: **three rows** — Vuka — Bouldin Creek, Vuka — North Loop
  and the Austin Convention Center — each with its operator source link and
  never ranked, no score.
- Page audit: `lang="en"`, one `h1`, every image carries `alt`, closed table
  caption present, skip link present.

## Disk

- `/` overlay 127G, 102G used, 20G available (85%); `/home/joe/data` shares the
  same overlay figure on this box.
