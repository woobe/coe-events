# Boston store build — what was run

Build date 2026-12-01. Research bundle `research/boston/2027` (approved round
2: 28 scored rooms, 11 shortlist_ready / 17 lead, 1 closed in its own file).
City slug `boston-ma-us`. No git, no commit, no push, no `memory_bank.md` edit in
this card; the manager publishes.

## Prerequisite: the skill profile

`references/cities.json` already carried `boston-ma-us` (North America, USD,
America/New_York, bilingual false, metro 50 km; search keys and hub evidence
recorded 2026-08-12). Three skill edits were needed:

- `scripts/city_page.py` — the `boston-ma-us` page profile (US layered
  calendar, five tabs US/UK/Canada/Germany/Ireland, closed-venue table with
  citations). `city_page.py` refuses a slug with no profile.
- `scripts/city_calendar.py` — display labels for the new host scopes:
  `US-MA` → Massachusetts in `SPANS_JURISDICTION_LABELS`, `US-MA:bps` →
  Boston Public Schools in `SPANS_AUTHORITIES`. Without them the host tab would
  print bare jurisdiction codes.
- `scripts/city_store.py` — a closed record is exempt from the revision-1 pin
  requirement (`_pin_errors` and `_coordinates_errors`). Impact Hub Boston's
  operator publishes no address, so the closure is kept as a citation-only row
  with pin and address printed as not recorded; no coordinate is invented.
  Open venues still require a proven pin.

`scripts/validate_schema.py` already mapped `CITY_SCHOOL_HOSTS["boston-ma-us"]
= "US-MA:bps"`; `scripts/school_completeness.py` already mapped that scope to
shape `north4`. No edit needed.

## Pipeline (reproducible)

1. `research/boston/city/build/make_reviewed_inputs.py` — shapes the approved
   sidecar into `city-reviewed-inputs/1`:
   - the 25 US Census building pins map to store precision `building`, with the
     geocoder query URL as the claim's `source_url` and the venue address named
     in the locator;
   - the 15 declared gaps (prose strings) → `{kind, text, verified_at}`;
   - photo `alt` null → `""` (no placeholder text ships as alt);
   - `local_requirements.alcohol` / `.food` gain `verified_at` from
     `checked_on`;
   - adds the missing **language** claim from two captured City of Boston
     Office of Language and Communication Access pages
     (`captures/claim_boston_language_access.html` and
     `..._services.html`, fetched 2026-12-01). The quoted sentence is
     "Interpretation, translation, and disability accommodation services are
     available to you at no cost." No claim was synthesised;
   - `holiday_registry` keeps only the host id; the research note and public id
     are not converter keys.
2. `research_to_city_run.py --bundle research/boston/2027 --reviewed-inputs
   build/reviewed-inputs.converter.json --registry …/school_holidays.json
   --out-dir build --updated-at 2026-12-01T21:20:00Z --run-id
   run-20261201-boston-ma-us-b1` → `seed.json`, `city-run.json`,
   `conversion-report.json`. Venues 28, events 6, communities 12, photos 4,
   gap rows 15, sources 50.
3. `build/fix_cic_pins.py` — the three CIC Cambridge rooms were null in the
   approved research because the Census geocoder resolves One Broadway to
   Broadway Court/Terrace. Photon was reachable at build time and its One
   Broadway building record (OSM way 141434940, postcode 02142, 42.3628031,
   -71.0834809) is saved at `captures/geo/photon_cic.json`. The script adds
   that building pin and its claim; no address is inferred and the store's
   coordinate gap sentence was updated to say what the store actually holds.
4. `city_store.py --merge-run build/city-run.json --store build/seed.json
   --out city.json` → `build/merge-report.json` (loss check clean). 28 scored
   venue records.
5. `research/boston/city/prune_holidays.py` — keeps the 32 comparison ids plus
   the two Massachusetts host scopes and writes the registry block. Backup:
   `city.pre-holiday-prune.json` (67 scopes / 742 rows / 151 coverage before).
6. `build/closed_venue_run.py` + `city_store.py --merge-run
   build/closed-venues-run.json` — carries the approved closed record (Impact
   Hub Boston, previous downtown location) into the store with
   `lifecycle: closed` and a closure claim quoting "New location coming soon!".
   Store now 29 venue records.

