# Krakow store build — what was run

Build date 2026-12-02. Research bundle `research/krakow/2027` (approved round 3:
27 live rooms, 22 shortlist_ready / 5 lead, 1 closed — Hala Forum), city slug
`krakow-pl`. No git, no commit, no push, no `memory_bank.md` edit in this card;
the manager publishes.

## Pipeline (reproducible)

1. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`.
   The approved `reviewed-inputs.json` is read, never edited. Derivations, all
   recorded in the built file's `notes`:
   * `holiday_registry.public_jurisdiction_id` and `.edition_note` are prose the
     converter's strict schema rejects; both move verbatim into `notes`.
     `host_jurisdiction_id` is `PL:malopolska`; `PL` is its national parent.
   * `event_context` carries the FX block (PLN/USD at 4.0808, NBP table A,
     2026-12-02) the converter does not accept, so it moves into `notes`; the
     paired brief is built from `city_input.json` (50 pax, 8 h fallback, 12 h
     preferred, 09:00 start).
   * 27 venue coordinates are built from `venues.raw.json` itself: 26
     `building`, 1 `street` (Grand Hotel). Nothing is promoted.
   * `declared_gaps` are 15 prose strings → `{kind:"evidence", text,
     verified_at}`. All 15 are carried unchanged.
   * `local_requirements` arrived as four prose sentences (alcohol, food,
     insurance, language). The three dated claims the store requires were built
     from captured pages:
     - **alcohol** — the Radisson Blu listing's hotel-bar sentence
       (`Warto również wspomnieć o stylowym barze…`) is the only captured page
       that names alcohol for a stored venue; it names a bar, not a licence, so
       value state is `unknown` and no licensing route is asserted.
     - **food** — Qubus's own FAQ answer prints that rooms are let by the day
       and that the coffee break and lunch are an inseparable part of the rate
       (`Nie wynajmujemy sal na godziny … usługą nierozłączną.`); Fabryczna
       prints an in-house restaurant and Grzegórzki Park an external caterer.
       Catering is answered on 10 of 27 (7 in_house_available, 2 in_house_only,
       1 outside_allowed), unknown on 17; delivery is unknown on all 27.
     - **language** — Stara Zajezdnia and MOCAK publish Polish-only pages while
       Wyndham Grand and ICE print a Polish/English pair. Scoped as a
       site-language observation, not a statutory right.
   * `sources` (37 URLs) gain `checked_on: 2026-12-02` and `check_status`.
2. `build/add_city_stub.py` — `references/cities.json` had no `krakow-pl` stub,
   so the converter refused the run. The stub was added with `Europe/Warsaw`,
   `PLN`, bilingual false, 50 km, a whole-2027 window, the alias set
   (Krakow/Kraków/Cracow) and hub evidence from four captured pages
   (kotlinconf.com, devoxx.pl, meetup/gdg-krakow, meetup/web3-krk).
3. `build/add_closed_venue.py` — appends the one `venues.closed.json` record
   (Hala Forum) to `city-run.json` as `venue_tier: "closed"`, so the merge
   stores it with lifecycle `closed` and its own closure block.
4. Conversion against the pinned edition `school_holidays-3778bbbb`
   (SHA-256 `3778bbbb…`, byte-identical to the live registry: 86 scopes, 957
   holiday rows, 207 coverage rows):
   `research_to_city_run.py --bundle research/krakow/2027
   --reviewed-inputs build/reviewed-inputs.build.json --registry
   references/editions/school_holidays-3778bbbb.json --out-dir build
   --updated-at 2026-12-02T18:00:00Z --run-id run-20261202-krakow-pl-b1`
   → 27 venues, 5 events, 8 communities, 42 sources.
5. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --report build/merge-report.json --updated-at
   2026-12-02T18:00:00Z` → 28 venue records (27 live + 1 closed), loss check
   clean, `noop=false`.
6. `prune_holidays.py` — backs up `city.pre-holiday-prune.json`, keeps the 32
   comparison ids plus `PL`, `PL:malopolska`, and writes
   `holiday-supplement.json` (20 holiday rows, 4 coverage rows, sha256
   `ac250e71…`).

## Holiday layer: 34 scopes / 364 rows / 92 coverage

- Scopes: **34** = the 32 comparison ids + `PL` + `PL:malopolska`, the
  six-layer set.
