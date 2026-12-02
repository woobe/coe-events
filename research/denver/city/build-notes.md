# Denver store build — what was run

Build date 2026-12-02. Research bundle `research/denver/2027` (approved round 2:
25 rooms, 21 shortlist_ready / 4 lead / 0 eligible / 0 closed), city slug
`denver-co-us`. No git, no commit, no push, no `memory_bank.md` edit in this
card; the manager publishes.

## Prerequisite: the skill profile

`references/cities.json` carried no Denver record and the manifest carried no
Denver entry, so the converter refused the slug and the release index had
nothing to repin. Two skill-side additions and one manifest addition were
needed:

- `references/cities.json` — `denver-co-us`: United States, USD,
  `America/Denver`, English only, 50 km metro radius, whole-2027 planning
  window, seven search aliases. Shaped on Austin, San Diego and Miami.
- `scripts/city_calendar.py` — `US-CO` → `Colorado` in
  `SPANS_JURISDICTION_LABELS` and `US-CO:dps` → `Denver Public Schools` in
  `SPANS_AUTHORITIES`, so the host tab prints names, not scope codes.
- `scripts/city_page.py` — the `denver-co-us` page profile (US layered
  calendar, five tabs US/UK/Canada/Germany/Ireland, lead labels, capacity and
  window evidence, store-derived holiday note, empty Closed venues table).
- `research/published-cities.json` — a new `denver` record with `status:
  planned` and both digests. No existing entry was edited and no status was
  flipped; a planned record renders nothing on the home page, so `index.html`
  is byte-identical.

`school_completeness.py` already carried the `co-dps` shape and
`CITY_SCHOOL_HOSTS["denver-co-us"] = "US-CO:dps"`, and the shared registry
already held the US-CO and US-CO:dps layers.

## Pipeline (reproducible)

