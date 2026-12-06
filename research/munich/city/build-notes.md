# Munich city store build — Run B

Build run: 2026-12-06 UTC (card t_9d41d99e, Munich 2/5). City slug `munich-de`.
Research bundle `research/munich/2027` (12 assessed venues, 17 communities, 7 dated
calendar-conflict rows, 3 dated local-requirement claims); run id
`run-20261206-munich-de-b1`; fixed `--updated-at 2026-12-06T19:40:00Z`. No git
commands, no commits/pushes, no manifest/index edits (manager-owned; Munich is not
in the manifest yet), no memory-bank edits (card rule + manager-owned), no cards
created. The only new files under `research/munich/2027/` are the five bundle
inputs listed in Outputs; every approved input was read, never edited.

## Pipeline

1. `build/assemble_bundle.py` — fresh input validation, then writes the two raw
   bundle inputs:
   - all 12 bridged venue files pass `validate_schema.py venue` (fresh run per
     file, exit 0 each; SUMMARY ok=12 bad=0);
   - `communities.json` passes `validate_schema.py local_community` (exit 0);
   - `venues.raw.json` — 12 records, the 12 single-entry Shape B lists
     concatenated in sorted-filename order, sha256
     `5296d42e874b39644a3f25301694e295820bf921bd8b0d6c415d398ecd84c92d`;
   - `communities.raw.json` — 17 entries, parse-equal copy of `communities.json`
     (Paris precedent), sha256
     `40015e731053d5b1f28888e7a8082f9c3988b2642b3e6ecf0ba351e0323161c8`;
   - determinism proof: re-write byte-identical (asserted in-script).
2. `score_venues.py` → `venues.shortlist.json` (bands 1 `shortlist_ready` /
   11 `lead` / 0 `eligible`; `--budget-usd 5000 --target-attendance 50
   --event-duration-hours 8 --event-date 2026-12-06`), sha256
   `f054fc5a5093d82bfde90c70bdb46db9d9b84520d47c38eb43478144f735e638`. Munich's
   real tier split — most costs are unknown, so most records land in `lead`.
3. `build/write_brief_inputs.py` — authors `city_input.json` (the Munich Run B
   brief) and `reviewed-inputs.json`. Every count in the brief is COMPUTED from
   the research artifacts at run time and asserted against the M1 bridge notes
   (7 in-band comfortable capacities, 4 out-of-band, 1 unknown; 5 published_rate
   / 7 unknown cost; screen 10/2, Wi-Fi 10/2, recording 1/11, window 1/11,
   catering 9/3; 11 open + 1 pre_opening; communities 11 active / 4 intermittent
   / 2 dormant; 7 calendar rows). The local-requirements claims are passed
   through byte-identical from `local_requirements.json` (card t_f0623820).
   Sha256: city_input `ba6c05284941e189b6da5763c473329ee3d92f97abf8f17104459ea84062fa65`,
   reviewed-inputs `ad46630955ab4cb6d3d6985ed891ba75aa4e48264a699ac5d220a629333ea91c`.
4. Registry edition verification: `references/editions/school_holidays-eee7c8a6.json`,
   SHA-256 `eee7c8a67f906002140b00a84878d7c5f31d9257727e3d9283b9105c17239753`
   (the same edition Dublin, Paris and London pin; the converter's pinned
   `REGISTRY_EDITION` matches). Host layers both present, no new holiday
   research:
   - `DE`: 10 federal `public_holiday` rows + 1 `public_holiday_coverage` row;
   - `DE-BY`: 14 `public_holiday` + 12 `school_holiday` rows + 4 coverage rows
     (3 `school_holiday_coverage` windows + 1 `public_holiday_coverage`).
   Both host scopes are already among the 32 comparison ids, so like London the
   host layer rides the base rows and nothing is appended. No registry row was
   edited or fabricated.