- Rows: **364** = 344 base + 16 `PL` + 4 `PL:malopolska`.
- Coverage: **92** = 88 base + 1 `PL` + 3 `PL:malopolska`.
- Host scope: `PL:malopolska`; `PL` is its national parent and public layer.
  `PL:mazowieckie` (Warsaw's voivodeship, winter 1–14 February 2027) exists in
  the registry and is deliberately not applied or drawn.

### Against Prague

Prague (`prague-cz`) is researched but has no store and no page, so its counts
are the same-edition projection over its own six-layer set — the same 32 base
ids plus `CZ` and `CZ:prague`:

- Prague projection: **34 scopes / 366 rows / 91 coverage**.
- Krakow: **34 scopes / 364 rows / 92 coverage**.

Scope count is identical. Every difference is rows or coverage rows:

- **`PL` 16 vs `CZ` 14 (+2).** Poland has 14 occurrences in 2027 (1 and 6
  January, Easter Sunday and Monday, 1 and 3 May, Pentecost, Corpus Christi,
  15 August, 1 and 11 November, 24–26 December) plus the 1 and 6 January 2028
  tail. Czechia has 13 in 2027 plus the 1 January 2028 row. Poland prints
  Pentecost and Corpus Christi as their own rows where Czechia prints neither,
  and Czechia prints Good Friday where Poland does not.
- **`PL:malopolska` 4 vs `CZ:prague` 8 (−4).** Prague's school lane carries two
  district-split spring rows (Praha 1–5 22–28 February; Praha 6–10 1–7 March),
  a one-day half-year break, an Easter Thursday and an autumn break as well as
  summer and two Christmas rows. Małopolska's MEN framework closes the list at
  four breaks: Christmas 23–31 December, the two-week ferie zimowe, the spring
  break 25–30 March and summer 26 June–31 August.
- **Coverage +1.** `PL:malopolska` partitions into three rows because the
  2027/28 school framework is unpublished: 1 January–31 August attested,
  1 September–22 December **pending** (naming the spring and summer breaks it
  cannot yet fill), 23–31 December attested. `CZ:prague` partitions into two.

**The Małopolska winter-break weeks are 15–28 February 2027** (Monday 15
February to Sunday 28 February), the minister's middle group of the three
2026/27 ferie zimowe groups. Krakow therefore falls inside a school break from
15 February, not from 1 February; the Mazowieckie week (1–14 February) belongs
to Warsaw and is not used.

### Krakow's own layer on the page

`PL` paints 16 public bars with Polish names and their English gloss
(`Nowy Rok · New Year's Day`, `Wielkanoc – pierwszy dzień Wielkiej Nocy ·
Easter Sunday`, …). `PL:malopolska` paints four school bars — `Ferie zimowe
2027 · Winter break` (15–28 February), `Wiosenna przerwa świąteczna 2027 ·
Spring (Easter) break` (25–30 March), `Ferie letnie 2027 · Summer holidays`
(26 June–31 August) and `Zimowa przerwa świąteczna 2027/28 · Christmas (winter)
break` (23–31 December). Each is named on every week row it touches at 1440
and 390.

## Closed venue

`Hala Forum — food and event hall`, ul. Marii Konopnickiej 28, 30-302 Kraków,
is stored as a closed record (lifecycle `closed`, never scored, no tier), with
the LoveKraków report of 19 May 2025 as its closure citation
(`https://lovekrakow.pl/hala-forum-zamknieta-co-w-jej-miejsce`). It renders in
the page's never-ranked **Closed venues** table with a `Source` link on the
closure claim; the table caveat reads "A closure report can be wrong. These
rows are kept, not deleted."

## Gates

- `city_store.py --check research/krakow/city/city.json` (pinned edition and
  the default live registry): **OK** (schema city-store/1, 28 venues).
- `prune_holidays.py --check`: every count equals its array — holidays_pruned,
  coverage_pruned, jurisdiction_ids, base_ids_32, host_rows, host_coverage,
  supplement_digest, edition_digest all OK (364/364, 92/92, 34 ids, base 344,
  base coverage 88).
- `school_completeness.py --store research/krakow/city/city.json`: **PASS** for
  the owned scope `PL:malopolska` (shape `pl-malopolska`, 4 expected / 4 present
  / 0 declared / 0 gaps). The three base comparison diagnostics every
  six-layer store carries remain (`GB-ENG:camden/summer`, `GB-NIR/summer`,
  `US-NY:nycps/summer`).
- `holiday_gloss_lint.py research/krakow/city/city.json`: **PASS** (0 non-Latin
  store labels; Polish is Latin script, and every Polish row still carries
  `name_en`, which the page renders as the `· English` gloss).
- `city_page.py --store … --out summary/krakow-summary.html` → 1,544,493 bytes,
  sha256 `b472e24f…`. A second render to a scratch path is byte-identical
  (`b472e24f…`), so the render is deterministic.
- Manifest: no planned `krakow` stub existed in `research/published-cities.json`
  (the same was true of Taipei and Hanoi), so `build/repin_manifest.py` added
  the entry as `status: published` (region `europe`, country `pl`) with both
  digests repinned (store `2c53a57c…`, page `b472e24f…`).
- `city_index.py --site-root .` then `--check`: **ok — every input agrees and
  both pages are current**; 32 records, 29 published; **Europe renders nine
  cities** and the Krakow card links `summary/krakow-summary.html`.
- Label gate `tests/calendar_label_gate.py --input-page
  summary/krakow-summary.html --city krakow-pl`: **0 red**.
  `labels: expected=39 painted=39 red=0
  forms={'pair': 30, 'english-only': 12, 'full': 6, 'marker': 1}`;
  key parity store=23 page=23 missing=0 extra=0; G1/G2/G3/G5/G6 GREEN, G4 not
  asserted (no multi-variant school span in the store). Data gaps named by the
  gate: no office-only closure rows; no recorded span in 2027-09 or 2027-10.
- `grep 'data-gloss="missing"' summary/krakow-summary.html` → **0**.

## Disk

`df` after the build: `/` (overlay) 102 G used, **20 G available**, 84 %;
`/home/joe/data` 459 G used, 474 G free. `cleanup-small-volume.sh` was run.
