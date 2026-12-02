# Taipei store build — what was run

Build date 2026-12-02. Research bundle `research/taipei/2027` (approved round 3:
23 live rooms, 20 shortlist_ready / 3 lead, 0 closed), city slug `taipei-tw`.
No git, no commit, no push, no `memory_bank.md` edit in this card; the manager
publishes.

## Pipeline (reproducible)

1. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the derived file's `notes`:
   * `holiday_registry.public_jurisdiction_id` and `.edition_note` are prose the
     converter's strict schema rejects; both move verbatim into `notes`.
     `host_jurisdiction_id` is `TW:taipei`; `TW` is its national parent.
   * `event_context` carries the FX block (TWD/USD at 32.903759,
     open.er-api.com, 2026-12-02) the converter does not accept, so it moves
     into `notes`; the paired brief is built from `city_input.json` (50 pax, 8 h
     fallback, 12 h preferred, 09:00 start).
   * the approved `stats` summary block stays in `reviewed-inputs.json` and is
     not copied (the converter refuses unknown keys rather than dropping them).
   * 23 venue coordinates are built from `venues.raw.json` itself: 20
     `building`, 3 `street`. Nothing is promoted.
   * `declared_gaps` are 16 prose strings → `{kind:"evidence", text,
     verified_at}`. All 16 are carried unchanged.
   * `local_requirements` arrived as four prose sentences (alcohol, food,
     insurance, language). The three dated claims the store requires were built
     from captured pages:
     - **alcohol** — 市府會議中心 使用須知 prints `本中心提供餐飲代訂服務(費用另計)
       … 可依照您的活動型態，提供各式價位中式便當、西式餐盒、自助式茶點、熟食外燴、
       雞尾酒等。` (`captures/gtb_cityhall.txt`). That is the only captured page
       that names 雞尾酒 at all, and it names it as a catering menu line, not a
       licence. Value state `unknown`; no licensing-authority page captured.
     - **food** — TICC's price list 備註 3: `餐飲不得自帶。自帶餐飲除應立即撤除外，
       主辦單位應繳交違約金每日10,000元/每攤位或20,000元/會議室。`
       (`captures/ticc_pricelist.txt`), repeated on the 201A room page. Catering
       answered on 9 of 23 (4 in_house_only, 2 in_house_available, 3
       outside_allowed); delivery `no` on 4 and unknown on 19.
     - **language** — TICC's room page is Chinese with no English equivalent
       (`5. 本中心會議茶點及餐盒(含攤位贈送點心)禁止自帶。`); W Taipei's Marriott
       page is English (`Events & Weddings | W Taipei`). Scoped as a
       site-language observation, not a statutory right.
   * `sources` (29 URLs) gain `checked_on: 2026-12-02` and `check_status`.
2. `build/add_city_stub.py` — `references/cities.json` had no `taipei-tw` stub,
   so the converter refused the run (`city_slug 'taipei-tw' is not in
   references/cities.json`). The stub was added with `Asia/Taipei`, `TWD`,
   bilingual, 50 km, a whole-2027 window, the alias set and the tier evidence
   (AI Tinkerers Taipei, GDG Taipei, ETHTaipei, COMPUTEX 2027).
3. Conversion against the pinned edition `school_holidays-3ae3ddec`
   (SHA-256 `3ae3ddec…`, 83 scopes, 905 holiday rows, 199 coverage rows — the
   live registry's own bytes):
   `research_to_city_run.py --bundle research/taipei/2027
   --reviewed-inputs build/reviewed-inputs.build.json --registry
   references/editions/school_holidays-3ae3ddec.json --out-dir build
   --updated-at 2026-12-02T16:20:00Z --run-id run-20261202-taipei-tw-b1`
   → 23 venues, 3 events, 8 communities, 34 sources.
4. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json --updated-at
   2026-12-02T16:20:00Z` → 23 venues, loss check clean, `noop=false`.
5. No closed-venue merge: `research/taipei/2027/venues.closed.json` is `[]`.
   **The bundle has no closed venues.**
6. `prune_holidays.py` — backs up `city.pre-holiday-prune.json` (83 scopes, 905
   rows, 199 coverage from the edition), keeps the 32 comparison ids plus `TW`,
   `TW:taipei`, and writes `holiday-supplement.json` (24 holiday rows, 7
   coverage rows, sha256 `c24c68ee…`).

## Holiday layer: 34 scopes / 368 rows / 95 coverage

