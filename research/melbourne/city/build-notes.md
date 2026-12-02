# Melbourne store build — what was run

Build date 2026-12-02. Research bundle `research/melbourne/2027` (approved round
2: 26 live rooms, 22 shortlist_ready / 4 lead, 1 closed record), city slug
`melbourne-au`. No git, no commit, no push, no `memory_bank.md` edit in this
card; the manager publishes.

## Pipeline (reproducible)

1. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the derived file's `notes`:
   * `holiday_registry.public_jurisdiction_id` and `.edition_note` are prose the
     converter's strict schema rejects; both move verbatim into `notes`.
     `host_jurisdiction_id` is `AU-VIC`.
   * `event_context` carries the FX block (AUD/USD 0.6649, ECB 2026-12-01, also
     printed in `city_input.json`'s currency assumptions) the converter does not
     accept, so it moves into `notes`; the paired brief is built from
     `city_input.json` (50 pax, 8 h fallback, 12 h preferred).
   * 26 venue coordinates are built from `venues.raw.json` itself: each record
     carries the Nominatim lat/lon and its own `geo_tier` — 22 `building`,
     4 `street` (East Melbourne Library, Collingwood Town Hall, Jack Dyer
     Community Room, Loughnan Hall). Nothing is promoted to `exact_venue`.
   * `declared_gaps` are 15 prose strings → `{kind:"evidence", text,
     verified_at}`. None is dropped: no gap was superseded, because the pinned
     edition now carries AU, AU-VIC and AU-VIC:dte and this store's holiday rows
     are copied from it.
   * `local_requirements` arrived as four prose sentences (alcohol, food,
     insurance, language). The three dated claims the store requires were built
     from captured pages:
     - **alcohol** — Yarra Collingwood Town Hall: "Collingwood Town Hall is not
       a licensed venue. You must apply for a temporary limited licence if you
       intend to sell alcohol." (`captures/yarra_collingwood-town-hall.txt`),
       with the Partysafe form line from the same page and the Victorian
       temporary limited liquor licence route
       (`captures/vic_temp_liquor.txt`, vic.gov.au). Value is `route_only`; no
       captured page states who holds a licence for a hired room.
     - **food** — same page: "You may choose your own caterer – we can provide
       recommended caterers on request." Answered on 8 of 26 (all
       `outside_allowed`, all Yarra halls), unknown on 18; delivery unknown on
       all 26.
     - **language** — City of Melbourne's own eight-language machine-translation
       menu on `captures/com_hubs.html` (English, Mandarin, Cantonese, Japanese,
       Arabic, Vietnamese, Oromo, Somali) and Yarra's "Get help in your
       language" interpreter-service link. Scoped as a site-language
       observation, not a statutory right; no operator prints a translated
       contract.
   * `sources` (11 URLs) gain `title`, `checked_on: 2026-12-02` and
     `check_status`.
2. Conversion against the pinned edition `school_holidays-ba066755`
   (SHA-256 `ba066755…`, 79 scopes, 849 holiday rows, 185 coverage rows):
   `research_to_city_run.py --bundle research/melbourne/2027 --reviewed-inputs
   build/reviewed-inputs.build.json --registry
   references/editions/school_holidays-ba066755.json --out-dir build
   --updated-at 2026-12-02T12:00:00Z --run-id run-20261202-melbourne-au-b1`
   → 26 venues, 9 events, 13 communities, 63 sources.
3. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json …` → loss check clean.
4. `build/closed_venue_run.py` → `build/closed-venues-run.json`, then a second
   merge: the one closed record (York Butter Factory / YBF Ventures, liquidated
   in 2021) enters with `lifecycle: closed` and a closure quote from the
   SmartCompany report. No saved Nominatim response exists for 62 King Street,
   so the record carries no pin and the table prints the address as recorded
   and the pin as unknown.
5. `prune_holidays.py` — backs up `city.pre-holiday-prune.json` (79 scopes, 849
   rows, 185 coverage from the edition), keeps the 32 comparison ids plus `AU`,
   `AU-VIC` and `AU-VIC:dte`, and writes `holiday-supplement.json` (32 holiday
   rows, 4 coverage rows, sha256 `37828c90…`).

## Holiday layer: 35 scopes / 371 rows / 87 coverage

- Scopes: **35** = the 32 comparison ids + `AU` + `AU-VIC` + `AU-VIC:dte`, the
  six-layer set.
- Rows: **371** = 339 base + 10 `AU` + 17 `AU-VIC` + 5 `AU-VIC:dte`.
- Coverage: **87** = 83 base + 1 `AU` + 2 `AU-VIC` + 1 `AU-VIC:dte`.
- Host scope: `AU-VIC`; `AU` is its parent and `AU-VIC:dte` its school layer.

### Against Sydney (same six-layer shape, edition 068a8b88)

Sydney is **35 scopes / 370 rows / 86 coverage**, base 339 rows / 83 coverage
(identical base slice). Melbourne is **+1 row, +1 coverage row**, same scope
count.

- **+1 row** — host rows are 32 against Sydney's 31. `AU-VIC` prints 17 public
  rows against `AU-NSW`'s 14 (+3). Five rows are VIC-only — Victorian Labour
  Day (2027-03-08), the Friday before the AFL Grand Final (2027-10-01),
  Melbourne Cup (2027-11-02), New Year's Day 2028 (2028-01-01) and the
  additional New Year's Day (2028-01-03) — and two rows are NSW-only — NSW
  Labour Day (2027-10-04) and the additional Anzac Day (2027-04-26) — so
  5 − 2 = +3. Easter does not differ: both stores print the same four rows on
  26–29 March (the 27th is "Easter Saturday" in NSW and "Saturday before Easter
  Sunday" in VIC). `AU-VIC:dte` prints 5 school rows against
  `AU-NSW:doe`'s 7 (−2: NSW prints two division-specific summer ends for each
  summer; Victoria has one). 10 + 17 + 5 = 32, so +3 − 2 = +1.
- **+1 coverage row** — `AU-VIC` carries two coverage rows (the complete 2027
  table and the 1–7 January 2028 rows from Business Victoria's 2028 table);
  `AU-NSW` carries one. `AU` and the school scope carry one each in both.

### Dates that matter on the page

- Easter 2027 is Western: Good Friday 26 March, Easter Saturday 27, Easter
  Sunday 28, Easter Monday 29 March.
- **Victorian Labour Day is Monday 8 March 2027** (the second Monday in March);
  NSW Labour Day is 4 October, so the two Australian pages differ here.
- **Melbourne Cup is Tuesday 2 November 2027**, stored as a row from the
  registry and Business Victoria. It is not printed as an event row: the VRC
  page captured on the access date did not print the 2027 carnival dates.
- The Friday before the AFL Grand Final is **Friday 1 October 2027**, rule-derived
  from the AFL's published Grand Final date (Saturday 2 October) and carrying its
  own verification question.
- Christmas Day Saturday 25 December gains Monday 27 December; Boxing Day Sunday
  26 December gains Tuesday 28 December; 1 January 2028 gains Monday 3 January.
- Anzac Day Sunday 25 April has **no** Victorian replacement day (NSW prints an
  additional Monday 26 April).

## Gates

- `city_store.py --check` (with the pinned edition): **OK** (schema city-store/1,
  27 venues = 26 live + 1 closed).
- `prune_holidays.py --check`: every count equals its array — holidays_pruned,
  coverage_pruned, jurisdiction_ids, base_ids_32, host_rows, host_coverage,
  supplement_digest, edition_digest all OK (371/371, 87/87, 35 ids, base 339,
  base coverage 83).
- `school_completeness.py --store research/melbourne/city/city.json`: **PASS**
  for the owned scope `AU-VIC:dte` (shape `au4`, 4 expected / 4 present / 0
  declared / 0 gaps). The same three base-edition comparison diagnostics every
  six-layer store carries remain (`GB-ENG:camden/summer`, `GB-NIR/summer`,
  `US-NY:nycps/summer`).
- `city_page.py --store … --out summary/melbourne-summary.html
  --school-completeness`: wrote 1,589,710 bytes, sha256 `cbae8bf7…`.
- Manifest: a `melbourne` entry did not exist in `research/published-cities.json`
  at the start of this card (the card described it as a planned stub); a planned
  entry was added, then flipped to `status: published` with both digests repinned
  (store `c9ad7e32…`, page `cbae8bf7…`).
- `city_index.py --site-root .` then `--check`: **ok** — 26 cards across four
  regions; Oceania renders with two cards (Melbourne and Sydney), two
  `assets/flags/au.svg`, and the 2026-12-02 stamp on the Melbourne card.
- Label gate `tests/calendar_label_gate.py --input-page
  summary/melbourne-summary.html --city melbourne-au`: **0 red**.
  `labels: expected=51 painted=51 red=0
  forms={'full': 51, 'marker': 13, 'omitted': 2}`; key parity store=29 page=29;
  G1/G2/G3/G5/G6 GREEN, G4 not asserted (no multi-variant school span in the
  store). Data gaps named by the gate: no office-only closure rows.
- `tab_label_lint.py --page … --store …`: `Australia | US | UK | Canada |
  Germany | Ireland`.
- Layout: no horizontal overflow at 2560/1440/1280/1024/390/320
  (`scrollWidth == clientWidth` at every width); the venue table measures 948 px
  at 1440, 1317 px at 2560.
- Page audit: `lang="en"`, one `h1`, four tables each with a caption, skip link
  present, 81 `th scope` attributes, no image without alt, and the page's own
  store line reads "27 venues, 13 communities, 9 events, 371 holiday rows and
  87 coverage rows in the store".

## Skill-side edits this card needed

- `references/cities.json` — new `melbourne-au` record (Australia, AU, Oceania,
  `Australia/Melbourne`, AUD).
- `scripts/city_calendar.py` — `SPANS_AUTHORITIES["AU-VIC:dte"]` and
  `SPANS_JURISDICTION_LABELS["AU-VIC"]`.
- `scripts/city_page.py` — `PAGE_PROFILES["melbourne-au"]`, shaped on
  `sydney-au` (layered six-tab calendar, reading order UK, Canada, Germany,
  Ireland, US; Australia first), plus `closed_sources` and a `closed_note`
  describing the single record.
- No flag asset was needed: `assets/flags/au.svg` already exists for Sydney.

## Registry drift during the build (not caused by this card)

The live `references/school_holidays.json` is at `ba066755` and carries AU,
AU-VIC and AU-VIC:dte. This store pins the immutable edition copy
`references/editions/school_holidays-ba066755.json`; `city_store.py --check`
must be run with that edition path, because pointing it at the moving live
registry reports a digest mismatch by design once the live file moves again.

## Pre-existing failures (not caused by this card)

`tests/test_city_calendar_spans.py` fails three tests on this machine for the
reason Sydney's build notes record: the Kyoto and Hong Kong census assertions
target older registry editions, and `TAB_LABELS_BY_HOST` has no rows for Boston,
Seattle and Los Angeles. Melbourne's own row was added and its rendered labels
match it exactly (`tab_label_lint.py` passes).
