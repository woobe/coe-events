# Athens store build — what was run

Build date 2026-12-01. Research bundle `research/athens/2027` (approved round 3:
23 venues, 20 shortlist_ready / 3 lead), city slug `athens-gr`. No git, no
commit, no push, no `memory_bank.md` edit in this card; the manager publishes.

## Pipeline (reproducible)

1. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`.
   The approved `reviewed-inputs.json` is read, never edited (sha256
   `8f744c02…`). Derivations, all recorded in the derived file's `notes`:
   * `holiday_registry.public_jurisdiction_id`, `.federal_jurisdiction_id` and
     `.edition_note` are prose the converter's strict schema rejects; all three
     move verbatim into `notes`. `host_jurisdiction_id` stays `GR:attica`.
   * `event_context` carries calendar row counts (6 dated 2027, 5 related, 1
     major_other), not paired-brief keys, so it moves into `notes` and the
     converter builds the brief from `city_input.json`.
   * `venue_coordinates` carry the research tiers `address_point` (20) and
     `street_centroid` (3); the store's MAP_TIERS take `building` and `street`.
     No pin is promoted to `exact_venue`: the bundle's own note says the point
     is a house-number or street match, never a building or door pin.
   * `declared_gaps` are 15 prose strings; each becomes
     `{kind, text, verified_at}`. The 2027/28 school-lane gap is kind
     `holiday_coverage`; the rest are kind `evidence`.
   * `local_requirements` arrived as four prose sentences (access, alcohol,
     food, insurance). The three dated claims the store requires were built
     from captured pages and the prose is preserved in `notes`:
     - **alcohol** — Presidential Decree 180/1979 (ΦΕΚ Α΄ 46/10-3-1979), the
       licensing framework for shops selling spirits and entertainment venues,
       read from the codified copy at `captures/gr_pd180_1979.html`. Value is
       `route_only`: the licence attaches to a licensed premises, and no captured
       Athens venue page says whether a hired room is covered. A temporary
       event route was not captured and is not asserted.
     - **food** — the Museum of Cycladic Art's venue-hire page: "Catering
       services are provided by our exclusive partner, Begnis Catering."
       (`captures/cycladic_hire.html`). Counts: catering answered on 17 of 23
       records (12 in_house_available, 5 in_house_only), unknown on 6; food
       delivery unknown on all 23.
     - **language** — the EU country profile for Greece: "Official EU
       language(s): Greek" (`captures/eu_greece_profile.html`). Scope is the
       State's administration, not a venue duty; no operator publishes an
       English-language or interpreter service.
   * `sources` gain `title`, `checked_on` and `check_status`.
   Derived sha256 `231f0a5a…`.
2. Conversion against the pinned edition `school_holidays-a76f6ff1`
   (SHA-256 `a76f6ff1…`, 67 scopes, 745 holiday rows, 154 coverage rows):
   `research_to_city_run.py --bundle research/athens/2027 --reviewed-inputs
   build/reviewed-inputs.build.json --registry
   references/editions/school_holidays-a76f6ff1.json --out-dir build
   --updated-at 2026-12-01T22:30:00Z --run-id run-20261201-athens-gr-b1`
   → 23 venues, 6 events, 11 communities, 39 sources.
3. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json … --updated-at
   2026-12-01T22:30:00Z --run-id run-20261201-athens-gr-b1`
   → `city.json`, loss check clean, 23 venue records.
4. `prune_holidays.py` — backs up `city.pre-holiday-prune.json` (67 scopes, 745
   rows, 154 coverage from the edition), keeps the 32 comparison ids plus `GR`
   and `GR:attica`, and writes `holiday-supplement.json` (14 holiday rows, 4
   coverage rows, sha256 `5c1d08ba…`).
5. No closed-venue run: the bundle records no closure and no `venues.closed.json`
   exists; the page states that absence rather than omitting the section.

## Holiday layer: 34 scopes / 353 rows / 87 coverage

- Scopes: **34** = the 32 comparison ids + `GR` + `GR:attica`, the six-layer set.
- Rows: **353** = 339 base + 11 `GR` + 3 `GR:attica`.
- Coverage: **87** = 83 base + 1 `GR` + 3 `GR:attica`.
- Host scope: `GR:attica`; the `GR` public layer is its parent.

### Against Miami (same six-layer shape)

Miami is **34 scopes / 366 rows / 86 coverage**. Athens is **13 rows lower and 1
coverage row higher**, with identical scope count. Base slice is identical
(339 rows / 83 coverage).

- `GR` is **11 rows** against `US-FL`'s **24**. The Greek statutory list has
  nine 2027 observances (1 Jan, 6 Jan, 25 Mar, 1 May, Orthodox Easter Monday,
  15 Aug, 28 Oct, 25 and 26 Dec) plus New Year and Epiphany 2028, which fall
  inside the 2027-01-01..2028-01-07 window. Florida's list is much broader: 20
  dated 2027 legal holidays (two share 15 February) plus 1 January 2028 and
  three state-agency observance rows.
- `GR:attica` is **3 rows**, the same count as `US-FL:mdcps`'s 3 but a different
  shape: Christmas 24 Dec–7 Jan, Orthodox Easter 26 Apr–7 May, summer 22
  Jun–31 Aug, against Miami-Dade's autumn, winter and spring recesses.