- Scopes: **34** = the 32 comparison ids + `TW` + `TW:taipei`, the six-layer set.
- Rows: **368** = 344 base + 22 `TW` + 2 `TW:taipei`.
- Coverage: **95** = 88 base + 2 `TW` + 5 `TW:taipei`.
- Host scope: `TW:taipei`; `TW` is its national parent and its public layer.

### Against Hanoi (same six-layer shape, older edition)

Hanoi is **34 scopes / 350 rows / 91 coverage**. Taipei is **34 / 368 / 95**.
The scope count is identical — both cities keep the same 32 comparison ids plus
two host scopes — so every difference is rows or coverage rows:

- **Base slice: 344 vs 339 rows and 88 vs 83 coverage rows (+5 / +5).** The
  difference is not Taipei's: Hanoi pins `d08e3d28` (80 scopes, 854 rows) and
  Taipei pins the current `3ae3ddec` (83 scopes, 905 rows). The whole base delta
  is `CA-ON`, which gained five holiday rows (winter break 21 December 2026-1
  January 2027, March break 15-19 March, Easter Monday 29 March, summer break 1
  July-31 August 2027 and the next winter break 20 December 2027-2 January 2028)
  and five school coverage rows.
- **Host slice: 24 vs 11 rows, 7 vs 8 coverage rows (+13 / −1).** Hanoi carries
  10 `VN` + 1 `VN:hanoi`; Taipei carries 22 `TW` + 2 `TW:taipei`.
- **The Lunar New Year block.** Taipei stores the 4-10 February 2027 block as
  four dated `TW` rows — `小年夜` 4 February, `除夕` 5 February, `春節` 6-8
  February (初一 Saturday, 初二 Sunday, 初三 Monday) and `補假（春節）` 9-10
  February for the weekend days — seven painted days. Hanoi stores its Tết
  block as two rows (`Tết Nguyên đán Đinh Mùi` 4-8 February and `Nghỉ bù Tết
  Nguyên đán` 9-10 February), also seven days. The row split differs because
  Taiwan's 紀念日及節日實施條例 names 小年夜 and 除夕 as separate holidays and
  prints a separate 補假 row, not because the block is longer.
- **The January–February school break.** Taipei's `TW:taipei` layer carries the
  winter break as a *dated school row*: `寒假` 21 January-10 February 2027 (21
  days), which starts eleven days before the Lunar New Year block and ends on
  the block's last day. Hanoi's equivalent is **not a row**: the Sở published no
  dated 2026-27 pupil Tết break, so `VN:hanoi` declares the 15 January-28
  February bracket as a **pending coverage row** (`absence_breaks:
  ["lunar-new-year"]`, `absence_kind: "pending"`) and the completeness gate
  reports it as a gap. The break is painted by Taipei and declared by Hanoi, but
  that does not explain the host-slice deltas above: `VN:hanoi`'s bracket is a
  coverage row, not a dated holiday row, and both host layers carry exactly one
  `absence_kind: "pending"` coverage row (Taipei's is `TW:taipei`, 8 January-30
  June 2028). The +13 rows are the layer sizes — 22 `TW` + 2 `TW:taipei`
  against 10 `VN` + 1 `VN:hanoi` — and the −1 coverage is 7 against 8, the same
  one-pending-row shape on both sides.

### Taipei's own layer on the page

`TW` paints 22 public bars; `TW:taipei` paints two school bars — `寒假 · Winter
break` (21 January-10 February, overlapping the Lunar New Year block) and
`暑假 · Summer break` (1 July-29 August; its end is the 教育部 辦法 第4條
principle, `needs_human_verify`, and the page says so rather than presenting it
as a city-printed date). No `補行上班` row exists, so none is drawn.

## One label fix (recorded, data-only)

The approved row `Smart City Summit & Expo 2027 (臺北智慧城市展)` is an English
brand with the government page's Chinese name in parentheses. The calendar's
script test reads any CJK as a non-Latin name, so the row painted
`data-gloss="missing"` while every holiday row carried its gloss. `build/
fix_event_gloss.py` keeps both strings the bundle already holds: the recorded
name becomes the Chinese `臺北智慧城市展` and the approved English title becomes
`name_en`. The row now paints `臺北智慧城市展 · Smart City Summit & Expo 2027`
like every other Chinese row. No date, source, evidence or question changed, and
`holiday_gloss_lint.py` reports `PASS: 24 non-Latin store holiday labels, all
glossed`.

## Gates

- `city_store.py --check research/taipei/city/city.json` (pinned edition and the
  default live registry): **OK** (schema city-store/1, 23 venues).
