# Sydney store build — what was run

Build date 2026-12-02. Research bundle `research/sydney/2027` (approved round 3:
26 live rooms, 23 shortlist_ready / 3 lead, 3 closed records), city slug
`sydney-au`. No git, no commit, no push, no `memory_bank.md` edit in this card;
the manager publishes.

## Pipeline (reproducible)

1. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the derived file's `notes`:
   * `holiday_registry.public_jurisdiction_id` and `.edition_note` are prose the
     converter's strict schema rejects; both move verbatim into `notes`.
     `host_jurisdiction_id` is `AU-NSW`.
   * `event_context` carries the FX block (AUD/USD 0.6649, ECB 2026-12-01) the
     converter does not accept, so it moves into `notes`; the paired brief is
     built from `city_input.json` (50 pax, 8 h fallback, 12 h preferred).
   * 26 venue coordinates are built from `venues.raw.json` itself: each record
     carries the Nominatim lat/lon and its own `geo_tier` — 21 `building`,
     5 `street`. Nothing is promoted to `exact_venue`.
   * `declared_gaps` are 11 prose strings → `{kind:"evidence", text,
     verified_at}`. The 12th gap ("The registry has no Australian layer…") is
     dropped as superseded: it was true at research access on 2026-12-02, but the
     pinned edition `068a8b88` (2026-12-02 10:00) now carries AU, AU-NSW and
     AU-NSW:doe, and this store's holiday rows are copied from that edition. The
     reason is recorded in `notes`; every other gap text is unchanged.
   * `local_requirements` arrived as four prose sentences (alcohol, food,
     insurance, language). The three dated claims the store requires were built
     from captured pages:
     - **alcohol** — City of Sydney Booler Community Centre: "Gold licence
       caterers required for alcohol service, venue is unlicensed."
       (`captures/cos_booler_community_centre.txt`), with the Liquor & Gaming
       NSW limited licence – special event route and its 28-day lodgement
       (`captures/nsw_limited_licence.txt`). Value is `route_only`; no captured
       page states who holds a licence for a hired room.
     - **food** — City of Sydney Treasury Room: "The City of Sydney has an
       exclusive contract with Doltone House as its provider of catering
       services." (`captures/cos_treasury_room_sydney_town_hall.txt`); NSCC rooms
       print "External catering allowed". Counts: catering answered on 6 of 26
       (3 outside_allowed, 3 in_house_only), unknown on 20; delivery unknown on
       all 26.
     - **language** — Crows Nest Centre page's own "Translations" menu; no
       operator prints an interpreter service or a translated contract. Scoped as
       a site-language observation, not a statutory right.
   * `sources` (16 URLs) gain `checked_on: 2026-12-02` and `check_status`.
2. Conversion against the pinned edition `school_holidays-068a8b88`
   (SHA-256 `068a8b88…`, 75 scopes, 810 holiday rows, 174 coverage rows):
   `research_to_city_run.py --bundle research/sydney/2027 --reviewed-inputs
   build/reviewed-inputs.build.json --registry
   references/editions/school_holidays-068a8b88.json --out-dir build
   --updated-at 2026-12-02T10:30:00Z --run-id run-20261202-sydney-au-b1`
   → 26 venues, 5 events, 11 communities, 56 sources.
3. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json …` → loss check clean.
4. `build/closed_venue_run.py` → `build/closed-venues-run.json`, then a second
   merge: the three closed records (`venues.closed.json`) enter with
   `lifecycle: closed` and a closure quote each — Mary McDonald Centre,
   119 Redfern Street performance space and the six Sydney Startup Hub rooms at
   11 York Street. The first two carry a pin from a saved Nominatim response
   (`captures/geo/marymcdonald.json` street, `captures/geo/redfern119.json`
   building); York Street has no saved response and carries none.
5. `prune_holidays.py` — backs up `city.pre-holiday-prune.json` (75 scopes, 810
   rows, 174 coverage from the edition), keeps the 32 comparison ids plus `AU`,
   `AU-NSW` and `AU-NSW:doe`, and writes `holiday-supplement.json` (31 holiday
   rows, 3 coverage rows, sha256 `ec879ca2…`).

## Holiday layer: 35 scopes / 370 rows / 86 coverage

- Scopes: **35** = the 32 comparison ids + `AU` + `AU-NSW` + `AU-NSW:doe`, the
  six-layer set.
- Rows: **370** = 339 base + 10 `AU` + 14 `AU-NSW` + 7 `AU-NSW:doe`.
- Coverage: **86** = 83 base + 1 `AU` + 1 `AU-NSW` + 1 `AU-NSW:doe`.
- Host scope: `AU-NSW`; `AU` is its parent and `AU-NSW:doe` its school layer.

### Against Athens (same six-layer shape, edition a76f6ff1)

Athens is **34 scopes / 353 rows / 87 coverage**. Sydney is **+1 scope, +17
rows, −1 coverage**. The base slice is identical in both (339 rows / 83
coverage).

- **+1 scope** — Sydney has three host scopes (national, state, school);
  Athens has two (`GR`, `GR:attica`).
- **+17 rows** — host rows are 31 against Athens' 14. `AU-NSW` prints 14 public
  rows (12 observances plus the Anzac Day additional day and the Christmas and
  Boxing Day additional days) against `GR`'s 11, and `AU-NSW:doe` prints 7
  school rows (two division-specific ends for each summer, plus autumn, winter
  and spring) against `GR:attica`'s 3. `AU` adds 10 national rows that the Greek
  layer folds into its single national scope. 3 + 4 + 10 = 17.
- **−1 coverage row** — Athens' `GR:attica` carries three coverage rows because
  its 2027/28 school year is an explicit audited `pending` unknown; each Sydney
  scope carries one full-window coverage row (school to 2028-01-07), so the host
  coverage count is 3 against 4.

### Dates that matter on the page

- Easter 2027 is Western: Good Friday 26 March, Easter Saturday 27, Easter
  Sunday 28, Easter Monday 29 March. `AU-NSW` additionally prints Anzac Day
  Sunday 25 April with an additional public holiday on Monday 26 April.
- NSW Labour Day is **Monday 4 October 2027**; King's Birthday is 14 June.
- The NSW Bank Holiday (Monday 2 August 2027) is **not** a row: the NSW page
  itself says it is not a declared public holiday.
- Christmas Day Saturday 25 December gains Monday 27 December, Boxing Day Sunday
  26 December gains Tuesday 28 December — both stored as substitute rows.

## Gates

- `city_store.py --check`: **OK** (schema city-store/1, 29 venues = 26 live + 3
  closed).
- `prune_holidays.py --check`: every count equals its array — holidays_pruned,
  coverage_pruned, jurisdiction_ids, base_ids_32, host_rows, host_coverage,
  supplement_digest, edition_digest all OK (370/370, 86/86, 35 ids, base 339,
  base coverage 83).
- `school_completeness.py --store research/sydney/city/city.json`: **PASS** for
  the owned scope `AU-NSW:doe` (shape `au4`, 4 expected / 4 present / 0 declared
  / 0 gaps). The same three base-edition comparison diagnostics every six-layer
  store carries remain (`GB-ENG:camden/summer`, `GB-NIR/summer`,
  `US-NY:nycps/summer`).
- `city_page.py --store … --out summary/sydney-summary.html
  --school-completeness`: wrote 1,568,996 bytes, sha256 `60f243e4…`.
- Manifest: new `sydney` entry (region `oceania`, the first Oceania city),
  `status: published`, both digests repinned (store `5f9659f2…`, page
  `60f243e4…`).
- `city_index.py --site-root .` then `--check`: **ok** — 25 cards across four
  regions; Oceania renders with one Sydney card, `assets/flags/au.svg`, 23 open
  venues and the 2026-12-02 stamp. The jump link `#region-oceania` resolves, the
  heading takes focus and the page scrolls to it (verified in Chromium at 1440).