- `GR:attica` carries **3 coverage rows** against `US-FL:mdcps`'s 2, because the
  2027/28 Greek school year (2027-09-01..2028-01-07) is an explicit audited
  `pending` unknown: no 2027/28 operation circular was published at access.
- Difference explained: the whole row delta is the narrower Greek national
  statutory list (`-13` host rows), offset on the coverage side by the explicit
  unpublished Greek school-year row (`+1`).

### Orthodox Easter

Orthodox Easter Sunday 2027 is **2 May**. The page therefore places:

- the Greek public holiday `Δευτέρα του Πάσχα · Easter Monday` on **3 May**,
  and `Εργατική Πρωτομαγιά · Labour Day` on **1 May** (a Saturday);
- the `GR:attica` school break `Διακοπές Πάσχα · Easter holidays` across
  **26 April–7 May**, one bar that crosses the April/May month boundary.

In **April** the Greece tab draws the Easter school break from 26 April and the
two city events on 15–17 April (Devoxx Greece 2027 and HAICAI 2027). In **May**
it draws Labour Day (1 May), Easter Monday (3 May), the school break through
7 May, Athens SEO 2027 (12–15 May) and Panathēnea 2027 (26–28 May). The
comparison tabs keep their own fixed dates: UK Early May bank holiday 3 May and
Spring bank holiday 31 May, US Memorial Day 31 May, Canada Victoria Day 24 May,
Germany 1 May / 6 May / 17 May / 27 May, Ireland First Monday in May 3 May.
Because Greek Easter moves with the Orthodox computus, the Greek public and
school bars sit five weeks after Western Easter Sunday (28 March 2027), while
the comparison tabs keep their own Western Easter rows (Germany 22 March–2
April, Ireland 20 March–4 April, UK 5–19 April).

## Gates

- `city_store.py --check`: **OK** (schema city-store/1, 23 venues).
- `prune_holidays.py --check`: every count equals its array — holidays_pruned,
  coverage_pruned, jurisdiction_ids, base_ids_32, host_rows, host_coverage,
  supplement_digest, edition_digest all OK (353/353, 87/87, 34 ids, base 339,
  base coverage 83).
- `school_completeness.py --store research/athens/city/city.json`: **PASS** for
  the owned scope `GR:attica` (shape `gr3`, 3 expected / 3 present / 0 declared
  / 0 gaps). The same three base-edition comparison diagnostics every six-layer
  store carries remain (`GB-ENG:camden/summer`, `GB-NIR/summer`,
  `US-NY:nycps/summer`).
- `city_page.py --store … --out summary/athens-summary.html --school-completeness`:
  wrote 1,516,930 bytes, sha256 `bdecf838…`.
- Manifest: new `athens` entry, `status: published`, both digests repinned
  (store `bb9741f2…`, page `bdecf838…`).
- `city_index.py --site-root .` then `--check`: **ok** — every input agrees and
  both pages are current; every other published page re-renders to its pinned
  digest, so no other city's bytes moved.
- Label gate `tests/calendar_label_gate.py --city athens`: **0 red**.
  `labels: expected=34 painted=34 red=0
  forms={'marker': 1, 'pair': 27, 'full': 7, 'english-only': 5, 'short': 2}`;
  key parity store=18 page=18; G1/G2/G3/G5/G6 GREEN, G4 not asserted (no
  multi-variant school span in the store). Data gaps named by the gate: no
  office-only closure rows; no recorded span in 2027-02, 2027-09 or 2027-11.
- `tab_label_lint.py --page … --store …`: `Greece | US | UK | Canada | Germany |
  Ireland`.
- Layout: no horizontal overflow at 2560/1440/1280/1024/390/320
  (`scrollWidth == clientWidth` at every width); the venue table measures 948 px
  at 1440.
- Page audit: `lang="en"`, one `h1`, three tables each with a caption, skip link
  present, and the page's own store line reads "23 venues, 11 communities, 6
  events, 353 holiday rows and 87 coverage rows".

## Skill-side edits this card needed

- `scripts/city_calendar.py` — `SPANS_AUTHORITIES["GR:attica"]`,
  `SPANS_JURISDICTION_LABELS["GR"]/"GR:attica"` and
  `SPANS_COUNTRY_SHORT_NAMES["greece"]`.
- `scripts/city_page.py` — `PAGE_PROFILES["athens-gr"]`, shaped on `rome-it`
  (layered six-tab calendar, reading order UK, Canada, Germany, Ireland, US;
  Greece first), plus a `closed_note` stating that no closure was recorded.
- `tests/test_city_calendar_spans.py` — `TAB_LABELS_BY_HOST["athens"]`
  (Greece-first).
- `assets/flags/gr.svg` — Greece flag from `flagcdn.com` (public domain),
  recorded in `assets/flags/flags.md`; `city_index.py` refuses a published
  country code with no local flag.

## Pre-existing failures (not caused by this card)

`test_every_host_tab_is_the_approved_short_country_name` still raises
`KeyError: 'boston'` because `TAB_LABELS_BY_HOST` has no rows for Boston,
Seattle and Los Angeles. Athens' row is present and its rendered labels match
it exactly. The same failure was recorded by the Miami build.

## Disk

`/` overlay 127G, 105G used, 17G available (87%); `/home/joe/data` 932G, 437G
used, 496G available (47%).
