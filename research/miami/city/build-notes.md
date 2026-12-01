# Miami store build — what was run

Build date 2026-12-01. Research bundle `research/miami/2027` (approved round 2:
24 records, 23 shortlist_ready / 1 lead, 2 closed in their own file), city slug
`miami-fl-us`. No git, no commit, no push, no `memory_bank.md` edit in this card;
the manager publishes.

## Prerequisite: the skill profile

`references/cities.json` carried no Miami record, so the converter refused the
slug. Five skill-side edits, each the same shape Boston's card used:

- `references/cities.json` — new `miami-fl-us` record (United States, USD,
  `America/New_York`, bilingual false, metro 50 km). `search_keys` are the
  installed normalizer's own output for the six aliases, byte-identical:
  `["city of miami", "greater miami", "miami", "miami dade", "miami dade
  county", "miami fl"]`. Hub evidence cites only pages saved in the bundle's
  `captures/`: miamiaihub.com, miami.aitinkerers.org, refreshmiami.com
  (community/tech), meetup.com/cryptomondaysmiami and miamibitdevs.org (web3).
- `scripts/validate_schema.py` — `CITY_SCHOOL_HOSTS["miami-fl-us"] =
  "US-FL:mdcps"` (and `"boston-ma-us": "US-MA:bps"`, which Boston's own notes
  recorded as already present but was not: the map gains both US host rows).
- `scripts/city_calendar.py` — `SPANS_JURISDICTION_LABELS["US-FL"] = "Florida"`
  and `SPANS_AUTHORITIES["US-FL:mdcps"] = "Miami-Dade County Public Schools"`,
  so the host tab prints names instead of scope codes.
- `scripts/city_page.py` — `PAGE_PROFILES["miami-fl-us"]`, shaped on Boston's
  profile: US layered calendar (five tabs, US first), lead labels, capacity and
  window evidence, store-derived holiday note, and a `closed_note` naming both
  closed records.
- `tests/test_city_calendar_spans.py` — `TAB_LABELS_BY_HOST["miami"] =
  ["US", "UK", "Canada", "Germany", "Ireland"]`.

## Pipeline (reproducible)

1. `build/make_reviewed_inputs.py` → `build/reviewed-inputs.converter.json`.
   The approved `reviewed-inputs.json` is read, never edited (sha256
   `c0e04ef6…`). Derivations, all recorded in the derived file's `notes`:
   * the 24 Census `address_range_interpolation` pins map to store precision
     `street`; each claim's `source_url` is the geocoder query built from the
     entry's own `query` string and the locator names the matched address and
     the saved response file;
   * the 17 declared gaps become `{kind, text, verified_at}`;
   * photo `alt` values pass through (all are operator strings; the null guard
     applies to none);
   * `local_requirements` arrived as four prose sentences. The three dated
     claims the store requires were built from captured operator pages:
     alcohol from mindwarehouse's house rules ("Caterers who are providing
     alcohol to guests must also submit their valid State of Florida Liquor
     License…"), food from the same page's catering clause, language from the
     Miami-Dade Public Library System's interpreter/accommodation line. Each
     `value` stays inside its quote and names who it binds; the Florida DBPR
     and Miami-Dade permit lanes were not captured (both hosts answered 403 on
     2026-12-01) and are named gaps, not assertions;
   * `event_context` in the bundle counts calendar rows; the converter builds
     the paired brief from `city_input.json`, so those counts move to `notes`;
   * `holiday_registry` keeps only `US-FL:mdcps` as host.
2. Conversion against the pinned edition `school_holidays-6fa2f1a3`:
   `research_to_city_run.py --bundle research/miami/2027 --reviewed-inputs
   build/reviewed-inputs.converter.json --registry …/school_holidays-6fa2f1a3.json
   --out-dir build --updated-at 2026-12-01T22:00:00Z --run-id
   run-20261201-miami-fl-us-b1` → 24 venues, 8 events, 13 communities,
   45 sources.
3. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json` → loss check clean, 24 venue records.
4. `prune_holidays.py` — backs up `city.pre-holiday-prune.json` (67 scopes, 742
   rows, 151 coverage from the edition), keeps the 32 comparison ids plus
   `US-FL` and `US-FL:mdcps`, writes `holiday-supplement.json` (27 holiday
   rows, 3 coverage rows, sha256 `e7da95e5…`).
5. `build/closed_venue_run.py` + `city_store.py --merge-run
   build/closed-venues-run.json` — carries both closed records with
   `lifecycle: closed`. Store now 26 venue records.

## Holiday layer: 34 scopes / 366 rows / 86 coverage

The card names "the 32 comparison ids as base plus `US`, `US-FL` and
`US-FL:mdcps`". `US` is already a member of the 32-id base (it carries its 12
federal rows inside the 339), so the union is **34 scopes**, not 35. The two
Florida-only scopes live in a hashed supplement, exactly as Boston's two
Massachusetts scopes do.

- Scopes: **34** = 32 comparison ids + `US-FL` + `US-FL:mdcps`; host scope
  `US-FL:mdcps`.
- Rows: **366** = 339 base + 24 `US-FL` + 3 `US-FL:mdcps`.
- Coverage: **86** = 83 base + 1 `US-FL` + 2 `US-FL:mdcps`.

### Against Boston (same edition, same day)

Boston is **34 scopes / 358 rows / 86 coverage**. Miami is 8 rows above Boston
with identical scope and coverage counts, and every one of those 8 rows is in
the host supplement:

- `US-FL` is **24 rows** against `US-MA`'s **15**. Florida's statutory list is
  broader: 20 dated 2027 legal holidays (including Robert E. Lee's birthday,
  Lincoln's birthday, Tuskegee Airmen Commemoration Day, Pascua Florida Day,
  Confederate Memorial Day, Jefferson Davis's birthday and a county-limited
  Shrove Tuesday, two of them sharing 15 February) plus 1 January 2028, and
  three separate state-agency observance rows (18 January, 26 November,
  24 December). The coverage row is one, like Massachusetts.
- `US-FL:mdcps` is **3 rows** against `US-MA:bps`'s **4**: autumn recess
  2026-11-23..27, winter recess 2026-12-21..2027-01-01 and spring recess
  2027-03-22..26; the district prints no separate mid-year or February break.
  Coverage is 2 rows in both cities.
- The base slice is identical: 339 rows / 83 coverage from the same pinned
  edition `6fa2f1a3`, which both stores pin.

## Gates

- `school_completeness.py --store research/miami/city/city.json`: **FAIL with a
  named gap**, not a silent miss. `US-FL:mdcps` shape north4, expected 4 /
  present 3 / declared 0 / gaps 1: `US-FL:mdcps/summer` — the district's
  2027-07-01..2028-06-30 coverage row declares summer `pending` because no
  2027-28 calendar is posted (the School Calendars page lists 2026-2027
  editions only, checked 2026-12-01). No summer date is invented. The three
  comparison lanes report the same base-edition gaps every six-layer store
  carries (GB-ENG:camden, GB-NIR, US-NY:nycps — all summer); they are
  diagnostics, not gating scopes.
- `city_store.py --check city.json`: **OK** (schema city-store/1, 26 venues).
- `prune_holidays.py --check`: every count equals its array — holidays_pruned,
  coverage_pruned, jurisdiction_ids, base_ids_32, host_rows, host_coverage,
  supplement_digest, edition_digest all OK (366/366, 86/86, 34 ids, base 339,
  base coverage 83).
- `city_page.py` → `summary/miami-summary.html`, 1,553,110 bytes, sha256
  `2b46ef2a…`. No prior Miami page existed, so nothing was backed up.
- Manifest: new `miami` entry, `status: published`, both digests repinned
  (store `086724af…`, page `2b46ef2a…`).
- `city_index.py --site-root .` then `--check`: **ok** — every input agrees and
  both pages are current; every other published page re-renders to its pinned
  digest, so no other city's bytes moved.
- Label gate `tests/calendar_label_gate.py --city miami` (Playwright under the
  hermes-skills venv): **0 red**. `labels: expected=37 painted=37 red=0
  forms={'full': 36, 'marker': 8, 'omitted': 1}`; key parity store=34 page=34;
  G1, G2, G3, G5, G6 GREEN; G4 not asserted (no multi-variant school span in
  the store). The single `omitted` is a +N badge segment, which the gate
  accepts with proof. Data gaps named by the gate: no office-only closure rows
  in the store; no recorded span in 2027-08.
- `tab_label_lint.py --page … --store …`: `US | UK | Canada | Germany |
  Ireland`.
- Layout: no horizontal overflow at 2560/1440/1280/1024/390/320
  (`scrollWidth == clientWidth` at every width); the venue table measures
  948 px at 1440, the same as Boston and Rome.
- Page audit: `lang="en"`, one `h1`, four tables each with a caption, skip link
  present, and the page's own store line reads "26 venues, 13 communities, 8
  events, 366 holiday rows and 86 coverage rows".

## Closed venues

**Yes — the bundle has two, and both are in the store.** `venues.closed.json`
is not empty: the de la Cruz Collection (the collection's own site prints "The
de la Cruz Collection is closed."; WLRN's captured 4 April 2024 report records
the permanent closure after 15 years in the Design District) and O Cinema
Wynwood (the operator's current location list names South Beach, Little River
Coming Soon and O Verse only). Both carry `lifecycle: closed`, no score, no
pin, and print in the never-ranked Closed venues table with their citations;
neither enters the scored set (23 shortlist_ready + 1 lead = 24 scored).

Two honesty notes on the closure claims: the de la Cruz claim quotes the
collection's own sentence and records WLRN's permanence sentence as evidence
rather than folding it into the quote; the O Cinema Facebook post that states
the closure in words was not captured (the saved page is a Meta error), so its
claim quotes the current site's location line and keeps the wording as a
verification question.

## Files

Store `research/miami/city/city.json`: 26 venue records (23 shortlist_ready /
1 lead / 2 closed), 366 holiday rows, 86 coverage rows, 34 scopes, 8 events,
13 communities, 47 sources, 6 photos across 6 rooms, 17 declared gaps; sha256
`086724af…`.

Page `summary/miami-summary.html`: 1,553,110 bytes, sha256 `2b46ef2a…`.

Manifest `research/published-cities.json`: new `miami` entry, `status:
published`, both digests repinned to the bytes above.

## Pre-existing failures (not caused by this card)

Run with `/home/joe/repo_dev/hermes-skills/.venv/bin/pytest`:

- `tests/test_city_page.py` + `tests/test_city_calendar_spans.py`: 189 passed,
  3 failed — `test_kyoto_rev3_carries_the_approved_census` and
  `test_hong_kong_rev3_carries_the_approved_census` (both cities moved past the
  `3b20667d` edition those tests pin; the same pair Rome's build recorded), and
  `test_every_host_tab_is_the_approved_short_country_name`, which raises
  `KeyError: 'boston'` because `TAB_LABELS_BY_HOST` has no rows for the three
  published US cities Boston, Seattle and Los Angeles. Miami's row is present
  and its rendered labels match it exactly. The table's gaps predate this card
  and belong to those cities' own cards.
- `city_resolver.build_index()` raises `stub 'rome-it' search_keys must be
  unique and sorted` — Rome's registry record stores `["rome", "roma"]`, which
  is not sorted. It breaks any caller that builds the resolver index (not the
  store check, the page render or the index check, all of which pass here). The
  one-word fix is Rome's row and belongs to a Rome card.
- Disk: `/` overlay 127G; `/home/joe/data` 932G.