- Label gate `tests/calendar_label_gate.py --input-page
  summary/sydney-summary.html --city sydney-au`: **0 red**.
  `labels: expected=38 painted=38 red=0
  forms={'full': 38, 'marker': 4}`; key parity store=24 page=24; G1/G2/G3/G5/G6
  GREEN, G4 not asserted (no multi-variant school span in the store). Data gaps
  named by the gate: no office-only closure rows.
- `tab_label_lint.py --page … --store …`: `Australia | US | UK | Canada |
  Germany | Ireland`.
- Layout: no horizontal overflow at 2560/1440/1280/1024/390/320
  (`scrollWidth == clientWidth` at every width); the venue table measures 948 px
  at 1440, 1317 px at 2560.
- Page audit: `lang="en"`, one `h1`, four tables each with a caption, skip link
  present, and the page's own store line reads "29 venues, 11 communities, 5
  events, 370 holiday rows and 86 coverage rows in the store". Closed venues
  table renders three rows, each with tier, pin, reported date, address and a
  Source link.

## Skill-side edits this card needed

- `references/cities.json` — new `sydney-au` record (Australia, AU, Oceania,
  `Australia/Sydney`, AUD).
- `scripts/city_calendar.py` — `SPANS_AUTHORITIES["AU-NSW:doe"]`,
  `SPANS_JURISDICTION_LABELS["AU"]/["AU-NSW"]` and
  `SPANS_COUNTRY_SHORT_NAMES["australia"]`.
- `scripts/city_page.py` — `PAGE_PROFILES["sydney-au"]`, shaped on `athens-gr`
  (layered six-tab calendar, reading order UK, Canada, Germany, Ireland, US;
  Australia first), plus `closed_sources` and a `closed_note` describing the
  three records.
- `tests/test_city_calendar_spans.py` — `TAB_LABELS_BY_HOST["sydney"]`
  (Australia-first).
- `assets/flags/au.svg` — Australia flag from `flagcdn.com` (public domain),
  recorded in `assets/flags/flags.md`; `city_index.py` refuses a published
  country code with no local flag.

## Registry drift during the build (not caused by this card)

The live `references/school_holidays.json` moved from `068a8b88` to `930cca99`
at 10:29 on 2026-12-02, while this card was running: it added `TW` and
`TW:taipei` (77 scopes, 834 rows, 181 coverage) for a different city build. The
AU, AU-NSW and AU-NSW:doe rows are byte-identical between the two editions, so
this store pins the immutable edition copy
`references/editions/school_holidays-068a8b88.json` — the same contract Athens
uses with `a76f6ff1`. `city_store.py --check` must be run with that edition
path; pointing it at the moving live registry reports a digest mismatch by
design.

## Pre-existing failures (not caused by this card)

`tests/test_city_calendar_spans.py` fails three tests on this machine:
`test_kyoto_rev3_carries_the_approved_census`,
`test_hong_kong_rev3_carries_the_approved_census` (both assert against older
registry editions; the live registry moved to `068a8b88` at 10:00 on 2026-12-02,
before this card started) and `test_every_host_tab_is_the_approved_short_country_name`,
which raises `KeyError: 'boston'` because `TAB_LABELS_BY_HOST` has no rows for
Boston, Seattle and Los Angeles. Sydney's own row is present and its rendered
labels match it exactly — `tab_label_lint.py` passes.

## Disk

`/` overlay 127G, 99G used, 22G available (82%); `/home/joe/data` 932G, 449G
used, 483G available (49%). `cleanup-small-volume.sh` run after the build.