5. `build/prepare_reviewed_inputs.py` — derives the 12 `venue_coordinates` from
   each raw venue's OWN recorded geocode evidence (`evidence.geo_provenance.method`
   — the decisive provenance text on every Munich record; `evidence.geo` is each
   record's own Nominatim URL), quoting the record's words verbatim, and verifies
   the approved `local_requirements` are identical to `local_requirements.json`.
   Nothing is synthesised; no coordinate pair changed or was newly geocoded.
   Output `build/reviewed-inputs.build.json`, sha256
   `c643c1985a071d02f689035f563ed5bbc91f6e04824e502d9267f09ce506c16a`.
6. Conversion: `research_to_city_run.py --bundle research/munich/2027
   --reviewed-inputs build/reviewed-inputs.build.json --registry <edition>
   --out-dir research/munich/city/build --run-id run-20261206-munich-de-b1
   --updated-at 2026-12-06T19:40:00Z` → 12 venues, 7 events, 0 shells, 17
   communities, 49 sources. Exit 0.
7. Merge: `city_store.py --merge-run build/city-run.json --store build/seed.json
   --out research/munich/city/city.json --report build/merge-report.json
   --registry <edition> --updated-at 2026-12-06T19:40:00Z` → `kind=refresh`,
   `noop=false`, `loss_check=clean`, zero conflicts, zero pending, zero
   withdrawals. The store carries the FULL assessed set: 12 venues
   (`munich-*` ids), 17 communities (`munich-com-*` ids), 7 events
   (`munich-ev-*` ids), 0 photos.
8. `prune_holidays.py` (Munich-local, mirrors the Dublin/London helpers) saves
   `city.pre-holiday-prune.json` and writes `holiday-supplement.json`. The host
   lane is `DE` + `DE-BY` under the shared `host_scope_ids` rule (host
   `DE-BY` keeps its region plus the country prefix): 36 host holiday rows
   (24 public + 12 school) + 5 host coverage rows; base = 308 rows / 83
   coverage; totals 344 / 88 across 32 scopes. Every row is an edition row —
   no re-scoping, no findings, nothing invented.

## Coordinate tiers and judgment calls (Paris standard)

Result: **11 building, 1 area, 0 street, 0 exact_venue**. The conservative
Dublin rule: venue-tagged/building/listing pins -> building; campus-wide
evidence -> area; nothing promoted to exact_venue; no pin claimed more
precisely than its recorded evidence states.

- 11 records carry a venue-name place pin — a source-provided Google Maps pin
  (Design Offices x2, House of Communication, Impact Hub Munich, MTZ, Munich
  Urban Colab, St. Erika, The Byro) or an OSM node/way named for the venue or a
  house/building node at the venue-verified street number (BFV, SCCM, WERK1) —
  each independently corroborated in the record's own method text (~2-25 m).
- **TUM -> `area`** is the one non-building call: the record's own method text
  states the Nominatim result is "a campus-level point for the whole university,
  not a specific foyer; per-room precision is not available from any source and
  is recorded as a limitation" (the London campus-pin precedent).

The full per-venue tier map and basis ride in
`build/reviewed-inputs.build.json`'s appended notes; every quote is verbatim.

## Photos

None — the photo lane is a separate research card (Munich 3/5) and has not run.
The approved reviewed-inputs carry no photos key, the store carries an empty
`photos` dict, and a declared `photos` gap names this for the page stage.

## Holidays and host scope

`host_jurisdiction_id = DE-BY` — Bavaria's statewide Ferienordnung scope
(Bayerisches Staatsministerium für Unterricht und Kultus, Art. 5 Abs. 2
BayEUG; km.bayern.de + BayMBl. 2022 Nr. 747, captured 2026-12-05, card
t_555257c7, research_evidence_only, registry_writes none). There is no separate
Munich city school-holiday calendar, so every Munich venue is covered by DE-BY.

Under `host_scope_ids` the host lane keeps `DE` (German federal public
holidays, 10 rows + coverage) plus `DE-BY` (14 public + 12 school rows + 4
coverage rows) — exactly the card's "German federal public holidays + BAYERN
school scope". Because DE-BY carries school rows, the revision-1 host-lane
requirement (public layer + school layer or an evidenced `no_applicable_days`
finding) is satisfied by the edition rows themselves: **no store-side finding
is needed and none was invented** (unlike London's `GB:eng-wls`, which had to
carry one). Both host scopes are among the 32 comparison ids, so the store
lists 32 scopes once — the Dublin/London pattern, not the Milan/Stockholm
append pattern.

