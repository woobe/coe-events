# Hanoi store build — what was run

Build date 2026-12-02. Research bundle `research/hanoi/2027` (approved round 3:
24 live rooms, 21 shortlist_ready / 3 lead, 0 closed), city slug `hanoi-vn`.
No git, no commit, no push, no `memory_bank.md` edit in this card; the manager
publishes.

## Pipeline (reproducible)

1. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the derived file's `notes`:
   * `holiday_registry.public_jurisdiction_id` and `.edition_note` are prose the
     converter's strict schema rejects; both move verbatim into `notes`.
     `host_jurisdiction_id` is `VN:hanoi`; `VN` is its national parent.
   * `event_context` carries the FX block (VND/USD at 25,990 from Vietcombank,
     2026-12-02) the converter does not accept, so it moves into `notes`; the
     paired brief is built from `city_input.json` (50 pax, 8 h fallback, 12 h
     preferred, 09:00 start).
   * 24 venue coordinates are built from `venues.raw.json` itself: 16
     `building`, 5 `street`, 3 `area` (the three InterContinental Westlake
     rooms share the 1A Nghi Tam area response). Nothing is promoted.
   * `declared_gaps` are 17 prose strings → `{kind:"evidence", text,
     verified_at}`. All 17 are carried unchanged.
   * `local_requirements` arrived as four prose sentences (alcohol, food,
     insurance, language). The three dated claims the store requires were built
     from captured pages:
     - **alcohol** — the Cvent listing for Melia Hanoi answers "What is the
       venue's policy on alcohol service?" with "No Information Available"
       (`captures/cvent_melia.txt`; the Lotte and InterContinental listings
       print the same). Value state `unknown`; no licensing authority page was
       captured.
     - **food** — Toong Phan Boi Chau: "We are able to cater for up to 70-150
       people". Catering answered on 16 of 24 (16 in_house_available); delivery
       unknown on all 24.
     - **language** — Vplace's home page is Vietnamese only ("Vplace - Chuyên
       cung cấp dịch vụ hạ tầng số 1 Hà Nội"); the Toong pages are English.
       Scoped as a site-language observation, not a statutory right.
   * `sources` (32 URLs) gain `checked_on: 2026-12-02` and `check_status`.
2. Conversion against the pinned edition `school_holidays-d08e3d28`
   (SHA-256 `d08e3d28…`, 80 scopes, 854 holiday rows, 188 coverage rows — the
   same edition the Ho Chi Minh City store pins):
   `research_to_city_run.py --bundle research/hanoi/2027
   --reviewed-inputs build/reviewed-inputs.build.json --registry
   references/editions/school_holidays-d08e3d28.json --out-dir build
   --updated-at 2026-12-02T15:40:00Z --run-id run-20261202-hanoi-vn-b1`
   → 24 venues, 2 events, 6 communities, 37 sources.
3. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json` → 24 venues, loss check clean,
   `noop=false`.
4. No closed-venue merge: `research/hanoi/2027/venues.closed.json` is `[]`.
   **The bundle has no closed venues.**
5. `prune_holidays.py` — backs up `city.pre-holiday-prune.json` (80 scopes, 854
   rows, 188 coverage from the edition), keeps the 32 comparison ids plus `VN`,
   `VN:hanoi`, and writes `holiday-supplement.json` (11 holiday rows, 8 coverage
   rows, sha256 `2efc6dad…`).

## Holiday layer: 34 scopes / 350 rows / 91 coverage

- Scopes: **34** = the 32 comparison ids + `VN` + `VN:hanoi`, the six-layer set.
- Rows: **350** = 339 base + 10 `VN` + 1 `VN:hanoi`.
- Coverage: **91** = 83 base + 2 `VN` + 6 `VN:hanoi`.
- Host scope: `VN:hanoi`; `VN` is its national parent and its school scope.

### Against Ho Chi Minh City (same edition, same six-layer shape)

Counts are **identical**: 34 scopes / 350 rows / 91 coverage, and the base slice
is identical in both (339 rows / 83 coverage), because both cities keep the same
32 comparison ids and the same `VN` national layer. The difference is entirely
inside the `VN:hanoi` school layer:

- **Summer break** — HCMC `2027-05-31..2027-08-23`; Hanoi
  `2027-05-31..2027-08-28`. Hanoi's summer is five days longer.
- **Return / coverage breakpoints** — HCMC attests summer to 16 August, the
  early-entry return to 23 August, and the whole-school year from 24 August
  (grades 1, 5, 6, 9, 10 and 12 return 17 August; the others 24 August). Hanoi
  attests summer to 21 August, the early return to 28 August, and the
  whole-school year from 29 August (grades 1, 9 and 12 return 22 August; the
  others 29 August).
- Everything else in the school layer is the same: semester I ends before 18
  January, the year ends before 31 May, khai giảng 5 September, and the pupil
  Tết break is a **pending** bracket `2027-01-15..2027-02-28` in both cities
  (`absence_breaks: ["lunar-new-year"]`, `absence_kind: "pending"`), because
  neither Sở published a dated 2026-2027 pupil Tết break at the access date.

### Tết on the page

The Tết run is **two bars covering 4-10 February 2027 (seven days)**:

- `Tết Nguyên đán Đinh Mùi · Lunar New Year (Tết, five statutory days)` —
  4-8 February, painted in the 1-7 February row (4 cells) and the 8-14 February
  row (1 cell).
- `Nghỉ bù Tết Nguyên đán · Tết compensatory days` — 9-10 February, painted in
  the 8-14 February row (2 cells).

The label gate audits both spans at 1440 and 390 and returns 0 red; the audit
records `pair` on the wide rows and `english-only` on the narrow 1-cell
continuation, both named. The brief's nine-day practical closure (5-13
February) is planning guidance in the bundle, not a dated row, and is not
painted.

## Gates

- `city_store.py --check --registry <d08e3d28>` and with the default live
  registry: **OK** (schema city-store/1, 24 venues).
- `prune_holidays.py --check`: every count equals its array — holidays_pruned,
  coverage_pruned, jurisdiction_ids, base_ids_32, host_rows, host_coverage,
  supplement_digest, edition_digest all OK (350/350, 91/91, 34 ids, base 339,
  base coverage 83).
- `school_completeness.py --store research/hanoi/city/city.json`: **FAIL,
  named gap** for the owned scope `VN:hanoi` (shape `vn2`, 2 expected / 1
  present / 0 declared / 1 gap): `VN:hanoi/lunar-new-year` — the Sở Giáo dục và
  Đào tạo Hà Nội had published no 2026-2027 pupil Tết break at the access date,
  and the coverage row 2027-01-15..2027-02-28 declares `lunar-new-year` pending
  (authority named, checked 2026-12-02). The three base comparison diagnostics
  every six-layer store carries remain (`GB-ENG:camden/summer`,
  `GB-NIR/summer`, `US-NY:nycps/summer`).
- `city_page.py --store … --out summary/hanoi-summary.html` → 1,512,515 bytes,
  sha256 `5d933981…`. A second render to a scratch path is byte-identical
  (`5d933981…`), so the render is deterministic.
- Manifest: new `hanoi` entry (region `asia`, country `vn`), `status:
  published`, both digests repinned (store `e4d4f758…`, page `5d933981…`). No
  planned stub existed in `research/published-cities.json`, so the entry was
  added as published rather than flipped.
- `city_index.py --site-root .` then `--check`: **ok** — 30 records, 28
  published across four regions; **Asia renders 10 cities**.
- Label gate `tests/calendar_label_gate.py --input-page
  summary/hanoi-summary.html --city hanoi-vn`: **0 red**.
  `labels: expected=29 painted=29 red=0
  forms={'english-only': 7, 'pair': 26, 'marker': 2, 'full': 2}`;
  key parity store=13 page=13; G1/G2/G3/G5/G6 GREEN, G4 not asserted (no
  multi-variant school span in the store). Data gaps named by the gate: no
  office-only closure rows; no recorded span in 2027-03, 2027-10, 2027-12.
