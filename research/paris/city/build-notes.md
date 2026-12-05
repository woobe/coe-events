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