## Holiday layer vs Seattle

- Scopes: **34** — the 32 comparison ids Seattle carries, plus `US-MA` and
  `US-MA:bps`. `US` is already a member of the base, so the host adds two
  scopes and a hashed supplement (`holiday-supplement.json`, sha256
  `1ad0e1f4593faad0d913c3e271f746960d9aa6c493bdd0787dc841f74d0b2e8f`).
  Seattle is 32 scopes with no supplement because all three of its host ids
  (US, US-WA, US-WA:sps) sit inside the base.
- Rows: **358** holiday rows and **86** coverage rows, versus Seattle's
  **339** and **83**. The difference is exactly the Massachusetts supplement:
  `US-MA` 15 public rows + 1 coverage row, `US-MA:bps` 4 school rows + 2
  coverage rows = 19 rows / 3 coverage.
- The 32-id base slice is byte-identical to Seattle's: holiday slice
  `52a018876176cf34bbbb69bf4657ea3e78fb2aa5a39497e6dc7f4c6bbf9c94a3`,
  coverage slice `bb05479488b662364fd836734a0adffeaa638da599ca937a7363cb9210bb7ff0`.
  Both stores pin the same live edition `6fa2f1a3`.

## Store facts

- 29 venue records: **28 scored (11 shortlist_ready / 17 lead) + 1 closed**.
- 12 communities, 6 events, 4 verified photos across 4 rooms, 15 declared
  gaps, 50 sources consulted.
- `city.json` sha256 `d26a886b20e36985b18e166d84d15047b663c3491f14b64fbe8f0476088e89e4`.

## Gates

- `city_store.py --check` (registry `school_holidays.json`): **OK** (schema
  city-store/1, 29 venues).
- `prune_holidays.py --check`: every count equals its array (358/358 holidays,
  86/86 coverage, 34 ids, base rows 339, base coverage 83, supplement and
  edition digests match).
- `school_completeness.py --store …`: **FAIL with a named gap**, not a silent
  miss. `US-MA:bps` shape north4, expected 4 / present 3 / declared 0 / gaps 1:
  `US-MA:bps/summer` — the BPS coverage row 2027-07-01..2028-06-30 declares
  summer `pending` because no SY27-28 calendar is posted. No summer date is
  invented. Comparison lanes report the same three base-edition gaps every
  six-layer store carries (GB-ENG:camden summer, GB-NIR summer, US-NY:nycps
  summer) — diagnostics, not gating scopes.
- `city_page.py` → `summary/boston-summary.html` (1,561,478 bytes, sha256
  `1107c789474f196aa44b1abda0f6824a1c29d97773de227d7085d654f2469f36`).
- Manifest: `published-cities.json` flips `boston` from planned to published
  with both digests (store `d26a886b…`, page `1107c789…`).
- `city_index.py --site-root .` then `--check`: **ok** — every published page
  re-renders to its pinned digest.
- Label gate `tests/calendar_label_gate.py --city boston`: **0 red**,
  `labels: expected=33 painted=33 red=0 forms={'full': 33, 'marker': 3}`,
  key parity store=26 page=26, G1/G2/G3/G5/G6 green, G4 not asserted (no
  multi-variant school span). Data gaps reported by the gate: no office-only
  closure rows in the store; no recorded span in 2027-08.

## Page shape

- Tabs: `US` (host), `UK`, `Canada`, `Germany`, `Ireland` — five, because a US
  city replaces its own comparison tab rather than repeating it.
- The US layer prints federal rows, Massachusetts rows (Evacuation Day and
  Bunker Hill Day carry the Suffolk County label), Boston Public Schools
  recess rows, and the six 2027 city events.
- Closed venues table: one row, Impact Hub Boston's previous downtown
  location, with the operator source link; never ranked and no score.
- Page audit: `lang="en"`, one `h1`, every image carries `alt`, four table
  captions, skip link present.

## Disk

- `/` overlay 127G, 105G used, 17G available (87%); `/home/joe/data` 932G,
  438G used, 495G available (47%). `research/boston` is 19 MB.
