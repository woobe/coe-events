# London city store build — Run B

Build run: 2026-12-06 UTC. City slug `london-gb`. Research bundle
`research/london/2027` (30 assessed venues, 16 communities, 18 dated calendar
conflict rows); run id `run-20261206-london-gb-b1`; fixed `--updated-at
2026-12-06T12:00:00Z`. No git commands, no edit to any approved `research/london/2027/`
input other than creating `reviewed-inputs.json`, and no memory-bank edit in this
card. The manager owns publishing.

## Pipeline

1. `build/prepare_reviewed_inputs.py` reads the approved
   `research/london/2027/reviewed-inputs.json`, `venues.raw.json`,
   `local_requirements.json` and `photo-verdicts.json`, and writes only
   `build/reviewed-inputs.build.json`. It derives the 30 `venue_coordinates`
   entries from each raw venue's OWN recorded geocode evidence
   (`evidence.geo_provenance.geo_tier` / `.method`, `evidence.geo_note`), quoting
   the record's words verbatim and carrying that record's own geocode source URL
   and access date. Nothing is synthesised; the approved file is never edited.
2. Registry edition verification: `references/editions/school_holidays-eee7c8a6.json`,
   SHA-256 `eee7c8a67f906002140b00a84878d7c5f31d9257727e3d9283b9105c17239753`
   (the same edition Dublin and Paris pin). It carries 88 jurisdiction ids,
   971 holiday rows and 209 coverage rows. `GB:eng-wls` is present with 9 holiday
   rows (all `kind: public_holiday` — the England & Wales national bank-holiday
   layer) and 1 coverage row; no `GB:eng-wls` school rows exist. The 32-id
   comparison keep set covers 344 holiday rows / 88 coverage rows. The six GB ids
   present are `GB-ENG:camden`, `GB-NIR`, `GB-SCT`, `GB-SCT:edinburgh`,
   `GB-WLS:cardiff`, `GB:eng-wls`. No registry row was edited or fabricated.
3. Conversion command:
   `python3 ~/.hermes/skills/plan-event/scripts/research_to_city_run.py --bundle research/london/2027 --reviewed-inputs research/london/city/build/reviewed-inputs.build.json --registry ~/.hermes/skills/plan-event/references/editions/school_holidays-eee7c8a6.json --out-dir research/london/city/build --run-id run-20261206-london-gb-b1 --updated-at 2026-12-06T12:00:00Z`
   Result: 30 venues, 18 events, 0 shells, 16 communities, 85 sources. The 18
   events are the 18 `calendar_conflicts.json` rows (dated conflict evidence —
   MoneyLIVE Summit, London Tech Week, Wimbledon, Notting Hill Carnival, etc.),
   carried as contextual calendar claims, never as venue or date selection.
4. Merge command:
   `python3 ~/.hermes/skills/plan-event/scripts/city_store.py --merge-run research/london/city/build/city-run.json --store research/london/city/build/seed.json --out research/london/city/city.json --report research/london/city/build/merge-report.json --registry ~/.hermes/skills/plan-event/references/editions/school_holidays-eee7c8a6.json --updated-at 2026-12-06T12:00:00Z`
   Result: refresh, `noop=false`, loss check clean, zero conflicts, zero pending,
   zero withdrawals. The store carries the FULL assessed set: 30 venues
   (15 `open` from the `shortlist_ready` band, 15 `lead`; 0 `closed`, 0
   `eligible`), 16 communities, 18 events and 37 photos.
5. `prune_holidays.py` saves `city.pre-holiday-prune.json` and writes
   `holiday-supplement.json`. The 32 comparison IDs include `GB:eng-wls`; the host
   scope is also `GB:eng-wls`, so it is already represented among those IDs and no
   extra host scope is added (unlike Milan/Stockholm, which each append a host
   country + city scope). The host layer is copied verbatim into the supplement
   and is also counted among the store's 344 holiday rows / 89 coverage rows
   (335 other-base holiday rows + 9 `GB:eng-wls` host rows; 87 other-base coverage
   rows + 2 host coverage rows: the edition's `public_holiday_coverage` row plus
   the evidenced `no_applicable_days` finding below). The final store lists the
   comparison IDs once, not a duplicated `GB:eng-wls` scope.
6. Re-merge noop proof used the same fixed `--updated-at` and wrote only to
   profile scratch. Report says `noop=true`, zero conflicts; SHA-256 is identical
   for the store and the replay:
   `7b30919ea91ff50eb0a55a97dd5e2738fe0bcffcc24e87e82cfb2075d02c713b`.

