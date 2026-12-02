# Shanghai store build — what was run

Build date 2026-12-02. Research bundle `research/shanghai/2027` (approved round 3:
28 live rooms, 28 shortlist_ready / 0 lead / 0 eligible, 0 closed), city slug
`shanghai-cn`. No git, no commit, no push, no `memory_bank.md` edit in this card;
the manager publishes.

## Pipeline (reproducible)

1. `build/add_city_stub.py` — Shanghai had no stub in `references/cities.json`,
   so `research_to_city_run.py` refused the run. The stub was added with
   `Asia/Shanghai`, `CNY`, bilingual, 50 km, a whole-2027 window, aliases
   `Shanghai / Shanghai City / Shanghai Municipality / 上海 / 上海市` and the
   resolver's own `normalize()` output as `search_keys`. Impact Hub `ih-088`
   carries raw region `Asia Pacific` against the stub `Asia`, so the stub
   declares the v2.12 explicit opt-in `hub_region_matches: ["Asia", "Asia
   Pacific"]`; there is no generic Asia Pacific -> Asia map.

2. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the derived file's `notes`:
   * `holiday_registry.public_jurisdiction_id` and `.edition_note` are prose the
     converter's strict schema rejects; both move verbatim into `notes`.
     `host_jurisdiction_id` is `CN:shanghai`; `CN` is its national parent.
   * `event_context` carries the FX block (CNY/USD at 6.677358,
     open.er-api.com, 2026-12-02) the converter does not accept, so it moves
     into `notes`; the paired brief is built from `city_input.json` (50 pax, 8 h
     fallback, 12 h preferred, 09:00 start).
   * the approved `stats` summary, `photos_note` and `shortlist` projection stay
     in `reviewed-inputs.json` and are not copied (the converter refuses keys it
     does not know rather than dropping them).
   * 24 venue coordinates are building pins from `venues.raw.json` itself. The
     four Hualuxe Hengshan Road Twelve rooms have no building match for
     衡山路12号; a saved Photon lookup for `衡山路 上海` returns the street way
     (`captures/geo/hualuxe-hengshan-street.json`), so those four carry a
     `street` tier pin, never a guessed building point.
   * `declared_gaps` are 20 prose strings → `{kind:"evidence", text,
     verified_at}`. All 20 are carried, with the coordinate gap restated for the
     four street pins.
   * `local_requirements` arrived as five prose sentences (alcohol, food,
     foreign guests, language, payment). The three dated claims the store
     requires were built from captured pages:
     - **alcohol** — the German Centre 会议中心 page's 服务 list names an in-house
       catering company (`楼内现有的餐饮公司可提供选择`) and coffee/tea/soft
       drinks/snacks, but no captured page states an alcohol licence, a bar
       service or who would hold a licence. Value state `unknown`; all 28
       records unknown.
     - **food** — same German Centre line: `楼内现有的餐饮公司可提供选择`,
       `可根据需要提供咖啡、茶、软饮和小茶点`. Catering answered on 3 of 28
       (all German Centre, in_house_available); delivery unknown on 28.
     - **language** — the German Centre page carries a `Deutsch / English`
       switcher; the 会小二 pages are Chinese-only and Fairmont publishes a
       Chinese meetings page. Scoped as a site-language observation, not a
       statutory right. No interpreting service is claimed.
   * `sources` (28 URLs) gain `checked_on: 2026-12-02` and `check_status`.

3. Conversion against the pinned edition `school_holidays-3778bbbb`
   (SHA-256 `3778bbbb…`, 86 scopes, 957 holiday rows, 207 coverage rows):
   `research_to_city_run.py --bundle research/shanghai/2027
   --reviewed-inputs build/reviewed-inputs.build.json --registry
   references/editions/school_holidays-3778bbbb.json --out-dir build
   --updated-at 2026-12-02T20:00:00Z --run-id run-20261202-shanghai-cn-b1`
   → 28 venues, 2 events, 8 communities, 28 sources.

4. `build/fix_unsourced_pins.py` patches the converter's `city-run.json` only:
   the four Hualuxe rooms get the saved street pin above. The approved bundle is
   not edited.

5. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json --registry
   references/editions/school_holidays-3778bbbb.json --updated-at
   2026-12-02T20:00:00Z --run-id run-20261202-shanghai-cn-b1` → 28 venues,
   loss check clean, `noop=false`.

6. `build/fix_event_gloss.py` — the two approved event rows carried an English
   brand with the organiser's Chinese name in parentheses; the script test read
   the CJK as an unglossed name. The store now prints the Chinese name in `name`
   and the English brand in `name_en` (`世界移动通信大会·上海 · MWC27 Shanghai`,
   `第十届中国国际进口博览会 · 10th China International Import Expo`). No date,
   source, evidence, score or question changed.

7. `prune_holidays.py` — backs up `city.pre-holiday-prune.json` (86 scopes, 957
   rows, 207 coverage from the edition), keeps the 32 comparison ids plus `CN`,
   `CN:shanghai`, and writes `holiday-supplement.json` (15 holiday rows, 4
   coverage rows).

## Holiday layer: 34 scopes / 359 rows / 92 coverage

- Scopes: **34** = the 32 comparison ids + `CN` + `CN:shanghai`, the six-layer set.
- Rows: **359** = 344 base + 13 `CN` + 2 `CN:shanghai`.
- Coverage: **92** = 88 base + 2 `CN` + 2 `CN:shanghai`.
- Host scope: `CN:shanghai`; `CN` is its national parent and its public layer.

### Against Taipei (same six-layer shape, newer edition)

Taipei is **34 scopes / 368 rows / 95 coverage**. Shanghai is **34 / 359 / 92**.
The scope count is identical — both keep the same 32 comparison ids plus two host
scopes — so every difference is rows or coverage rows:

- **Base slice: identical 344 rows / 88 coverage.** Both stores pin an edition
  whose 32 comparison ids carry the same 344 holiday and 88 coverage rows, so the
  entire difference is the host layer.
- **Host slice: 15 vs 24 rows (−9), 4 vs 7 coverage (−3).**
  - `CN` carries 13 rows against `TW`'s 22. Taiwan's 紀念日及節日實施條例 row split
    (小年夜, 除夕, 春節, 補假（春節） ...) produces more dated rows; China's
    State Council notice folds the Spring Festival into one nine-day row and
    prints five separate 调休 workdays.
  - `CN:shanghai` carries 2 school rows, the same count as `TW:taipei` (2).
  - `CN` carries 2 coverage rows, the same count as `TW` (2).
  - `CN:shanghai` carries 2 coverage rows against `TW:taipei`'s 5 (−3): Taipei
    splits its 2027/28 pending year into more attested/pending brackets.

### Spring Festival and the five make-up workdays

The Spring Festival block is **5–13 February 2027, nine printed days** (农历除夕
5 February through 正月初八 13 February; 正月初一 is Saturday 6 February). It is
stored as **one dated `CN` `public_holiday` row** and paints as one bar across the
1–7 and 8–14 February week rows.

Five **调休上班日 (compensatory workdays)** are printed for 2027 and stored as
their own `substitute_workday` kind, never as holidays:

- 31 January (Sunday) — Spring Festival
- 14 February (Sunday) — Spring Festival
- 8 May (Saturday) — Labour Day
- 26 September (Sunday) — National Day
- 9 October (Saturday) — National Day

**Verified in the store:** all five are `kind: substitute_workday`, and no
`public_holiday` row shares any of those dates. **Verified in the rendered page:**
the calendar's holiday layer paints 0 bars on those five dates; the strings
`substitute_workday` and `春节调休上班日` do not occur in the page, and the dates
appear only in the declared-gap prose that says they are stored as workdays, never
as holidays. So the treatment is **exclusion from holiday spans**, not a coloured
non-holiday bar.

### Shanghai's own layer on the page

`CN` paints 7 public bars; `CN:shanghai` paints two school bars — `寒假 · Winter
break` (23 January–21 February, overlapping the Spring Festival block) and
`暑假 · Summer break` (1 July–31 August). No office-only row exists, so none is
drawn; the page names that as a declared gap. Chinese names keep the registry's
English gloss.

## Gates

- `city_store.py --check research/shanghai/city/city.json` (pinned edition and
  the default live registry): **OK** (schema city-store/1, 28 venues).
- `prune_holidays.py --check`: every count equals its array —
  holidays_pruned, coverage_pruned, jurisdiction_ids, base_ids_32, host_rows,
  host_coverage, supplement_digest, edition_digest all OK (359/359, 92/92,
  34 ids, base 344, base coverage 88).
- `school_completeness.py --store research/shanghai/city/city.json`: **PASS**
  for the owned scope `CN:shanghai` (shape `cn-shanghai`, 2 expected / 2 present
  / 0 declared / 0 gaps). The three base comparison diagnostics every six-layer
  store carries remain (`GB-ENG:camden/summer`, `GB-NIR/summer`,
  `US-NY:nycps/summer`).
- `holiday_gloss_lint.py research/shanghai/city/city.json`: **PASS**, 15
  non-Latin store holiday labels, all glossed.
- `city_page.py --store … --out summary/shanghai-summary.html
  --school-completeness` → 1,561,465 bytes, sha256 `ee46631f…`.
- Manifest: no planned `shanghai` stub existed, so `build/repin_manifest.py` added
  the entry as `status: published` (region `asia`, country `cn`) with both
  digests repinned (store `fc59a1b3…`, page `ee46631f…`). No other city entry was
  touched. `assets/flags/cn.svg` was retrieved from `flagcdn.com` because
  `city_index.py` refuses a country with no local flag.
- `city_index.py --site-root .` then `--check`: **ok — every input agrees and
  both pages are current**; 37 records, 33 published across four regions;
  **Asia renders 12 cities**, and the Shanghai card links
  `summary/shanghai-summary.html` with the `cn` flag.
- `holiday_store_lanes.py --check` failed because the generated inventory
  predated the Shanghai store; `--write` regenerated it to 35 stores / 197 pairs /
  84 authorities. `--check` now passes.
- Label gate `tests/calendar_label_gate.py --input-page
  summary/shanghai-summary.html --city shanghai-cn`: **0 red**.
  `labels: expected=30 painted=30 red=0 forms={'pair': 30}`;
  key parity store=11 page=11 missing=0 extra=0; G1/G2/G3/G5/G6 GREEN,
  G4 not asserted (no multi-variant school span in the store).
  Data gaps named by the gate: no office-only closure rows; no recorded span in
  2027-03 or 2027-12.

## Closed venues

`research/shanghai/2027/venues.closed.json` is `[]`. **The bundle has no closed
venues** — no Shanghai venue in the candidate set was evidenced as closed on an
operator page. All 28 records carry `lifecycle: open`. That absence is not
evidence that no Shanghai venue has closed, and the bundle's declared gap says so.

## Disk

`df` after the build and `cleanup-small-volume.sh`: `/` (overlay) 102 G used,
**20 G available**, 85 %; `/home/joe/data` 458 G used, 475 G free.
