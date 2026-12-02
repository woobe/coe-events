# Bucharest store build — what was run

Build date 2026-12-02. Research bundle `research/bucharest/2027` (approved round
2: 22 live rooms — 17 shortlist_ready / 5 lead / 0 eligible — and 0 closed),
city slug `bucharest-ro`. No git, no commit, no push, no `memory_bank.md` edit in
this card; the manager publishes.

## Pipeline (reproducible)

1. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the built file's `notes`:
   * `holiday_registry.public_jurisdiction_id` and `.edition_note` are prose the
     converter's strict schema rejects; both move verbatim into `notes`.
     `host_jurisdiction_id` is `RO:bucuresti`; `RO` is its national parent.
   * `event_context` carries the RON/USD FX block the converter does not accept,
     so it moves into `notes`; the paired brief is built from `city_input.json`
     (50 pax, 8 h scored fallback, 12 h preferred, 09:00 start).
   * 22 venue coordinates are keyed by name with the precision tier the raw
     record itself carries: 8 `building`, 10 `street`, 4 address-level. The
     converter's vocabulary accepts only `exact_venue|building|street|area`, so
     the four address-level Nominatim hits (both Nod rooms, Timpuri Noi,
     Herăstrău) map down to `area`; nothing is promoted and no room pin is
     claimed.
   * `declared_gaps` are 17 prose strings → `{kind:"evidence", text,
     verified_at}`. Carried unchanged; gap 8 already states the address-locality
     pins, so no rewrite was needed.
   * `local_requirements` arrived as four prose sentences. The three dated
     claims the store requires were built from captured pages:
     - **alcohol** — Impact Hub prints a bar package ("A team of experienced
       bartenders", prices from 25 EUR + VAT/person) but no licence or
       permission for a private event, so value state is `unknown` and no
       licensing route is asserted.
     - **food** — AMBIANCE prints that external catering is not allowed and the
       hotel kitchen supplies coffee breaks and lunches; V7 Opera prints that it
       connects clients with trusted local suppliers for catering. Catering
       answered on 7 of 22 (5 in_house_available, 1 outside_allowed, 1
       in_house_only), unknown on 15; delivery unknown on all 22.
     - **language** — Commons, Impact Hub, V7, Courtyard, Marriott and AMBIANCE
       publish English or bilingual pages while ARCUB, Education Point, Capital
       Plaza and Caro are Romanian-only. Scoped as a site-language observation,
       not a right to English booking documents.
   * `sources` (36 URLs) gain `checked_on: 2026-12-02` and `check_status`.
   * `photos` — 4 verified operator images across 4 rooms, taken from
     `photos.raw.json`; 18 rooms have no identifying image.
2. Conversion against the pinned edition `school_holidays-9be2c344`
   (SHA-256 `9be2c344…`, byte-identical to the live registry: 86 scopes, 957
   holiday rows, 207 coverage rows):
   `research_to_city_run.py --bundle research/bucharest/2027 --reviewed-inputs
   build/reviewed-inputs.build.json --registry
   references/editions/school_holidays-9be2c344.json --out-dir build
   --updated-at 2026-12-02T19:30:00Z --run-id run-20261202-bucharest-ro-b1`
   → 22 venues, 3 events, 8 communities, 41 sources, 0 shells.
3. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json` → 22 venue records (17
   shortlist_ready, 5 lead, 0 closed, 0 eligible), loss check clean,
   `noop=false`.
4. `prune_holidays.py` — backs up `city.pre-holiday-prune.json`, keeps the 32
   comparison ids plus `RO` and `RO:bucuresti`, and writes
   `holiday-supplement.json` (25 holiday rows, 4 coverage rows, sha256
   `abc760e7…`).
5. `page_profile` gained `bucharest-ro` in the live skill
   (`scripts/city_page.py`, modelled on `prague-cz`), and
   `SPANS_COUNTRY_SHORT_NAMES` gained `romania → Romania` in
   `scripts/city_calendar.py` so the host tab reads `Romania`. `assets/flags/ro.svg`
   was added from `flagcdn.com` (public domain, same source and licence as the
   other flags) and listed in `assets/flags/flags.md`.

## Holiday layer: 34 scopes / 369 rows / 92 coverage

- Scopes: **34** = the 32 comparison ids + `RO` + `RO:bucuresti`, the six-layer set.
- Rows: **369** = 344 base + 21 `RO` + 4 `RO:bucuresti`.
- Coverage: **92** = 88 base + 1 `RO` + 3 `RO:bucuresti`.
- Host scope: `RO:bucuresti`; `RO` is its national parent and public layer.

### Against Prague (34 scopes / 366 rows / 91 coverage)

Scope count is identical; the +3 rows and +1 coverage row are:

- **`RO` 21 vs `CZ` 14 (+7).** Romania prints 17 statutory days in 2027 plus the
  1, 2, 6 and 7 January 2028 tail; Czechia prints 13 in 2027 plus 1 January
  2028. Romania carries the **Orthodox Easter block** — Good Friday 30 April,
  Easter Sunday 2 May, Easter Monday 3 May, Pentecost 20 June and Whit Monday 21
  June 2027, all dated from the Julian Paschalion (2 May 2027) — and Children's
  Day 1 June, St Andrew's Day 30 November and National Day 1 December, which
  Czechia does not carry. Czechia carries Good Friday 26 March on the Western
  Easter (28 March 2027), which Romania does not use.
- **`RO:bucuresti` 4 vs `CZ:prague` 8 (−4).** Prague's school lane carries two
  district-split spring rows, a one-day half-year break, a one-day Easter break,
  an autumn break and two Christmas rows beside summer. Bucharest's published
  2026/27 structure closes at four breaks: winter 23 December 2026-10 January
  2027, the **February movable break 22-27 February 2027** (the county-decided
  "vacanța de schimbare a modului de desfășurare" week), the Orthodox Easter
  break 24 April-4 May 2027 and summer 19 June-5 September 2027.
- **Coverage +1.** `RO:bucuresti` partitions into three rows because the county
  decides the February-March week: 2027-01-01..2027-02-14 attested,
  2027-02-15..2027-03-07 **unknown**, 2027-03-08..2027-09-05 attested. Nothing
  after 5 September 2027 is asserted — the 2027/28 framework is unpublished — so
  that tail is a declared gap, not invented. `CZ:prague` needs two rows because
  both MŠMT school-year editions are published.

### Bucharest's own layer on the page

`RO` paints 21 public bars with Romanian names and their English gloss
(`Vinerea Mare · Good Friday (Orthodox)`, `Prima zi de Paști · Easter Sunday`,
`Sfântul Apostol Andrei · St Andrew's Day`, …). `RO:bucuresti` paints the school
bars — `Vacanța de schimbare a modului de desfășurare · February movable break`
(22-27 February), `Vacanța de Paște · Easter break`, winter and summer. Each is
named on every week row it touches at 1440 and 390.

## Closed venue

**None.** `venues.closed.json` is empty (0 records), so the store carries no
closed record and the page's never-ranked **Closed venues** section says in words:
"None recorded. No Bucharest venue in this run was evidenced as closed, so the
Closed venues table is empty."

## Gates

- `city_store.py --check research/bucharest/city/city.json`: **OK** (schema
  city-store/1, 22 venues).
- `prune_holidays.py --check`: every count equals its array — holiday_rows
  369/369, coverage_rows 92/92, 34 ids, base 344, base coverage 88,
  supplement and edition digests OK.
- `school_completeness.py --store research/bucharest/city/city.json`: **PASS**
  for the owned scope `RO:bucuresti` (shape `ro4`, 4 expected / 4 present / 0
  declared / 0 gaps). The three base comparison diagnostics every six-layer store
  carries remain (`GB-ENG:camden/summer`, `GB-NIR/summer`, `US-NY:nycps/summer`).
- `holiday_gloss_lint.py research/bucharest/city/city.json`: **PASS**.
- `city_page.py --store … --out summary/bucharest-summary.html` → 1,513,853
  bytes, sha256 `ec68b660…`. A second render to a scratch path is byte-identical,
  so the render is deterministic. No earlier page existed, so nothing was backed
  up to `summary/previous/`.
- Manifest: no `bucharest` record existed (the planned stub lives in the
  plan-event `references/cities.json` registry), so `build/repin_manifest.py`
  added the entry as `status: published` (region `europe`, country `ro`) with both
  digests (store `d24b43fe…`, page `ec68b660…`).
- `city_index.py --site-root .` then `--check`: **ok — every input agrees and
  both pages are current**; 35 records, 31 published; **Europe renders nine
  published cities** and the Bucharest card links `summary/bucharest-summary.html`.
  Prague and Krakow are still `status: planned` in the manifest (they carry
  digests but revision 1 renders no card for a planned record), so Europe reaches
  eleven only when those two entries are flipped; this card did not touch them.
- Ten published Europe pages re-rendered byte-identically against their pinned
  `page_sha256` (Athens, Budapest, Lisbon, Madrid, Milan, Oslo, Prague, Rome,
  Stockholm, Krakow), so the profile and country-table additions are additive.
- Label gate `tests/calendar_label_gate.py --input-page
  summary/bucharest-summary.html --city bucharest-ro`: **0 red**.
  `labels: expected=43 painted=43 red=0
  forms={'pair': 38, 'english-only': 13, 'marker': 4, 'full': 4}`;
  key parity store=24 page=24 missing=0 extra=0; G1/G2/G3/G5/G6 GREEN, G4 not
  asserted (no multi-variant school span). Data gaps named by the gate: no
  office-only closure rows; no recorded span in 2027-03.
- `grep 'data-gloss="missing"' summary/bucharest-summary.html` → **0**.

## Test suite note

The skill's own suite carries pre-existing failures unrelated to this card
(`test_city_index`, `test_city_calendar_spans`, `test_reference_data`,
`test_skill_integrity` still assume the pre-wave 9-city / 34-record state:
e.g. `KeyError: 'boston'` and "exactly nine stubs"). None names Bucharest or
Romania; the ten-page byte-identity check above is the regression proof for the
renderer changes this card made.

## Disk

`df` after the build: `/` (overlay) 102 G used, **20 G available**, 85 %;
`/home/joe/data` 457 G used, 475 G free. `cleanup-small-volume.sh` was run.