## Coordinate tiers and judgment calls (Paris standard)

Tier mapping is conservative (the Dublin rule, Paris standard): campus-wide and
postcode-centroid evidence -> `area`; explicitly street-level evidence ->
`street`; venue-tagged / building / listing pins -> `building`; no point is
promoted to `exact_venue` and no pin is claimed more precisely than its own
recorded evidence states. Result: **24 building, 6 area, 0 street, 0 exact_venue**.
Every claim quotes the record verbatim; the full per-venue tier map and basis ride
in `build/reviewed-inputs.build.json`'s appended notes. Three judgment calls are
documented (not silently baked in):

- **Imperial Venues (Imperial College London) -> `area`.** The record's tier label
  is `venue_pin`, but its own precision statement is *"The pin is campus-level
  (Google place 'Imperial College London'); the recorded space (Sherfield Building)
  and the other spaces sit on and around the same South Kensington campus, and no
  more precise operator pin is published."* The operator's own pin is campus-level,
  so the pin is held at `area` (the bare `venue_pin` label alone would overstate).
- **Here East (Queen Elizabeth Olympic Park) -> `area`.** The source-provided
  Event Inc listing map pin's independent corroboration is a *"campus-area point"*
  (OSM landuse/commercial) clustering within ~150 m, and the operator's map link is
  a postcode search *"not a precise venue pin"*. Never promoted beyond the recorded
  evidence: campus-area/postcode-level corroboration -> `area`. The listing pin
  rides verbatim in the quote for a reviewer to promote to `building`.
- **Southbank Centre (Waterloo) -> `building`.** The matching building call: its
  source-provided Hire Space listing JSON-LD venue pin is confirmed by a venue-name
  `arts_centre` relation that *"confirms the source pin sits on the venue complex"*
  (~60 m apart inside the complex); the Paris listing/JSON-LD-pin precedent maps
  this class to `building`. The ~60 m caveat rides verbatim in the quote.

## Photos

The reviewer-approved `photo-verdicts.json` allowlist (37 URLs across 10 venues,
from 145 candidates; 108 withheld) is the only photo source. The store carries
exactly those 37 and nothing from the withheld set (verified: no withheld URL
appears in the carried photos). London is the **first city to carry a non-empty
top-level `photos` dict** (Paris and Dublin carry an empty one); the converter
represented photos through the reviewed-input `photos` channel, so the requirement
was neither forced nor dropped. Reviewer caveats ride for the page stage in the
build-input notes (non-blocking): the `impact-hub-london` allow entry is
people-focused (venue identified by a branded prop cube; its observed field is
honest); the Barbican AVIF hero's screen wordmark read ambiguously in one pass but
renders as an unambiguous interior function space and the jpg variant clearly reads
`barbican`.

### Photo schema migration (Run B page-render card, manager ruling t_504346cf)

Run B blocked (attempt 1) because `city_page._photo_cleared` requires BOTH a
`verified` field (HTTP 2xx) and a non-empty `licence`/`rights` string; the
verdict-derived photos carried only `observed`/`reason`/`rights_basis`, so all 37
filtered out and zero gallery tiles rendered. Manager ruling 2026-12-06 12:46 UTC
chose OPTION 2: re-emit the 37 allowlisted photos through the established schema.
This migration is the only store change permitted by that ruling.

What changed (and only this): each of the 37 approved photo records in the
`photos` field gained exactly three keys —

- `verified`: `{"status": <HTTP status>, "bytes": <body size>, "content_type": <MIME>}`
  — the Budapest raw-photo template shape;
- `checked_on`: the date of the real HTTP liveness check below;
- `licence`: the verdicts' EXISTING `rights_basis` text carried verbatim (this
  carries already-recorded rights information; it is NOT a new rights review and
  nothing was authored).

The allowlist, URLs, venue attribution, and `observed`/`reason` content are
UNCHANGED; nothing from the withheld set was added. Serialisation is the store's
existing form (`indent=2, sort_keys=True, ensure_ascii=False` + trailing newline),
and a before/after diff proves the change is confined to the `photos` field: the
only differing top-level key is `photos`, and every non-photos value is identical.