Declared gaps stay declared (store `declared_gaps`, kind `school_calendar`):
school-free Saturdays are left to individual schools (the announcement prints
no fixed list) and no amendment check was made on the 7 December 2022
Ferienordnung edition. No dates were invented; the registry's rows are copied
verbatim.

## Event context

The store's `event_context` is the standing programme profile carried
explicitly: `attendance 50`, `duration_hours 8` (fallback window 09:00-17:00),
`preferred_duration_hours 12` (preferred window 09:00-21:00), `start_local
09:00`, `soft_budget_usd 5000.0`, `currency USD`. Munich's brief carries no
preferred-window exclusion, so no normalization step runs (the Dublin-local
normalization does not apply); the store keeps both windows as the
Paris/Milan/Stockholm/London stores do. Store-level `currency` is EUR (venue
prices are printed in euros); `currency_assumptions` (3 strings) states that no
EUR/USD conversion is asserted and no figure is adjusted for charges.

## Prune shape vs London/Dublin/Paris/Milan/Stockholm

Munich is **32 scopes / 344 holiday rows / 88 coverage rows**. Every
difference from its neighbours is explained, none is a defect:

- **Scopes 32:** both host scopes (`DE`, `DE-BY`) are already among the 32
  comparison ids (the Dublin/London pattern), so nothing is appended. London is
  also 32 (its `GB:eng-wls` host is in the base); Dublin 32; Paris 34 (appends
  `FR` + `FR:paris`); Milan/Stockholm 34 (append host country + city scope).
- **Holiday rows 344:** the same `eee7c8a6` 32-id keep-set total London and
  Dublin carry (335 other-base rows + 9 `DE` + 26 `DE-BY` host rows; base 308 +
  host 36).
- **Coverage 88 = 83 base + 5 host, all edition rows.** London's 89 = 85 base +
  4 host, where its host block is 1 edition row + 2 re-scoped Camden rows + 1
  non-edition `no_applicable_days` finding (the London-local t_09d80e39 fix).
  Munich has no finding (school lane populated) and no re-scoping, so its 88
  are all edition rows: 1 `DE` + 4 `DE-BY` host rows and 83 base rows.

## Gates (ACTUAL exit codes, logged)

1. `city_store.py --check research/munich/city/city.json --registry <edition>`
   — **exit 0**, `OK: research/munich/city/city.json (schema city-store/1, 12
   venues)`.