- `prune_holidays.py --check`: every count equals its array —
  holidays_pruned, coverage_pruned, jurisdiction_ids, base_ids_32, host_rows,
  host_coverage, supplement_digest, edition_digest all OK (368/368, 95/95, 34
  ids, base 344, base coverage 88).
- `school_completeness.py --store research/taipei/city/city.json`: **PASS** for
  the owned scope `TW:taipei` (shape `tw2`, 2 expected / 2 present / 0 declared
  / 0 gaps). The three base comparison diagnostics every six-layer store carries
  remain (`GB-ENG:camden/summer`, `GB-NIR/summer`, `US-NY:nycps/summer`).
- `holiday_gloss_lint.py research/taipei/city/city.json`: **PASS**, 24
  non-Latin labels all glossed.
- `city_page.py --store … --out summary/taipei-summary.html` → 1,542,517 bytes,
  sha256 `2a6ca7ef…`. A second render to a scratch path is byte-identical
  (`2a6ca7ef…`), so the render is deterministic.
- Manifest: no planned `taipei` stub existed in `research/published-cities.json`
  (the same was true of Hanoi), so `build/repin_manifest.py` added the entry as
  `status: published` (region `asia`, country `tw`) with both digests repinned
  (store `50a4bc75…`, page `2a6ca7ef…`). `assets/flags/tw.svg` was retrieved
  from `flagcdn.com` because `city_index.py` refuses a country with no local
  flag.
- `city_index.py --site-root .` then `--check`: **ok — every input agrees and
  both pages are current**; 31 records, 29 published across four regions;
  **Asia renders 11 cities**, and the Taipei card links
  `summary/taipei-summary.html` with the `tw` flag.
- `holiday_store_lanes.py --check` failed because the generated inventory
  predated the Taipei store (and three earlier city builds); `--write`
  regenerated it to 29 stores / 184 pairs / 78 authorities. The diff only
  **adds** lanes — `TW`, `TW:taipei`, `VN`, `VN:hanoi`, `VN:hcmc`, `AU-VIC`,
  `AU-VIC:dte` — and removes none. `--check` now passes.
- Label gate `tests/calendar_label_gate.py --input-page
  summary/taipei-summary.html --city taipei-tw`: **0 red**.
  `labels: expected=39 painted=39 red=0
  forms={'marker': 8, 'pair': 37, 'english-only': 4, 'full': 2}`;
  key parity store=26 page=26 missing=0 extra=0; G1/G2/G3/G5/G6 GREEN, G4 not
  asserted (no multi-variant school span in the store). Data gaps named by the
  gate: no office-only closure rows; no recorded span in 2027-11.
- One false-positive gone: before `build/fix_event_gloss.py` the gate also
  reported `missing English gloss: 1 span(s)`; the final page reports none.

### The two spans the card names, row by row (1440 and 390)

Winter break `taiwan-22` (`寒假 · Winter break`, 21 January-10 February) touches
four week rows — 18 January, 25 January, 1 February, 8 February — and paints
`pair` with the Chinese name and its English gloss on **every one of them at
both widths** (`observed_text` `寒假Winter break`, `visible: true`).

Lunar New Year block (4-10 February) touches two week rows:

- Week 1 February (4-7 February): `小年夜 · Chinese New Year's Eve eve (Little
  New Year)` and `除夕 · Lunar New Year's Eve` each `pair` at 1440; at 390 those
  two 1-cell rows reduce to the sanctioned marker, whose accessible name is
  `Full name: 小年夜 · Chinese New Year's Eve eve (Little New Year)` / `Full
  name: 除夕 · Lunar New Year's Eve`. `春節 · Lunar New Year` is `pair` at both
  widths.
- Week 8 February (8-10 February): `春節` is `pair` at 1440 and `english-only`
  (`Lunar New Year`) at 390 for its 1-cell continuation; `補假（春節） · Lunar
  New Year compensatory holiday` is `pair` at 1440 and a marker on its 2-cell
  row at 390, accessible name `Full name: 補假（春節） · Lunar New Year
  compensatory holiday`.

So the block carries a visible Chinese + English name on both touched week rows
at 1440, and at 390 the three narrowest rows (one 1-cell, one 1-cell, one 2-cell)
reduce down the approved ladder (pair → English-only → marker on 1–2-cell rows
only), with the full `Chinese · English` name kept in the marker's accessible
name and in the calendar details list. The gate scores all of them GREEN.

## Disk

`df` after the build: `/` (overlay) 101 G used, **20 G available**, 84 %;
`/home/joe/data` 454 G used, 479 G free. `cleanup-small-volume.sh` was run.