Why surgical rather than input-level: `build/prepare_reviewed_inputs.py` enforces
exact equality between the reviewed-inputs photos and the verdicts allowlist and
aborts (`SystemExit: approved photos differ from the photo-verdicts allowlist`) on
any added field, and the build scripts are read-only under the ruling — so the
ruling's permitted surgical `city.json` `photos`-field route was used, with this
section as its documentation.

HTTP liveness evidence (real, dated; nothing inferred). Method: `curl` GET with a
browser user agent, redirects followed, no referrer sent (matching the page tiles'
`referrerpolicy="no-referrer"`), 30 s cap. Window 2026-12-06T12:56:00Z to
2026-12-06T12:56:04Z. Result: 37/37 HTTP 200. Per-URL record
(venue | url | status | bytes | content-type | checked-at):

```
london-14cdfa4b3ce7 | https://www.plexal.com/wp-content/uploads/2026/09/Plexal_centre-stage-theatre.webp | HTTP 200 | 55800 bytes | image/webp | 2026-12-06T12:56:00Z
london-14cdfa4b3ce7 | https://www.plexal.com/wp-content/uploads/2026/09/Plexal_centre-stage-event.webp | HTTP 200 | 119002 bytes | image/webp | 2026-12-06T12:56:00Z
london-14cdfa4b3ce7 | https://www.plexal.com/wp-content/uploads/2026/09/Plexal_bleachers.webp | HTTP 200 | 97450 bytes | image/webp | 2026-12-06T12:56:01Z
london-14cdfa4b3ce7 | https://www.plexal.com/wp-content/uploads/2026/09/hire-img-2@2x.jpg | HTTP 200 | 140950 bytes | image/jpeg | 2026-12-06T12:56:01Z
london-2437cef53f30 | https://london.hackspace.org.uk/images/photos/photo_2.jpg | HTTP 200 | 7488 bytes | image/jpeg | 2026-12-06T12:56:01Z
london-2437cef53f30 | https://london.hackspace.org.uk/images/photos/photo_6.jpg | HTTP 200 | 5716 bytes | image/jpeg | 2026-12-06T12:56:01Z
london-3d806bc45956 | https://cdn.eventinc.co.uk/images/venues/95/920/original.jpg | HTTP 200 | 606982 bytes | image/jpeg | 2026-12-06T12:56:01Z
london-3d806bc45956 | https://cdn.eventinc.co.uk/images/venues/95/907/original.jpg | HTTP 200 | 278286 bytes | image/jpeg | 2026-12-06T12:56:01Z
london-3d806bc45956 | https://cdn.eventinc.co.uk/images/venues/95/912/original.jpg | HTTP 200 | 1274504 bytes | image/jpeg | 2026-12-06T12:56:01Z
london-3dc94243e7ed | https://www.bl.uk/images/v5dwkion/production/824598909d5fc7b36d0459663858ef3a5139bbed-3872x2581.jpg/pigott-theatre.jpg?auto=format | HTTP 200 | 1464339 bytes | image/jpeg | 2026-12-06T12:56:01Z
london-3dc94243e7ed | https://www.bl.uk/images/v5dwkion/production/9f45323beec0c4717ff75ba2ff6db9eb02aee1cd-6592x4395.jpg/kings-library.jpg?auto=format | HTTP 200 | 3174690 bytes | image/jpeg | 2026-12-06T12:56:02Z
london-3dc94243e7ed | https://www.bl.uk/images/v5dwkion/production/7e40eff4c852c67ff4996830caad3500d0827093-4128x2752.jpg/boardroom-christmas-dinner-table-set.jpg?auto=format | HTTP 200 | 1452605 bytes | image/jpeg | 2026-12-06T12:56:02Z
london-3dc94243e7ed | https://www.bl.uk/images/v5dwkion/production/15ae8e081425ec7bc61d95fc8fa84a6eb9c3c22f-3872x2581.jpg/knowledge-centre-bar-christmas.jpg?auto=format | HTTP 200 | 1987832 bytes | image/jpeg | 2026-12-06T12:56:02Z
london-3dc94243e7ed | https://www.bl.uk/images/v5dwkion/production/b4a9857276d067fd52620e4d38eb5c251ece4403-6420x4280.jpg/venue-hire-banner.jpg?rect=0,447,6420,3371&w=1200&h=630&auto=format | HTTP 200 | 135670 bytes | image/jpeg | 2026-12-06T12:56:02Z
london-4182ba18e423 | https://wiltons.org.uk/wp-content/uploads/2024/09/Hall-V.jpeg | HTTP 200 | 188615 bytes | image/jpeg | 2026-12-06T12:56:02Z
london-4182ba18e423 | https://wiltons.org.uk/wp-content/uploads/2024/06/Hall-III.jpeg | HTTP 200 | 200846 bytes | image/jpeg | 2026-12-06T12:56:02Z
london-4182ba18e423 | https://wiltons.org.uk/wp-content/uploads/2024/08/Wiltons-Mahogany-Bar-no-credit-needed.png | HTTP 200 | 1125781 bytes | image/png | 2026-12-06T12:56:02Z
london-4182ba18e423 | https://wiltons.org.uk/wp-content/uploads/2024/09/Mezzanine-scaled.jpeg | HTTP 200 | 844682 bytes | image/jpeg | 2026-12-06T12:56:03Z
london-51c079937e3e | https://www.rigb.org/sites/default/files/styles/original/public/galleries/828x552_vh%20theatre_Matt%20Chung.jpg.webp?itok=hMQMwnIR | HTTP 200 | 70046 bytes | image/webp | 2026-12-06T12:56:03Z
london-51c079937e3e | https://www.rigb.org/sites/default/files/styles/original/public/galleries/828x552_VH%20library_Matt%20Chung.jpg.webp?itok=yc4srG6C | HTTP 200 | 131676 bytes | image/webp | 2026-12-06T12:56:03Z
london-51c079937e3e | https://www.rigb.org/sites/default/files/styles/original/public/galleries/828x552_conversation%20room_Matt%20Chung.jpg.webp?itok=JZccMsCc | HTTP 200 | 72986 bytes | image/webp | 2026-12-06T12:56:03Z
london-51c079937e3e | https://www.rigb.org/sites/default/files/styles/original/public/galleries/828x552_georgian%20room_Matt%20Chung.jpg.webp?itok=OjExokG0 | HTTP 200 | 116418 bytes | image/webp | 2026-12-06T12:56:03Z
london-51c079937e3e | https://www.rigb.org/sites/default/files/styles/original/public/galleries/828x552_grand%20staircase_Matt%20Chung.jpg.webp?itok=fb8Tx3Ip | HTTP 200 | 103536 bytes | image/webp | 2026-12-06T12:56:03Z
london-51c079937e3e | https://www.rigb.org/sites/default/files/styles/original/public/galleries/828x552_writing%20room_Matt%20Chung.jpg.webp?itok=_obWS0vf | HTTP 200 | 107332 bytes | image/webp | 2026-12-06T12:56:03Z
london-815875be8742 | https://rich-mix.transforms.svdcdn.com/production/Private-Hires/Spaces/The-Mix/Untitled-design-22.jpg?w=600&h=371&q=100&auto=format&fit=crop&dm=1778593861&s=4802ebfa48a43a148a53af5d79e2d72a | HTTP 200 | 43794 bytes | image/jpeg | 2026-12-06T12:56:03Z
london-815875be8742 | https://rich-mix.transforms.svdcdn.com/production/Private-Hires/Hold-a-conference-or-meeting/K7A2867-2.jpg?w=540&h=334&q=100&auto=format&fit=crop&dm=1778245142&s=2817167429964b839358665a1b4ad0a2 | HTTP 200 | 29225 bytes | image/jpeg | 2026-12-06T12:56:03Z
london-815875be8742 | https://rich-mix.transforms.svdcdn.com/production/Private-Hires/Celebrate-community-and-causes/Richmix-111221-QUICK-3.jpg?w=540&h=334&q=100&auto=format&fit=crop&dm=1778243489&s=51daac6c49142e6463a834024ed61179 | HTTP 200 | 54474 bytes | image/jpeg | 2026-12-06T12:56:03Z
london-93cb5cf8e46e | https://london.impacthub.net/wp-content/uploads/2025/01/RACHELFERRIMAN-1-TRITON-SQUARE-037.jpg | HTTP 200 | 773388 bytes | image/jpeg | 2026-12-06T12:56:03Z
london-93cb5cf8e46e | https://london.impacthub.net/wp-content/uploads/2025/02/Charity-Meet-Up-April-2024-4964-scaled.jpg | HTTP 200 | 674098 bytes | image/jpeg | 2026-12-06T12:56:04Z
london-93cb5cf8e46e | https://london.impacthub.net/wp-content/uploads/2025/03/Impact_Hub_Launch_23_05_24_0132-1-scaled.jpg | HTTP 200 | 444353 bytes | image/jpeg | 2026-12-06T12:56:04Z
london-93cb5cf8e46e | https://london.impacthub.net/wp-content/uploads/2025/10/impact-hub-event-30sep25-106.jpg | HTTP 200 | 298730 bytes | image/jpeg | 2026-12-06T12:56:04Z
london-93cb5cf8e46e | https://london.impacthub.net/wp-content/uploads/2025/12/IHKC_ASSETS2-38-1-1024x683.jpg | HTTP 200 | 102631 bytes | image/jpeg | 2026-12-06T12:56:04Z
london-9ff99bc36b6c | https://www.barbican.org.uk/sites/default/files/styles/hero_constrained_small/public/images/2023-11/BARBICAN-MAY-2023-0997_LR%20copy.jpg.avif?itok=EoOZDnx- | HTTP 200 | 91009 bytes | image/avif | 2026-12-06T12:56:04Z
london-9ff99bc36b6c | https://www.barbican.org.uk/sites/default/files/styles/promo_small_jpg/public/images/170105_barbican_194.jpg?itok=R54_2qpM | HTTP 200 | 26142 bytes | image/jpeg | 2026-12-06T12:56:04Z
london-9ff99bc36b6c | https://www.barbican.org.uk/sites/default/files/styles/promo_small_jpg/public/images/170105_barbican_243.jpg?itok=RLOFpH25 | HTTP 200 | 28660 bytes | image/jpeg | 2026-12-06T12:56:04Z
london-fefdd061ee50 | https://www.venuesearchlondon.com/media/image/8762/l/the-old-truman-brewery-f-block-first-floor.jpg | HTTP 200 | 68051 bytes | image/jpeg | 2026-12-06T12:56:04Z
london-fefdd061ee50 | https://www.venuesearchlondon.com/media/image/8766/l/the-old-truman-brewery-the-boiler-house.jpg | HTTP 200 | 81470 bytes | image/jpeg | 2026-12-06T12:56:04Z
```