2. `school_completeness.py --store research/munich/city/city.json --city
   munich-de` — **exit 0**, `VERDICT: PASS — 0/1 cities failed`. Owned scope
   `DE-BY` (north4): 4 expected / 4 present / 0 declared / 0 gaps — the host
   school lane is fully covered by the registry rows (DE-BY publishes a summer
   break, so no silent gap like London's Camden). The 3 `COMPARE-GAP` lines
   (`GB-ENG:camden/summer`, `GB-NIR/summer`, `US-NY:nycps/summer`) are the
   pre-existing edition-wide comparison diagnostics every six-layer store on
   this edition carries — identical to the Dublin/Paris/London build notes —
   and per the gate's own contract comparison lanes are diagnostics and do not
   decide the city verdict.
3. `prune_holidays.py --check` — **exit 0**, all 10 checks OK (`holidays_pruned`,
   `coverage_pruned`, `jurisdiction_ids`, `base_ids_32`, `host_rows`,
   `host_coverage`, `host_school_lane`, `edition_cov_verbatim`,
   `supplement_digest`, `edition_digest`).
4. `holiday_gloss_lint.py research/munich/city/city.json` — **exit 0**,
   `PASS: 0 non-Latin store holiday labels, all glossed`.
5. Re-merge noop proof (wrote only to profile scratch): `noop=true`, replay
   **byte-identical** to the store — sha256 `927cd0b0c6ef1460beccf7048fc14a687003c5a0e30c4b3e3d6f1c83f713b71c`
   for both the store and the replay. **exit 0**.

## Outputs (sha256, bytes where measured)

- `research/munich/city/city.json` — canonical merged and pruned store,
  sha256 `927cd0b0c6ef1460beccf7048fc14a687003c5a0e30c4b3e3d6f1c83f713b71c`.
- `research/munich/city/city.pre-holiday-prune.json` — pre-prune backup,
  sha256 `d628a4945924e2482d2376e41f62b0ea3960cc3ff32270d4ccc6b0baf3c871a0`.
- `research/munich/city/holiday-supplement.json` — `DE` + `DE-BY` host layer
  (36 holiday rows + 5 coverage rows, all verbatim edition rows), sha256
  `00b171ce97de735dc3554834541bd8c11038aa8f883eb223d79f9dcca1eabaca`.
- `research/munich/city/prune_holidays.py` — Munich-local prune/check helper
  (the shared helper is hardcoded to another city; read-only).
- `research/munich/city/build/` — `assemble_bundle.py`,
  `write_brief_inputs.py`, `prepare_reviewed_inputs.py`,
  `reviewed-inputs.build.json` (`c643c198…`), converter `seed.json`
  (`967f841a…`), `city-run.json` (`3072a633…`), `conversion-report.json`,
  `merge-report.json`.
- `research/munich/2027/` new bundle inputs: `venues.raw.json` (`5296d42e…`),
  `communities.raw.json` (`40015e73…`), `venues.shortlist.json` (`f054fc5a…`),
  `city_input.json` (`ba6c0528…`), `reviewed-inputs.json` (`ad466309…`). The
  approved inputs (`venues/`, `venues-bridged/`, `communities.json`,
  `local_requirements.json`, `calendar_conflicts.json`, `captures/`) were not
  edited.

## Merged counts (read from the store bytes)

- 12 venues (`munich-*` ids; 1 `shortlist_ready` + 11 `lead` lifecycle bands;
  11 `open` + 1 `pre_opening` in the raw evidence; all 12
  `needs_human_verify: true` — their verification questions are the declared
  gaps; St. Erika's pre-opening state rides in its own questions/evidence:
  "taking shape", café planned spring 2027).
- 17 communities (`munich-com-*` ids; 11 active / 4 intermittent / 2 dormant).
- 7 events (`munich-ev-*` ids — the 7 `calendar_conflicts.json` rows carried as
  contextual calendar claims, never as venue or date selection).
- 0 photos (declared gap; photo lane is Munich 3/5).
- 344 holiday rows across 32 scopes (209 public + 135 school) / 88 coverage
  rows; host lane 36 rows (24 public + 12 school) + 5 coverage rows.
- 3 dated local-requirements claims (language `partial`/open_question as
  researched — the authority prints no event-specific rule; alcohol and food
  `checked`; all `verified_at 2026-12-06`, card t_f0623820).
- 8 declared gaps; 49 sources consulted (the 5 mandatory calendar sources
  recorded honestly as `not_checked` with no date); 1 run
  (`run-20261206-munich-de-b1`, refresh).

## Residual risk / notes

- No page render, no publishing, no commits/pushes (card rules). Munich is not
  in the published-city manifest yet — the manager adds the record at publish.
- The `school_completeness` comparison diagnostics are edition-wide (not a
  Munich defect); the owned verdict is PASS with 0 gaps.
- The `language` claim is `check_status: partial` with `state: open_question`
  and `needs_human_verify` — the honest research outcome (the consulted
  authority prints no event-specific language rule); the validator accepts it
  and the declared `language` gap names it.
- M1's bridge judgment flag rides in the reviewed notes for the reviewer: 6
  records keep their recording question labelled `booking_terms` (soft) per
  minimal intervention, 5 were remapped to `other_material` — a mixed
  soft/material split across the city for the same question class. A city-wide
  relabel is a tiering decision for the reviewer, not a schema fix, and was
  not made on this card.
- The venue projection keeps venue status in the record's questions/evidence
  (the store's `evidence` is a claim list, the same shape London and Dublin
  stores carry); the pre-opening state is declared in the store's
  `venue_status` gap and quoted in St. Erika's own verification questions.