1. `build/make_reviewed_inputs.py` → `build/reviewed-inputs.converter.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the derived file's `notes`:
   * the 24 Census `address_range_interpolation` pins map to store precision
     `street`; each claim's `source_url` is the Census one-line-address query
     built from the entry's own `query`, and the locator names the matched
     address and the saved response file;
   * `declared_gaps` are 19 prose strings → `{kind, text, verified_at}`;
   * photo records are copied from the approved `photos.raw.json`; a
     null/`"Array"` alt becomes `""` so no placeholder ships as alt;
   * `local_requirements` arrived as the two dated alcohol and food claims.
     The store also requires a language claim; it is built from the City and
     County of Denver's own recreation-centres page language menu (13
     languages), a site-language observation only, never a room-level policy;
   * `holiday_registry` prose keys (`public_jurisdiction_id`,
     `federal_jurisdiction_id`, `edition_note`) move into `notes`; only
     `host_jurisdiction_id` stays;
   * `event_context` row counts move into `notes`; the converter builds the
     paired brief from `city_input.json` (50 pax, 8 h fallback, 12 h preferred,
     09:00 start).
2. Conversion against the pinned edition `school_holidays-9be2c344`
   (SHA-256 `9be2c344…`, 86 scopes, 957 holiday rows, 207 coverage rows):

       research_to_city_run.py --bundle research/denver/2027 \
         --reviewed-inputs build/reviewed-inputs.converter.json \
         --registry …/school_holidays-9be2c344.json --out-dir build \
         --updated-at 2026-12-02T21:00:00Z \
         --run-id run-20261202-denver-co-us-b1

   → 25 venues, 2 events, 10 communities, 41 sources.
3. `city_store.py --merge-run build/city-run.json --store build/seed.json
   --out city.json --report build/merge-report.json` → 25 venue records, loss
   check clean, `noop=false`, `refresh_revision: 2`.
4. `prune_holidays.py` — backs up `city.pre-holiday-prune.json` (86 scopes,
   957 rows, 207 coverage from the edition), keeps the 32 comparison ids plus
   `US-CO` and `US-CO:dps`, and writes `holiday-supplement.json` (28 holiday
   rows, 5 coverage rows, sha256 `d4872b5e…`).

## Holiday layer: 34 scopes / 372 rows / 93 coverage

The card names "the 32 comparison ids as base plus `US`, `US-CO` and
`US-CO:dps`". `US` is already a member of the 32-id base (it carries its
federal rows inside the 344), so the union is **34 scopes**, not 35. The two
Colorado scopes live in a hashed supplement:

- Scopes: **34** = 32 comparison ids + `US-CO` + `US-CO:dps`; host scope
  `US-CO:dps`.
- Rows: **372** = 344 base + 12 `US-CO` + 16 `US-CO:dps`.
- Coverage: **93** = 88 base + 2 `US-CO` + 3 `US-CO:dps`.
- `holiday_registry` counts equal the arrays: 372/372 holidays, 93/93 coverage,
  34 ids, base 32, base rows 344, base coverage 88, host rows 28, host coverage
  5, supplement digest and edition digest match.

### Against Austin (34 scopes, 384 rows, 92 coverage)

Austin is **34 / 384 / 92** on edition `3778bbbb`; Denver is **34 / 372 / 93**
on `9be2c344`. The scope count is identical; the delta is **12 fewer holiday
rows and 1 more coverage row**:

- base 32: both 344 rows / 88 coverage (the editions carry the same base slice);
- `US-CO` is 12 rows / 2 coverage against `US-TX`'s 22 / 1: −10 rows, +1
  coverage;
- `US-CO:dps` is 16 rows / 3 coverage against `US-TX:austinisd`'s 18 / 3:
  −2 rows, no coverage change.

### Colorado: closures, named-only, and the October distinction

The US-CO lane is the twelve days Colorado state offices close, every one a
weekday in 2027: 1 January (Friday), 18 January (Monday), 15 February (Monday),
31 May (Monday), 18 June (Friday, the Juneteenth substitute), 5 July (Monday,
the Independence Day substitute), 6 September (Monday), 4 October (Monday,
Cabrini Day), 11 November (Thursday), 25 November (Thursday), 24 December
(Friday, the Christmas substitute) and 31 December (Friday, the 2028 New Year
substitute). The registry carries **no named-only US-CO row**: names outside
this edition — Colorado Day on 1 August, Cesar Chavez Day on 31 March — are
declared as not asserted rather than promoted into closure days. Colorado's
October holiday is **Frances Xavier Cabrini Day** on the first Monday
(2027-10-04), not the federal Columbus Day on 2027-10-11; both are Mondays in
the same month and the federal and state layers diverge only there.

The DPS lane is 16 dated school rows, including the long winter break
**2026-12-21..2027-01-01** and the next **2027-12-20..2028-01-03**, plus
Thanksgiving 22-26 November 2027, spring break 29 March-2 April 2027, and a
summer break 2027-06-05..2027-08-22 that is flagged `needs_human_verify` as a
complement-only bound between the printed last day (4 June 2027) and first day
(23 August 2027). The 16 rows split into three coverage rows.

## Gates

- `city_store.py --check city.json --registry …/school_holidays-9be2c344.json`:
  **OK** (schema city-store/1, 25 venues).
- `prune_holidays.py --check`: **OK** — holidays_pruned, coverage_pruned,
  jurisdiction_ids, base_ids_32, host_rows, host_coverage, supplement_digest,
  edition_digest all equal (372/372, 93/93, 34 ids, base 344, base coverage 88).
- `school_completeness.py --store research/denver/city/city.json`: **PASS**.
  Owned scope `US-CO:dps` shape `co-dps`: expected 4 / present 4 / declared 0 /
  gaps 0. Three comparison-lane diagnostics remain the same base gaps every
  six-layer store carries (GB-ENG:camden summer, GB-NIR summer, US-NY:nycps
  summer).
- `city_page.py --store … --out summary/denver-summary.html
  --school-completeness` → 1,554,759 bytes; sha256 `040b237b…`. A second render
  to a scratch path is byte-identical (`040b237b…`), so the render is
  deterministic.
- Manifest: new `denver` entry, region `north-america`, country `us`,
  `status: planned`, both digests pinned (store `747fc284…`, page `040b237b…`).
  **No existing city entry was edited and no status was flipped.**
- `city_index.py --site-root .` then `--check`: **ok** — 33 published cities
  and 7 planned records; `index.html` is byte-identical because a planned
  record renders nothing.
- Label gate `tests/calendar_label_gate.py --input-page
  summary/denver-summary.html --city denver-co-us`: **0 red**.
  `key_parity: store=30 page=30 missing=0 extra=0`; G1–G6 all GREEN; every one
  of the 92 shortlist-row months paints a named bar; final census
  `labels: expected=46 painted=46 red=0
  forms={'full': 46, 'marker': 12}`; data gap named: no office-only closure
  rows in the store, so the office lane is withheld honestly.
- `tab_label_lint.py`: **OK** — `US | UK | Canada | Germany | Ireland`.

## Page shape

- Tabs: `US` (host), `UK`, `Canada`, `Germany`, `Ireland` — five, because a US
  city replaces its own comparison tab rather than repeating it.
- The US layer prints federal rows, Colorado state closure rows (named-only
  names excluded and declared), Denver Public Schools breaks and the two
  2027 city events (ETHDenver, FAN EXPO Denver).
- Closed venues: **none**. `venues.closed.json` is an empty array, so the
  never-ranked Closed venues table says none was recorded.
- Mile High Station is a lead with a failed Census lookup: it stays in the
  store without an invented coordinate, carries `map_location_unknown`, and
  paints a `?` map cell rather than a pin. `scripts/city_store.py` and
  `scripts/city_page.py` gained one narrow allowance for exactly that case
  (lead + null pin + the recorded flag); no other store carries a null-pin
  lead, so no published page changed.

## Disk

- `/` overlay 127G, 102G used, 20G available (85%); `/home/joe/data` shows
  932G, 461G used, 472G available (50%).