Post-migration state: `city_store.py --check` OK (schema city-store/1, 30 venues).
Store sha256 before: `7b30919ea91ff50eb0a55a97dd5e2738fe0bcffcc24e87e82cfb2075d02c713b`
(card baseline; kept as `city.pre-photo-migration.json` in the render card's
scratch). Store sha256 after: `80c11a3670bb14bb60eb9ad596eae7e66e99b93f3a634094c180623ed8a3b62a`.
Rendered page `summary/london-summary.html` sha256 `7b2122db23403d6742258b4f3c33bfc1c266cc74c2a1b40e34928c3d65e6d3c5`
(deterministic: two renders byte-identical; 26 gallery tiles across the 10 photo
venues under the renderer's standard four-slot selection; 0 withheld URLs; the
raw evidence JSON is attached to kanban card t_504346cf).

## Holidays and host scope

`GB:eng-wls` (the England & Wales national scope in the pinned edition) is
London's host layer. It is a **public-holiday (bank-holiday) scope only**: its 9
holiday rows are `public_holiday`, and it carries no school rows, because England
& Wales publishes no national school-holiday calendar. The authority's own GOV.UK
school-term-dates page (accessed 2026-12-05, capture
`research/london/2027/captures/calendar/govuk_school_term_dates.html`; research
record `captures/calendar/school_holiday_research.json`, card `t_f73e62da`, status
`research_evidence_only`) prints no England-wide 2027 calendar and routes term,
half-term and holiday dates to each local council.

