# Prague store build — what was run

Build date 2026-12-02. Research bundle `research/prague/2027` (approved round 4:
21 live rooms — 16 shortlist_ready / 5 lead — and 1 closed, Kasárna Karlín),
city slug `prague-cz`. No git, no commit, no push, no `memory_bank.md` edit in
this card; the manager publishes.

## Pipeline (reproducible)

1. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the built file's `notes`:
   * `holiday_registry.public_jurisdiction_id` and `.edition_note` are prose the
     converter's strict schema rejects; both move verbatim into `notes`.
     `host_jurisdiction_id` is `CZ:prague`; `CZ` is its national parent.
   * `event_context` carries the CZK/USD FX block the converter does not accept,
     so it moves into `notes`; the paired brief is built from `city_input.json`
     (50 pax, 8 h fallback, 12 h preferred, 09:00 start).
   * 16 venue coordinates are built from `venues.raw.json`: 13 `building`,
     1 `street`, 1 district and 1 address (the last two map down to the store's
     `area` tier; nothing is promoted).
   * `declared_gaps` are 15 prose strings → `{kind:"evidence", text,
     verified_at}`. Fourteen are carried unchanged; gap 8 is rewritten to state
     the five derived pins below, because the approved "carry no pin" wording
     would have been false in the store.
   * `local_requirements` arrived as four prose sentences. The three dated
     claims the store requires were built from captured pages:
     - **alcohol** — the I Love Meeting Karlín room page prints a fully equipped
       bar in the room (`Součástí této místnosti je i plně vybavený bar.`) but no
       licence or permission for a private event, so value state is `unknown`
       and no licensing route is asserted.
     - **food** — Truhlárna's own FAQ prints that an outside caterer is allowed
       and a kitchenette is provided; CTK, Broomlovka and EBCentre print their
       own catering. Catering answered on 14 of 21 (13 in_house_available,
       1 outside_allowed at Truhlárna), unknown on 7; delivery unknown on all 21.
     - **language** — Opero and Scott.Weber publish English room pages while
       CTK, Truhlárna and I Love Meeting are Czech-only. Scoped as a
       site-language observation, not a statutory right.
   * `sources` (31 URLs) gain `checked_on: 2026-12-02` and `check_status`.
2. Conversion against the pinned edition `school_holidays-3778bbbb`
   (SHA-256 `3778bbbb…`, byte-identical to the live registry: 86 scopes, 957
   holiday rows, 207 coverage rows, the same edition Krakow pinned):
   `research_to_city_run.py --bundle research/prague/2027 --reviewed-inputs
   build/reviewed-inputs.build.json --registry
   references/editions/school_holidays-3778bbbb.json --out-dir build
   --updated-at 2026-12-02T18:30:00Z --run-id run-20261202-prague-cz-b1`
   → 21 venues, 3 events, 8 communities, 36 sources.
3. `build/add_derived_pins.py` — pins the five rooms the approved research marks
   `unsourced`; see below.
4. `build/add_closed_venue.py` — appends the one `venues.closed.json` record
   (Kasárna Karlín) to `city-run.json` as `venue_tier: "closed"`, so the merge
   stores it with lifecycle `closed` and its own closure block.
5. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json --updated-at
   2026-12-02T18:30:00Z` → 22 venue records (16 open, 5 lead, 1 closed), loss
   check clean, `noop=false`.
6. `prune_holidays.py` — backs up `city.pre-holiday-prune.json`, keeps the 32
   comparison ids plus `CZ` and `CZ:prague`, and writes
   `holiday-supplement.json` (22 holiday rows, 3 coverage rows, sha256
   `273822c3…`).
7. `page_profile` gained `prague-cz` in the live skill (`scripts/city_page.py`,
   modelled on `krakow-pl`), and `SPANS_COUNTRY_SHORT_NAMES` gained
   `czechia → Czechia` in `scripts/city_calendar.py` so the host tab reads
   `Czechia`. `assets/flags/cz.svg` was added from `flagcdn.com` (public domain,
   same source and licence as the other flags) and listed in `flags.md`.

## The five derived pins

The approved research marks five rooms `geo_tier: unsourced` because the name
query returns no room-level match. A `city-store/1` store at refresh_revision
≥ 1 refuses a live venue without a proven pin, and the converter refuses a
coordinate the raw record does not carry, so the build step records the
strongest pin the saved geocoder responses support:

* **Broomlovka — konferenční sál** — the operator's own printed address
  Vyskočilova 1326/5a resolves in Photon to the house at Vyskočilova 1326/5 →
  `building` (new capture `captures/geo/broomlovka_photon_addr.json`).
* **Scott.Weber Flow Lounge** — the operator prints only "The Flow Building,
  Praha 1"; the saved Nominatim response returns the Wenceslas Square house at
  2132/47 → `area`, no room pin.
* **Scott.Weber Sprint Lounge / Praga Charon** — both print only "Praga Office
  & Garden, Praha 8"; the saved Nominatim response returns the Karlín suburb →
  `area`, shared point, no room pin.
* **Scott.Weber Gallery Lounge** — prints only "City Element, Prague 4 - Krč";
  a Photon lookup returns the Krč suburb → `area`, no room pin (new capture
  `captures/geo/krc_photon_area.json`).

No pin was invented and no room-level pin is claimed for the four Scott.Weber
rooms.

## Holiday layer: 34 scopes / 366 rows / 91 coverage

- Scopes: **34** = the 32 comparison ids + `CZ` + `CZ:prague`, the six-layer set.
- Rows: **366** = 344 base + 14 `CZ` + 8 `CZ:prague`.
- Coverage: **91** = 88 base + 1 `CZ` + 2 `CZ:prague`.
- Host scope: `CZ:prague`; `CZ` is its national parent and public layer.

### Against Krakow (same pinned edition)

Krakow: **34 scopes / 364 rows / 92 coverage** = 344 base + 16 `PL` + 4
`PL:malopolska`; coverage 88 + 1 + 3.

Scope count is identical; the two-row and one-coverage-row differences are:

- **`CZ` 14 vs `PL` 16 (−2).** Poland prints 16 rows (14 occurrences in 2027
  plus the 1 and 6 January 2028 tail); Czechia prints 14 (13 occurrences in 2027
  plus 1 January 2028). Poland prints Easter Sunday, Pentecost Sunday, Corpus
  Christi, 3 May, 15 August and 11 November rows that Czechia does not carry,
  while Czechia prints Good Friday, which Poland does not.
- **`CZ:prague` 8 vs `PL:malopolska` 4 (+4).** Prague's school lane carries two
  district-split spring rows, the one-day half-year break, the one-day Easter
  break, an autumn break and two Christmas rows beside summer; Małopolska's MEN
  framework closes at four breaks (Christmas, the two-week ferie zimowe, the
  spring break and summer).
- **Coverage −1.** `CZ:prague` partitions into two rows because both MŠMT
  school-year editions are published (2027-01-01..2027-08-31 and
  2027-09-01..2028-01-07). `PL:malopolska` needs three because the 2027/28
  framework is unpublished, so 1 September-22 December 2027 is a **pending**
  row.

**Prague's spring break is district-specific: Praha 1 až 5 on 22–28 February
2027 and Praha 6 až 10 on 1–7 March 2027**, stored as two separate rows and
never merged. Prague 1, 2 and 4 fall in the first week; Prague 7 and 8 in the
second.

### Prague's own layer on the page

`CZ` paints 14 public bars with Czech names and their English gloss
(`Den obnovy samostatného českého státu a Nový rok · Restoration Day of the
Independent Czech State and New Year's Day`, `Velký pátek · Good Friday`, …).
`CZ:prague` paints the school bars — `Jarní prázdniny 2027 – Praha 1 až 5 ·
Spring Break 2027 - Prague 1 to 5` (22–28 February), `… Praha 6 až 10 · Spring
Break 2027 - Prague 6 to 10` (1–7 March), `Jarní… ` autumn, summer and both
Christmas rows. Each is named on every week row it touches at 1440 and 390.

## Closed venue

`Kasárna Karlín — courtyard cultural venue`, Prvního pluku 2, Karlín, Praha 8,
is stored as a closed record (lifecycle `closed`, never scored, no tier), with
the ČT24 report of 5 June 2024 (`https://ct24.ceskatelevize.cz/clanek/domaci/
urad-zavrel-centrum-kasarna-karlin-lide-protestuji-petici-praha-chce-dal-jednat-349965`)
and the Pražská Drbna report of 6 March 2026 as its citations. It renders in
the page's never-ranked **Closed venues** table with a `Source` link on the
closure claim; the table caveat reads "A closure report can be wrong. These
rows are kept, not deleted."

## Gates

- `city_store.py --check research/prague/city/city.json`: **OK** (schema
  city-store/1, 22 venues).
- `prune_holidays.py --check`: every count equals its array — holiday_rows
  366/366, coverage_rows 91/91, 34 ids, base 344, base coverage 88,
  supplement and edition digests OK.
- `school_completeness.py --store research/prague/city/city.json`: **PASS** for
  the owned scope `CZ:prague` (shape `cz4`, 4 expected / 4 present / 0 declared
  / 0 gaps). The three base comparison diagnostics every six-layer store carries
  remain (`GB-ENG:camden/summer`, `GB-NIR/summer`, `US-NY:nycps/summer`).
- `holiday_gloss_lint.py research/prague/city/city.json`: **PASS** (0 non-Latin
  store labels; Czech is Latin script and every Czech row carries `name_en`).
- `city_page.py --store … --out summary/prague-summary.html` → 1,503,173 bytes,
  sha256 `5dd89bcd…`. A second render to a scratch path is byte-identical, so
  the render is deterministic.
- Manifest: no `prague` record existed (neither planned nor published), so
  `build/repin_manifest.py` added the entry as `status: published` (region
  `europe`, country `cz`) with both digests (store `056aeebf…`, page
  `5dd89bcd…`).
- `city_index.py --site-root .` then `--check`: **ok — every input agrees and
  both pages are current**; 33 records, 30 published; **Europe renders ten
  cities** and the Prague card links `summary/prague-summary.html`.
- Label gate `tests/calendar_label_gate.py --input-page
  summary/prague-summary.html --city prague-cz`: **0 red**.
  `labels: expected=35 painted=35 red=0
  forms={'pair': 28, 'english-only': 11, 'marker': 5, 'full': 3}`;
  key parity store=24 page=24 missing=0 extra=0; G1/G2/G3/G5/G6 GREEN, G4 not
  asserted (no multi-variant school span). Data gaps named by the gate: no
  office-only closure rows; no recorded span in 2027-04 or 2027-06.
- `grep 'data-gloss="missing"' summary/prague-summary.html` → **0**.

## Disk

`df` after the build: `/` (overlay) 102 G used, **20 G available**, 84 %;
`/home/joe/data` 455 G used, 477 G free. `cleanup-small-volume.sh` was run.
