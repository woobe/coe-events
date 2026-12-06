# Paris store build — what was run

Build date 2026-12-05. Research bundle `research/paris/2027` (24 assessed
venues — 14 shortlist_ready / 10 lead / 0 eligible / 0 closed — plus 10
organiser-dated 2027 calendar rows and 10 communities), city slug `paris-fr`.
No git, no commit, no push, no `memory_bank.md` edit in this card; the manager
publishes.

## Pipeline (reproducible)

1. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the built file's `notes`:
   * `venue_coordinates` are deliberately absent from the approved file (its own
     gap 7 says so; `city_input.json` states "the coordinate precision tier is a
     store-build decision, not made here"). One entry per venue is derived from
     the record's OWN recorded geocode evidence — `evidence.coordinates`,
     `evidence.geo_provenance` or `evidence.geo_note` — quoting the record's words
     verbatim. Result: **22 `building`, 2 `street`, 0 `area`, 0 `exact_venue`**;
     nothing is promoted and no pin is claimed more precisely than its recorded
     evidence states. The two `street` venues are Choose and Work (the published
     address is street-level only, no house-number node) and Galerie 24B (the
     record's own words: platform pins "at street level … NOT a building-verified
     point for number 24 bis").
   * **Tour Initiale is the one judgment call.** The record calls its hit "an
     address-level point … not a venue-confirmed pin", but the recorded OSM
     feature is a house-number node (type `house`, display_name "1, Terrasse
     Bellini") at the address verified from the Paris La Défense datasheet — the
     same evidence class the Impact Café record itself calls a "building-level
     point". Tier `building`; the record's caveat rides verbatim in the claim
     quote so a reviewer can demote it to `area` if preferred.
   * Liberté Living Lab carries two spaces (16 rue du Caire official + 9 rue
     d'Alexandrie Privateaser); the store pin is the primary point at the
     official address, both venue-tagged in the bundle. La Gaîté Lyrique is the
     venue relation centroid matching the operator address (the display_name's
     "75012" is a recorded OSM data quirk).
   * `event_context`, `holiday_registry`, `local_requirements`, `sources` and
     `declared_gaps` already arrive in converter-acceptable shape and pass
     through unchanged. `local_requirements` carries four dated claims (language,
     alcohol, food and the researched insurance axis); the store validator
     requires the first three, each a dated claim with value/verified_at/
     source_url/source_locator/quote/language — all present, all `open_question`
     (no authority asserts a hired-room alcohol or event-language right).
   * `photos` are deliberately not supplied: the approved gap 7 withholds photo
     records (photos.raw.json was still being produced by the parallel packaging
     card and is unreviewed here). The converter carries only reviewed photos, so
     the store carries none; a later page card may add reviewed ones. Nothing is
     invented.
   * The five mandatory calendar sources (miragather.com ×3,
     aitinkerers.org/all_cities, luma.com/decentralized_ai_events?period=past)
     are not re-checked in this run (the approved notes say so); the converter
     records them honestly as `not_checked` with no date rather than an invented
     one.
2. Conversion against the pinned edition `school_holidays-eee7c8a6` (SHA-256
   `eee7c8a6…`, byte-identical to the live registry: 88 scopes, 971 holiday
   rows, 209 coverage rows — the Paris cohort edition carrying the FR and
   FR:paris layers):
   `research_to_city_run.py --bundle research/paris/2027 --reviewed-inputs
   build/reviewed-inputs.build.json --registry
   references/editions/school_holidays-eee7c8a6.json --out-dir build
   --updated-at 2026-12-05T21:30:00Z --run-id run-20261205-paris-fr-b1`
   → 24 venues, 10 events, 0 shells, 10 communities, 61 sources.
3. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json --registry <edition>
   --updated-at 2026-12-05T21:30:00Z` → 24 venue records (14 open, 10 lead, 0
   closed, 0 eligible), 10 events, 10 communities, loss check clean,
   `noop=false`, 0 conflicts, 0 pending matches.
4. `prune_holidays.py` — backs up `city.pre-holiday-prune.json`, keeps the 32
   comparison ids plus `FR` and `FR:paris`, and writes `holiday-supplement.json`
   (14 holiday rows, 2 coverage rows, sha256 `53bffcef…`).
5. Re-merge noop proof: `city_store.py --merge-run build/city-run.json --store
   city.json --out <scratch>` → `noop=true` and a byte-identical serialised
   output (sha256 `e92aba0f…` on both the store and the re-merge), so the merge
   is deterministic and a replay changes nothing.

## Holiday layer: 34 scopes / 358 rows / 90 coverage

- Scopes: **34** = the 32 comparison ids + `FR` + `FR:paris`, the six-layer set.
- Rows: **358** = 344 base + 11 `FR` + 3 `FR:paris`.
- Coverage: **90** = 88 base + 1 `FR` + 1 `FR:paris`.
- Host scope: `FR:paris`; `FR` is its national parent and public layer.

### The Paris layer on the registry

- **`FR` 11 public rows** — the eleven 2027 statutory dates printed by Service
  Public (Jour de l'an 1 Jan, Lundi de Pâques 29 Mar, Fête du travail 1 May,
  Ascension 6 May, Victoire 1945 8 May, Lundi de Pentecôte 17 May, Fête
  nationale 14 Jul, Assomption 15 Aug, Toussaint 1 Nov, Armistice 1918 11 Nov,
  Jour de Noël 25 Dec), each with its English gloss as `name_en`. Vendredi Saint
  (26 Mar) appears only as an Alsace-Moselle communal holiday and the source
  prints no substitute-day rule, so neither is asserted.
- **`FR:paris` 3 school rows** (Académie de Paris, Zone C) — Vacances de Noël
  19 Dec 2026-4 Jan 2027, Vacances d'hiver 6-22 Feb 2027, Vacances de printemps
  3-19 Apr 2027.
- **Coverage 2 rows** — `FR` 2027-01-01..2027-12-31 and `FR:paris`
  2027-01-01..2027-06-30. The Académie de Paris prints Vacances d'été from
  Saturday 3 July 2027 with **no end date**, and no 2027/2028 edition is
  published at the access date, so no summer end, autumn, Christmas 2027 or any
  other 2027/2028 school date is asserted. That tail is the bundle's declared
  gap, not invented here.

## Closed venue

**None.** The bundle carries no `venues.closed.json`; all 24 assessed venues are
`open` (14) or `lead` (10), so the store carries no closed record and the page's
never-ranked Closed venues section will state that no Paris venue in this run was
evidenced as closed.

## Gates

- `city_store.py --check research/paris/city/city.json --registry
  references/editions/school_holidays-eee7c8a6.json`: **OK** (schema
  city-store/1, 24 venues).
- `prune_holidays.py --check`: every count equals its array — holiday_rows
  358/358, coverage_rows 90/90, 34 ids, base 344, base coverage 88, supplement
  and edition digests OK.
- Re-merge noop: **`noop=true`, byte-identical** (determinism proof above).
- `holiday_gloss_lint.py research/paris/city/city.json`: **PASS** (0 non-Latin
  store holiday labels, all glossed).
- `school_completeness.py --store research/paris/city/city.json --city paris-fr`:
  **FAIL — but only because no shape exists for `FR:paris`** (the gate's shape
  column reads `-`; an owned scope with no shape cannot assert expectations, so
  it reports exp 0 / gaps 1 / FAIL). This is a **skill-side data fix** — adding
  an `fr` shape with a dated authority reference, the way `ro4`/`cz4` carry
  theirs — owned by the France-authority / page card, NOT a store data defect and
  not something to synthesise on a store-build card. The store's `FR:paris` lane
  is the frozen registry verbatim (3 school rows + the coverage row documenting
  the summer tail). The three `COMPARE-GAP` lines (GB-ENG:camden/summer,
  GB-NIR/summer, US-NY:nycps/summer) are the pre-existing base comparison
  diagnostics every six-layer store carries — identical to the Bucharest build
  notes — not Paris defects.
- No store/page render in this card. The `paris-fr` page profile (Bucharest's
  `bucharest-ro` analogue in `city_page.py`), the French
  `SPANS_COUNTRY_SHORT_NAMES` entry and the `fr` flag svg are page/render-card
  follow-ups. `published-cities.json` carries no `paris` record; the manager adds
  it at publish.

## Store digests

- `city.json` sha256 `e92aba0f196c3052e6484bc1ceea74045aff50a5dae9d1ad92a2bd3140316dca`
- `holiday-supplement.json` sha256
  `53bffcef7129844c144698bc80d01d7c6345a1cec16aa644dbadc56205fa2b43`
- `city_registry` pin: `references/cities.json` sha256
  `d28da674e121737d790efa7b0f6a06ae3743be9520cf2ba2621d80e5b7e8d406`, slug
  `paris-fr`.

## Disk

`df` after the build: `/` (overlay) 100 G used, **21 G available**, 83 %;
`/home/joe/data` 448 G used, 484 G free. No test suite was run and no large
scratch was created; `cleanup-small-volume.sh` is a post-publish step and this
card does not publish.

## Photo verification + calendar check (card t_4d8b322a, 2026-12-06)

**Job 1 — calendar check (existing France data, no new dates).** The store's
FR:paris host lane already carried the correct France rows from the pinned
registry edition (`school_holidays-eee7c8a6.json`, sha256 `eee7c8a6…`):
Vacances de Noël 2026-12-19..2027-01-04, Vacances d'hiver 2027-02-06..2027-02-22,
Vacances de printemps 2027-04-03..2027-04-19 (Académie de Paris 2026-2027
edition, Zone C, accessed 2026-12-04), alongside 11 FR national public-holiday
rows. Summer 2027 remains a declared gap: the store's `school_calendar` gap text
(verified_at 2026-12-05) states precisely that the registry rows cover
2027-01-01..2027-06-30 only, that summer starts 2027-07-03 with no printed end
date, and that the 2027/2028 edition was unpublished at the access date. No
wiring/scoping bug was found — no re-scoping was needed; no holiday row was
added, edited or removed (`prune_holidays.py --check`: all 8 OK; the re-render
shows all three breaks in the host lane with their exact dates and quotes the
summer gap).

**Job 2 — venue photos (visually verified, then wired in).** 226 photo
candidates across 21 venues were collected from `research/paris/2027/photos.raw.json`.
Fresh dated liveness re-check 2026-12-06 (browser UA, 25 s cap): 226/226 HTTP
200, 0 truncations (all integrity `ok`; 115 JPEG, 77 WebP, 20 AVIF, 14 PNG).
Every candidate was then individually visually verified (`vision_analyze`, one
call per image, opened and described before any verdict). Per the manager note
2026-12-06, verdicts from prior runs (`local/paris-t4d8` 208/226 and the halted
`t_0bd0539e` scratch batches) were voided and NOT merged; images were re-fetched
fresh into `local/paris-t4d8-r2/imgs`. Result: **149 allowed / 77 withheld**
across 19 venues. Withhold grounds: platform/agency watermarks (abcsalles,
Alamy, iStock, Loc'Hall starbursts, FOTOMAT), floor plans/seating charts, maps
(Google Maps screenshot, location map), logos/brand graphics, posters and
multi-panel composites, food-only and people-only close-ups, people-centric
equipment shots, one 90°-rotated source file, one blank image. The Rivoli
yard-listing pack withheld in full (0/19): the VIPARIS DAM page demonstrably
mixes assets from multiple venues and no image was verifiable as the Carrousel
du Louvre venue itself; same for galerie-art-concept (0/5). The 149 allowed
records were emitted directly in the renderer's photo schema (`verified` = the
dated liveness result, `checked_on` = 2026-12-06, `licence` = the venue record's
rights text carried verbatim, `rights_basis`, `source` mapping
operator_page→operator / platform_listing→agency per Dublin precedent,
`view_kind`, `observed`/`reason` from the verdict) into `city.json`'s `photos`
field (19 venues, 149 records). The full verdict artifact is
`research/paris/2027/photo-verdicts.json` (allowlist / withheld / meta). A new
run entry `run-20261206-paris-fr-b2` was prepended and `updated_at` bumped; the
store diff is scoped to photos/runs/updated_at only (asserted against the
pre-merge parse; holidays/venues/coverage/registry byte-identical).

**Jobs 3–4 — test-only fixes (hermes-skills; zero page bytes).**
`tests/test_city_calendar_spans.py` `TAB_LABELS_BY_HOST` now carries `paris-fr`
and `dublin-ie` entries in the `london-gb` shape (routed from the Dublin review
t_337463ad): `test_every_host_tab_is_the_approved_short_country_name` is GREEN.
`tests/test_school_completeness.py` `test_new_shapes_all_require_a_summer_break`
now accepts authority-backed OPEN-ENDED summer spans (start required, end may be
null/open), with the manager ruling 2026-12-06 and the Académie de Paris
authority ("Vacances d'été à partir du samedi 3 juillet 2027", no end date
printed) recorded in the test docstring: GREEN. Full files: 138 passed; the 3
tmpdir-fixture tests need an explicit `--basetemp` under this host's scratch
TMPDIR (environment artifact, verified passing with it; unrelated to these
edits).

**Page.** `summary/paris-summary.html` re-rendered from the updated store: the
calendar shows the three France breaks plus the summer-gap quote, and the photo
tiles render (99 `<img>` tags, 55 unique srcs, all from the allowlist, 0
withheld-URL leaks).

**Gate results (2026-12-06), all pass:**

- Deterministic double render — **byte-identical** (SHA-256 `35583e87…` both
  passes).
- html5lib — 99 errors, **all** `expected-named-entity`, **all** from the
  renderer's `PHOTO_FAIL` onerror fallback attribute (raw `&&` inside the
  attribute; `city_page.py` PHOTO_FAIL constant), one per photo tile. The
  published, reviewer-approved Dublin page carries 109 of the same class and
  London 49 under the same parser — a pre-existing renderer artifact class, not
  a Paris regression. Zero errors of any other kind; zero structural/tree
  errors. Tag-census deltas = photo-strip markup only (img +99, li +55,
  span +65, ul +19); the `tr` open/close delta (+1) is the documented
  pre-existing inline-JS artifact.
- Label gate G1–G6 @1440/390 — **all GREEN** (spans=24, views=22, key parity
  store=24 page=24, labels expected=34 painted=34 red=0; G4 asserted=no —
  Paris carries no merged summer bar, consistent with the open-ended summer
  gap).
- `tab_label_lint.py` — **OK** (41 pages).
- Flag-day proof — **40/40 non-Paris published cities unmoved**: every other
  published store's digests match its manifest pins and re-renders
  byte-identical to its pinned `page_sha256`; `paris-fr` moved as expected
  (manifest repin is manager-owned).
- `city_store.py --check` — **OK** (schema `city-store/1`, 24 venues).
- `validate_store` (registry + store_dir) — **0 errors** (pinned edition and
  supplement digests re-verified).
- `prune_holidays.py --check` — **all 8 checks OK** (holiday layer untouched).
- `holiday_gloss_lint.py` — **PASS** (0 non-Latin labels).
- `school_completeness.py --store … --city paris-fr` — **PASS**: owned scope
  FR:paris shape fr3, 3 expected / 3 present / 0 gaps. (The 2026-12-05 build's
  missing-`fr`-shape FAIL is resolved — the fr3 shape now exists with its dated
  authority reference documenting the open-ended summer.) The three
  comparison-lane diagnostics (GB-ENG:camden, GB-NIR, US-NY:nycps summer) are
  unchanged from the build baseline.
- `calendar_cross_check.py` (fact #212, mandatory) — **OVERALL PASS**. Per tab:
  france (host) 24 rows **PASS** (no comparison reference carries France; the
  host tab is checked for internal labelling only; all additive rows labelled —
  the card's anticipated R1 identity-strict FAIL did not materialise in this
  run because France has no comparison baseline; R1 remains a routed defect for
  hosts that carry comparison references, e.g. Dublin's ireland tab, and was
  not chased per the card); us 17/17, uk 19/19, canada 12/12, germany 21/21,
  ireland 16/16 — all **PASS** against consensus baselines (4–5 agreeing
  references each). The known kyoto outliers (canada citation-only, germany
  row-level) are named in the report for manager routing and were not chased.
  Report: `research/paris/calendar-cross-check-2026-12-06.txt` (+ `.json`).

**Digests (manifest repin is manager-owned; not done here):**

- store `research/paris/city/city.json`:
  `665d7ea5836a101be13d93dbbf06857a4077861dba801ce235ad3c741504bded`
- page `summary/paris-summary.html`:
  `35583e87c2ce64a949187480f0ce38bc5f4ebe4e5c47ba2cc9bf5bf1a94718d9`
- verdicts `research/paris/2027/photo-verdicts.json`:
  `57353e75e2e8c9d76f6a2ba7badab35ff124851b5c0a5163022bdb239500c0d7`