Because the revision-1 local-calendar gate requires a public layer **plus** a
school layer or an evidenced `no_applicable_days` coverage finding, the reviewed
input carries one evidenced `no_applicable_days` finding for `GB:eng-wls`
(`finding_basis: affirmative`, a note naming what it covers and where it was read,
`accessed_on: 2026-12-05`, `source_url` the GOV.UK page). This is an affirmative
authority statement, **not** an invented school row and **not** a missing-edition
encoding.

London's own borough/academy school authority is explicitly **unresolved** and is
carried as a declared gap quoting `city_input.json`'s
`holiday_and_school_context_note`: no borough scope is chosen as London's
authority, **Camden is not selected** (it is a worked borough example only), and no
borough date is inferred. The `no_applicable_days` finding and the declared gap
together are the honest representation; no school dates were fabricated.

## Event context

The store's `event_context` is the standing programme profile carried explicitly:
`attendance 50`, `duration_hours 8` (fallback window 09:00-17:00),
`preferred_duration_hours 12` (preferred window 09:00-21:00), `start_local 09:00`,
`soft_budget_usd 5000.0`, `currency USD`. The `currency` field is the store-level
soft-budget currency (USD); London venue prices are printed in GBP per
`city_input.json`'s `currency_assumptions`, and no GBP/USD conversion is asserted
(no approved dated FX evidence is part of this brief). London's brief carries no
preferred-window exclusion, so — unlike Dublin — **no normalization step runs**: the
store keeps both windows, the same shape the Paris, Milan and Stockholm stores
carry. Dublin's removal of `preferred_duration_hours`/`preferred_end_local` is
documented in its own build-notes as a "Dublin-local generated-seed normalization"
and is not a shared-pipeline step, so it does not apply to London.

