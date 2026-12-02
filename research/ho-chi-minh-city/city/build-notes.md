# Ho Chi Minh City store build — what was run

Build date 2026-12-02. Research bundle `research/ho-chi-minh-city/2027`
(approved round 2: 28 live rooms, 25 shortlist_ready / 3 lead, 0 closed
records), city slug `ho-chi-minh-city-vn`. No git, no commit, no push, no
`memory_bank.md` edit in this card; the manager publishes.

## Pipeline (reproducible)

1. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the derived file's `notes`:
   * `holiday_registry.public_jurisdiction_id` and `.edition_note` are prose the
     converter's strict schema rejects; both move verbatim into `notes`.
     `host_jurisdiction_id` is `VN:hcmc`; `VN` is its national parent.
   * `event_context` carries the FX block (VND/USD at 25,990 from Vietcombank,
     2026-12-02) the converter does not accept, so it moves into `notes`; the
     paired brief is built from `city_input.json` (50 pax, 8 h fallback, 12 h
     preferred, 09:00 start).
   * 28 venue coordinates are built from `venues.raw.json` itself: each record
     carries its Nominatim/Photon lat/lon and its own `geo_tier` — 17
     `building`, 11 `street`. Nothing is promoted to `exact_venue`.
   * `declared_gaps` are 14 prose strings → `{kind:"evidence", text,
     verified_at}`. All 14 are carried unchanged. None is superseded: the
     registry already carried VN, VN:hcmc and VN:hanoi before this card.
   * `local_requirements` arrived as four prose sentences (alcohol, food,
     insurance, language). The three dated claims the store requires were built
     from captured pages:
     - **alcohol** — the Cvent listing for Deutsches Haus prints only "Onsite
       catering" under "Alcohol and catering" and answers "What is the venue's
       policy on alcohol service?" with "No Information Available"
       (`captures/cvent_deutsches.txt`). Value state `unknown`; no licensing
       authority page was captured, so no licence class or route is asserted.
     - **food** — Toong Nguyen Binh Khiem: "We are able to cater for up to
       70-150 people". Counts: catering answered on 15 of 28 (14
       in_house_available, 1 in_house_only), unknown on 13; delivery unknown on
       all 28.
     - **language** — Riverside Palace's Nile Hall page is Vietnamese only
       ("Sảnh tiệc Sự kiện"); White Palace prints an `en / vn` toggle and Toong
       prints `en / vi`. Scoped as a site-language observation, not a statutory
       right.
   * `sources` (45 URLs) gain `checked_on: 2026-12-02` and `check_status`.
2. Conversion against the pinned edition `school_holidays-d08e3d28`
   (SHA-256 `d08e3d28…`, 80 scopes, 854 holiday rows, 188 coverage rows, which
   is byte-identical to the live registry at build time):
   `research_to_city_run.py --bundle research/ho-chi-minh-city/2027
   --reviewed-inputs build/reviewed-inputs.build.json --registry
   references/editions/school_holidays-d08e3d28.json --out-dir build
   --updated-at 2026-12-02T12:40:00Z --run-id run-20261202-ho-chi-minh-city-vn-b1`
   → 28 venues, 5 events, 10 communities, 50 sources.
3. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json` → 28 venues, loss check clean,
   `noop=false`.
4. No closed-venue merge: `research/ho-chi-minh-city/2027/venues.closed.json`
   is `[]`. The bundle's own gap says no venue was confirmed permanently closed
   on an operator page; two Google-listed coworkings (RILEX, Space V) show a
   permanently-closed status with no operator page or usable capture to
   corroborate it. **The bundle has no closed venues.**
5. `prune_holidays.py` — backs up `city.pre-holiday-prune.json` (80 scopes, 854
   rows, 188 coverage from the edition), keeps the 32 comparison ids plus `VN`,
   `VN:hcmc`, and writes `holiday-supplement.json` (11 holiday rows, 8 coverage
   rows, sha256 `5435764d…`).

## Holiday layer: 34 scopes / 350 rows / 91 coverage

- Scopes: **34** = the 32 comparison ids + `VN` + `VN:hcmc`, the six-layer set.
- Rows: **350** = 339 base + 10 `VN` + 1 `VN:hcmc`.
- Coverage: **91** = 83 base + 2 `VN` + 6 `VN:hcmc`.
- Host scope: `VN:hcmc`; `VN` is its national parent and its school scope.

### Against Sydney (same six-layer shape, edition 068a8b88)

Sydney is **35 scopes / 370 rows / 86 coverage**. Ho Chi Minh City is
**−1 scope, −20 rows, +5 coverage**. The base slice is identical in both
(339 rows / 83 coverage), so every difference is the host layer.

- **−1 scope** — Sydney has three host scopes (national `AU`, state `AU-NSW`,
  school `AU-NSW:doe`); Vietnam has two (`VN`, `VN:hcmc`), because Vietnam has
  no national school calendar and no state tier between the country and the
  municipality.
- **−20 rows** — Sydney's host rows are 31 (10 `AU` + 14 `AU-NSW` + 7
  `AU-NSW:doe`) against Vietnam's 11 (10 `VN` + 1 `VN:hcmc`). The `VN` layer
  stores the **Tết block as two rows, not seven**: one row for the statutory
  five days (4-8 February) and one row for the two compensatory days
  (9-10 February), because the Government portal prints the block as a period
  with a stated statutory count and the two swap days separately. The same
  convention keeps New Year (1), Hùng Kings (1), Reunification + Labour Day
  (30 April, 1 May, 3 May), 27 July (1), National Day (2-3 September) and
  Vietnamese Culture Day (24 November) to single rows. Sydney's Australian
  layers are mostly one row per single public day plus four school term rows,
  so a 7-day holiday block in Vietnam costs two rows where NSW costs none.
- **+5 coverage rows** — the `VN` layer carries two rows (the 2027 dated table
  1 January-31 December, plus the rule-derived 1 January 2028) and `VN:hcmc`
  carries six: the semester-I tail to 14 January, the **pending Tết bracket
  15 January-28 February**, the February-May span (no break before the 31 May
  year-end), the two summer complements (to 16 and to 23 August, one per
  return group), and the 2027-28 year to 31 December. Sydney's three scopes
  each carry one full-window row. The extra rows are the price of a layer that
  prints bounds rather than dates and leaves one break to the Sở.

### Tết on the page

The Tết run is **two bars covering 4-10 February 2027 (seven days)**:

- `Tết Nguyên đán Đinh Mùi · Lunar New Year (Tết, five statutory days)` —
  4-8 February, painted 4-7 February in the row 1-7 Feb and 8-8 February in
  the row 8-14 Feb.
- `Nghỉ bù Tết Nguyên đán · Tết compensatory days (weekly rest days fell
  inside the block)` — 9-10 February, painted in the row 8-14 Feb.

Only two week rows are touched (1-7 February and 8-14 February) and both carry
a visible name; the label gate's all-months G5 pass (66 rows, 66 named, 0 red)
includes February.

The card asks about a **nine-day** Tết span. The dated row set is seven days,
because the authority prints five statutory days plus two compensatory days.
Nine days is the brief's **practical closure window, 5-13 February 2027**, which
the approved bundle records as planning guidance and explicitly does not merge
into the statutory dates (`source_uncertainty_notes.md` §Tết closure,
`evidence_summary.md` §7). It is not a dated row and is not painted. Both
windows touch the same two week rows, so the "visible name on every week row it
touches" condition holds for the statutory span as shipped; a nine-day bar
would require inventing dates the Government portal does not print.

## Gates

- `city_store.py --check --registry <d08e3d28>`: **OK** (schema city-store/1,
  28 venues). Pointing `--check` at the live registry is identical today
  (`d08e3d28` is byte-identical), but the pin is the edition copy.
- `prune_holidays.py --check`: every count equals its array — holidays_pruned,
  coverage_pruned, jurisdiction_ids, base_ids_32, host_rows, host_coverage,
  supplement_digest, edition_digest all OK (350/350, 91/91, 34 ids, base 339,
  base coverage 83).
- `school_completeness.py --store research/ho-chi-minh-city/city/city.json`:
  **FAIL, named gap** for the owned scope `VN:hcmc` (shape `vn2`, 2 expected /
  1 present / 0 declared / 1 gap): `VN:hcmc/lunar-new-year` — the Sở Giáo dục
  và Đào tạo had published no 2026-2027 pupil Tết break at the access date, and
  the coverage row 2027-01-15..2027-02-28 declares `lunar-new-year` pending
  (authority named, checked 2026-12-02). The reference in
  `references/calendar-coverage-2027.md` predicted exactly this fail-closed
  result; a negative control (adding a Tết row) makes it PASS. The three base
  comparison diagnostics every six-layer store carries remain
  (`GB-ENG:camden/summer`, `GB-NIR/summer`, `US-NY:nycps/summer`).
- `city_page.py --store … --out summary/ho-chi-minh-city-summary.html` (no
  `--school-completeness`: the gate refuses the write while the Tết break is
  pending, which is the honest state) → 1,557,952 bytes, sha256 `ca5702ff…`.
  A second render to a scratch path is byte-identical (`ca5702ff…`), so the
  render is deterministic.
- Manifest: new `ho-chi-minh-city` entry (region `asia`), `status: published`,
  both digests repinned (store `e7dfdc04…`, page `ca5702ff…`).
- `city_index.py --site-root .` then `--check`: **ok** — 29 records, 27
  published across four regions; **Asia renders 9 cities** with
  `assets/flags/vn.svg`.
- Label gate `tests/calendar_label_gate.py --input-page
  summary/ho-chi-minh-city-summary.html --city ho-chi-minh-city-vn`: **0 red**.
  `labels: expected=33 painted=33 red=0
  forms={'english-only': 8, 'pair': 26, 'full': 6, 'short': 2, 'marker': 2}`;
  key parity store=16 page=16; G1/G2/G3/G5/G6 GREEN, G4 not asserted (no
  multi-variant school span in the store). Data gaps named by the gate: no
  office-only closure rows; no recorded span in 2027-03 and 2027-12.
- `tab_label_lint.py --page … --store …`: `Vietnam | US | UK | Canada |
  Germany | Ireland`.
- `holiday_gloss_lint.py --require-english city.json`: PASS (0 non-Latin store
  labels).
- Page audit: `lang="en"`, one `h1`, three tables each with a caption, a
  `skip-link`, zero `data-gloss="missing"`, and the page's own store line reads
  "28 venues, 10 communities, 5 events, 350 holiday rows and 91 coverage rows
  in the store". The closed-venues section prints "None recorded" with the
  bundle's caveat.

## Skill-side edits this card needed

- `references/cities.json` — new `ho-chi-minh-city-vn` record (Vietnam, `VN`,
  Asia, `Asia/Ho_Chi_Minh`, VND; aliases Ho Chi Minh City, Ho Chi Minh, Saigon,
  Sài Gòn, HCMC, Thành phố Hồ Chí Minh; search_keys from `normalize()`).
  The converter refuses a slug that is not in this registry, so the build could
  not start without it. 31 records after the edit.
- `scripts/city_calendar.py` — `SPANS_AUTHORITIES["VN:hcmc"]`,
  `SPANS_JURISDICTION_LABELS["VN"]/["VN:hcmc"]` and
  `SPANS_COUNTRY_SHORT_NAMES["vietnam"]`.
- `scripts/city_page.py` — `PAGE_PROFILES["ho-chi-minh-city-vn"]`, shaped on
  `sydney-au` (layered six-tab calendar, reading order UK, Canada, Germany,
  Ireland, US; Vietnam first), plus `closed_sources` and a `closed_note`
  describing the empty closed record.
- `tests/test_city_calendar_spans.py` — `TAB_LABELS_BY_HOST["ho-chi-minh-city"]`
  (Vietnam-first).
- `assets/flags/vn.svg` — Vietnam flag from `flagcdn.com` (public domain),
  recorded in `assets/flags/flags.md`; `city_index.py` refuses a published
  country code with no local flag.

## Manifest and brief discrepancies (recorded, not worked around)

- The card says Ho Chi Minh City "is a planned stub in the manifest". It was
  **not**: `research/published-cities.json` carried 28 records and no
  `ho-chi-minh-city` key, and `references/cities.json` had no `-vn` stub either.
  There was therefore no `planned` entry to flip. The entry was added directly
  as `published` with both digests, which is the end state the card asks for;
  the page, the store and the index all validate.

## Pre-existing failures (not caused by this card)

- `city_resolver.build_index()` fails on the committed registry before this
  card's change: `vancouver-ca` stores `search_keys ["vancouver"]` while its
  aliases normalise to `["city of vancouver", "vancouver"]`. Nothing in this
  build path calls `build_index`, so the build is unaffected, but any test that
  imports it fails on the untouched registry too.
- `tests/test_reference_data.py` and `tests/test_city_matching.py` pin
  `len(cities) == 26` / `len(index.stubs) == 26` against a registry that
  already carried 30 records before this card (31 now).

## Disk

`/` overlay 127G, 99G used, 22G available (83%); `/home/joe/data` 932G, 454G
used, 479G available (49%). `cleanup-small-volume.sh` run after the build.