## Prune shape vs Milan/Stockholm

Milan and Stockholm reach 34 scopes / 352 holiday rows / 83 coverage rows. London
is **32 scopes / 344 holiday rows / 89 coverage rows**. Every difference is
explained, none is a defect:

- **Scopes 32 vs 34:** London's host scope `GB:eng-wls` is already one of the 32
  comparison IDs (the Dublin/`IE` pattern), so no host scope is appended. Milan
  appends `IT` + `IT:milano` and Stockholm appends `SE` + `SE:stockholm` on top of
  the 32. London adds no borough scope because its borough/academy authority is an
  unresolved declared gap.
- **Holiday rows 344 vs 352/355:** London pins edition `eee7c8a6`, whose 32-id keep
  set is 344 rows (the same keep-set total Dublin and Paris carry). Milan and
  Stockholm pin the older `b27c1aec` edition (334 keep-set rows) and then add their
  extra host-scope rows, reaching 352/355. The gap is edition pinning plus host
  scope composition, not fabrication.
- **Coverage 89 vs 83:** London's `eee7c8a6` keep set is 88 coverage rows plus the
  one evidenced `no_applicable_days` finding = 89. Milan/Stockholm's `b27c1aec`
  keep set is 81 coverage rows plus 2 host-scope coverage rows = 83.

## Gates

- `python3 ~/.hermes/skills/plan-event/scripts/city_store.py --check research/london/city/city.json --registry ~/.hermes/skills/plan-event/references/editions/school_holidays-eee7c8a6.json` — **OK**, schema `city-store/1`, 30 venues.
- `python3 research/london/city/prune_holidays.py --check` — **all checks OK**:
  pruned holiday and coverage counts (344/89), jurisdiction IDs, 32 base IDs, host
  row/coverage accounting (9 holiday rows, 2 host coverage rows), edition coverage
  verbatim, the single evidenced `no_applicable_days` finding, supplement digest and
  edition digest.
- Re-merge noop — **`noop=true`, byte-identical** (SHA-256
  `7b30919ea91ff50eb0a55a97dd5e2738fe0bcffcc24e87e82cfb2075d02c713b` for both the
  store and the replay).
- `python3 ~/.hermes/skills/plan-event/scripts/holiday_gloss_lint.py research/london/city/city.json` — **PASS**, 0 non-Latin store holiday labels, all glossed.
- `python3 ~/.hermes/skills/plan-event/scripts/school_completeness.py --store research/london/city/city.json --city london-gb` — **FAIL, but only because no shape exists for `GB:eng-wls`** (the gate's `SHAPE_BY_SCOPE` column has `GB-ENG:camden`, `GB-NIR`, `GB-SCT:edinburgh`, `GB-WLS:cardiff` and `IE`, but no national `GB:eng-wls` entry; an owned scope with no shape cannot assert expectations, so it reports scopes 0 / exp 0 / gaps 0 / FAIL). This is a **skill-side data fix** — adding a `gb` shape with a dated authority reference, the way `ro4`/`cz4`/`fr` would carry theirs — owned by the skill/page card, NOT a London store-data defect and not something to synthesise on a store-build card. It was pre-ruled on this card and is recorded here, not blocked on. The three `COMPARE-GAP` lines (`GB-ENG:camden/summer`, `GB-NIR/summer`, `US-NY:nycps/summer`) are the pre-existing base comparison diagnostics every six-layer store on this edition carries — identical to the Dublin and Paris build notes — not London defects, and comparison lanes do not decide the city verdict.

## Outputs

- `city.json` — canonical merged and pruned city store (SHA-256
  `7b30919ea91ff50eb0a55a97dd5e2738fe0bcffcc24e87e82cfb2075d02c713b`).
- `city.pre-holiday-prune.json` — pre-prune store backup (SHA-256
  `ba268d21e94c403122fd905b9b5e365ab59e7b93c2c4f3f7b763071721832f23`).
- `holiday-supplement.json` — `GB:eng-wls` host layer (9 edition holiday rows +
  the edition `public_holiday_coverage` row + the evidenced `no_applicable_days`
  finding) from the pinned edition (SHA-256
  `61b4b72233e71307ec6125e30a533d776d543b9372784faed8eff0fb0d9949f9`).
- `prune_holidays.py` — London-local prune/check helper; the shared
  `prune_holidays.py` is hardcoded to another city and is read-only.
- `build/prepare_reviewed_inputs.py`, `build/reviewed-inputs.build.json`,
  converter `seed.json`/`city-run.json`/`conversion-report.json`, merge report.
- `research/london/2027/reviewed-inputs.json` — the approved input (created on this
  card; the only new file under `research/london/2027/`).

## Residual risk / notes

- No broad test suite was run; this data-build card's pipeline and all requested
  data gates were run. No city page render or publishing was performed; the
  `london-gb` page profile and the skill-side `gb` completeness shape are page/card
  follow-ups, and the manager adds the published record at publish.
- Coordinate precision-tier judgments are conservative and documented from each
  source record's own tier wording for reviewer verification. Two pins are held at
  `area` where a reviewer may promote them on better evidence (Here East, Imperial
  Venues); Southbank Centre is the matching `building` call under the Paris
  listing-pin precedent.
- The `school_completeness` FAIL is the pre-ruled missing-`gb`-shape case, not a
  store defect; the three comparison-lane gaps are edition-wide diagnostics.
- The five mandatory calendar sources are recorded honestly as `not_checked` with
  no date rather than an invented one (the converter's conversion report carries
  this disposition).

## School-holiday scope fix (task t_09d80e39, 2026-12-06)

Joe checked the live London page: the calendar showed the bank holidays but no
school breaks. The England school-holiday data already existed in the pinned
registry edition under `GB-ENG:camden` (5 `school_holiday` rows, 2026-10 →
2027-06), but `GB-ENG:camden` does not match the `GB:eng-wls` host, so the host
school lane rendered empty. This card was a wiring/scoping fix only: no date was
researched, scraped, added or edited.

**The fix — data scoping, not renderer wiring.** The seven existing
`GB-ENG:camden` rows (5 `school_holiday` + 2 `school_holiday_coverage`) were
re-scoped to the host school subtree `GB:eng-wls:camden`, which the host lane
matches by its existing `item.startswith(host_jurisdiction + ":")` rule (the
same rule the Toronto board-host subtree uses). Row shape, evidence, sources and
`accessed_on` dates are byte-identical; only the `jurisdiction_id` moved. The
edition carries no `GB:eng-wls:camden` id, so the scope is backed by the
supplement — the same backing rule `city_store.py` applies to registry ids.
`GB-ENG:camden` stays in the 32-id base list and now carries zero rows in this
store. The declared `school_calendar` gap was narrowed (not removed): the page
now states that Camden's registry rows are drawn, and that the venue's own
borough/academy authority, Camden's summer-holiday start and autumn-term 2027
start, other London boroughs, and any England-wide calendar remain unresolved.
The `GB:eng-wls` `no_applicable_days` finding note is untouched — it is
scope-qualified to the national scope and remains true.

**Shared-code changes (FLAGGED — strictly additive, live tree only).** Two new
table keys were added so the re-scoped scope is named and gated:

- `scripts/school_completeness.py` `SHAPE_BY_SCOPE["GB:eng-wls:camden"] =
  "north4"` — required by `test_scope_shape_map_covers_every_live_store_scope`
  (every live store's school scopes must have a shape); the same authority
  prints the same break shapes as `GB-ENG:camden`, so the same shape gates it.
- `scripts/city_calendar.py` `SPANS_AUTHORITIES["GB:eng-wls:camden"] =
  "Camden Council"` — the host scope sentence and school bars name the
  authority that publishes the break instead of a raw scope id.

Both keys fire only on the jurisdiction id `GB:eng-wls:camden`, which exists in
no other city's store; the flag-day proof below confirms 0/40 other published
cities moved. Edits were made in the LIVE skill tree
(`~/.hermes/skills/plan-event`); the repo tree (`~/repo_dev/hermes-skills/plan-event`)
needs the same two entries synced at landing.

**London-local files changed.** `city.json` (7 rows re-scoped, gap narrowed,
registry bookkeeping: 33 jurisdiction ids, base 330 holiday / 85 coverage rows,
host 14 holiday / 4 coverage rows), `holiday-supplement.json` (national layer
verbatim + re-scoped Camden rows + new note), `prune_holidays.py` (HOST_IDS +
`_expected_host_rows` model; `--check` asserts base ids against the edition and
host-row content against the sidecar). Build mode is a proven fixed point:
re-running it on the fixed store reproduces `city.json` and the sidecar
byte-identically.

**Gate results (2026-12-06).**

- `city_store.py --check … --registry …` — **OK** (schema `city-store/1`, 30
  venues).
- `prune_holidays.py --check` — **all 10 checks OK** (the `host_rows` check now
  also compares sidecar content against the expected edition-derived rows).
- `holiday_gloss_lint.py` — **PASS** (0 non-Latin labels).
- `school_completeness.py --store … --city london-gb` — **FAIL, narrowed to one
  named gap**: owned scope `GB:eng-wls:camden` (north4) 4 expected / 3 present
  (autumn half-term, Christmas break, February half-term + Easter all present) /
  1 `silent_gap` = `summer`: "no multi-day school_holiday row overlaps the break
  window and no coverage row declares it absent …; coverage intersecting this
  window ends 2027-07-22". The pinned edition attests nothing after 2027-07-22
  and carries no summer-break row; inventing one or asserting a false
  `printed_none` is forbidden, so the gap stays open by design. Comparison
  diagnostics remain the edition-wide `GB-NIR/summer` and `US-NY:nycps/summer`
  (the old `GB-ENG:camden/summer` comparison gap moved to the owned lane).
- Wave gates: deterministic double render **byte-identical**; html5lib parse
  reports the **same 49 pre-existing `expected-named-entity` artifacts inside
  the inline-JS table row (line 535) as the pre-fix published page — zero new
  errors**, all tags balanced (`td` 562/562, `tr` 97/97, `table` 3/3, `div`
  59/59, `span` 1891/1891); label gate G1–G6 **all GREEN** (spans=30, views=22,
  labels expected=38 painted=38 red=0 @1440/390); `tab_label_lint` **OK**
  (UK | US | Canada | Germany | Ireland); **flag-day proof: 0/40** non-London
  published cities moved (all still render their pinned digests), London changed
  as expected.
- Narrowed test suite (`test_school_completeness.py`,
  `test_city_calendar_spans.py`, `test_city_store.py`, `test_city_page.py`):
  **337 passed, 2 failed — both failures pre-existing and unrelated** (verified
  by re-running them against the unmodified repo tree): the live tree's
  `fr3` shape (Paris, added after the repo sync) has no summer break, and
  `TAB_LABELS_BY_HOST` lacks `paris-fr`. Follow-up cards may be wanted for
  those two; neither is touched by this card.

**What displays now.** The host UK tab draws **four school-break bars** —
Christmas break (21 Dec 2026 – 1 Jan 2027), Half-term (15–19 Feb 2027),
Easter/spring holiday (26 Mar – 9 Apr 2027), Half-term (31 May – 4 Jun 2027) —
each named "Camden Council" with the Camden Council term-dates source. The
fifth registry row (Autumn half-term, 26–30 Oct 2026) is recorded in the store
and counted in the scope sentence ("Schools: 5 recorded rows from Camden
Council") but falls **before the calendar's fixed 2027 year** (`FIRST/LAST =
2027-01-01..2027-12-31`), so the existing renderer window does not draw it;
widening the window would be a page-wide renderer change affecting every city
and is out of this card's scope.

**Digests (for the manager's repin/publish — NOT done here).**

- store `city.json`: `b0c3921659e88ded22d232c3bf8bdca9db2e1ba8b913dd2b29471d817868b276`
- sidecar `holiday-supplement.json`: `a9873cee25272beebf7ce0266c7375f844a60b2a87dff140273e13defd4a0f18`
- page `summary/london-summary.html`: `5c9c17c47ac1fe59252503127aeddd78e4d7a9272db8b4d2403c8ea89dae3a32`

**Tooling note.** `html5lib 1.1` was installed into `~/repo_dev/hermes-skills/.venv`
(additive; the venv lacked it) to run the markup-validity check.