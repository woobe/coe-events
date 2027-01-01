# Munich venue bridge notes — Run A → store venue schema

Card: t_e98bc625 (Munich 1/5: resume assessment + venue schema bridge)
Date: 2026-12-06 (UTC), worker jnr-data
Input: `research/munich/2027/venues/*.json` — 12 records, all `record: run-a-venue-deep-dive/1`, `city: munich-de`.
Output: `research/munich/2027/venues-bridged/` — 12 files, one per venue, store schema.
Raw tree: read-only; every raw file mtime is 2026-12-05 (pre-run), `research/munich/` untouched except the new `venues-bridged/` directory.

## Gate result (the contract)

Every bridged record passes `validate_schema.py venue` (fresh run per file, exit code recorded):

- bfv-event-arena-brienner-gärten.json — exit 0 PASS
- design-offices-highlight-towers.json — exit 0 PASS
- design-offices-münchen-atlas.json — exit 0 PASS
- house-of-communication-serviceplan-überlab.json — exit 0 PASS
- impact-hub-munich.json — exit 0 PASS
- mtz-munich-technology-center.json — exit 0 PASS
- munich-urban-colab.json — exit 0 PASS
- science-congress-center-munich-sccm.json — exit 0 PASS
- st-erika-st-oberholz.json — exit 0 PASS
- the-byro.json — exit 0 PASS
- tum-main-campus-stammgelände-foyers-and-lecture-halls.json — exit 0 PASS
- werk1-werksviertel-mitte.json — exit 0 PASS

SUMMARY ok=12 bad=0. Gate sanity first: the Paris template itself was re-run before judging
Munich (`venues.raw.json` → exit 0, `communities.raw.json` local_community → exit 0), so the
gate is proven trustworthy for this round.

## Output format decision

Each file is a **single-entry JSON list** `[ {venue} ]`. Reasons:

- `validate_schema.py venue` is an ARRAY kind (exit 2 on a bare object), so one file per venue
  passes the CLI directly — "every bridged record must pass validate_schema venue" is checkable
  per file, not only via a harness.
- The list element is exactly the Paris store-schema entry (same 34 top-level keys, same order,
  asserted per file against `research/paris/2027/venues.raw.json[0]`).
- The store-build card can concatenate the 12 elements into `venues.raw.json` without reshaping.

Formatting: `json.dump(indent=1, ensure_ascii=False)` + trailing newline; every file was verified
to round-trip byte-identically.

## Contract sources (grepped before writing, per the task)

- `validate_schema.py` (plan-event scripts): `validate_venue` allowed-key set, closed enums
  (capacity_basis, screen/wifi, catering, recording, cost_basis, cost_rate_unit, event window,
  question kinds), cross-field rules (null cost ⇔ unknown basis + cost_unknown question;
  non-confirmed screen/wifi need their kinds + needs_human_verify; unknown window needs null
  evidence + event_window question + needs_human_verify; rate fields null unless
  estimated_from_rate; known cost needs local amount+currency; non-null coords need
  claim-bearing HTTP(S) evidence.geo; kinds 1:1 with questions).
- `city_page.py` / `bundle_assembler.py`: the store consumer reads venue fields positionally —
  `verification_question_kinds[i]` labels `verification_questions[i]` in the rendered question
  list (`_matrix_questions_html`), and `score_venues.py` turns MATERIAL kinds into lead reasons.
  Kinds were therefore never written crossed or mislabeled (see MTZ and WERK1 below).
- Paris published files (18/24 run-a-venue-deep-dive/1 records = Shape B): the authoritative
  bridge template. Dublin/London published files supplied the fused-question split ruling and
  the recording-question kind precedent.

## Method (Shape B, Paris precedent)

- Top level: the 34 Paris store keys, verbatim values except the documented corrections below.
- `evidence`: every raw-only key preserved verbatim in raw key order (`record`, `city`, `task`,
  `generated_at`, `generated_by`, `slug_rule_note`, `shared_provider_note`, `event_context`,
  `slug`, `category`, `venue_status`, `venue_status_note`, `address_note`, `address_verified_from`,
  `capacity_note`, `capacity_public_stated`, `capacity_chart_columns`/`spaces_covered`,
  `technical_facts`, `cost_evidence`, `booking_path`, `booking_url_note`,
  `eligibility_and_outside_hire`, `event_window`, `photos`, `food_drink_checks`, `transit`,
  `source_title_note`, `candidate_source`, `sources`, `access_issues`, `notes`); the raw `geo`
  dict is preserved verbatim as `evidence.geo_provenance`; then `evidence.geo` (the single
  recorded Nominatim geocode URL from each record's own `sources` list — exactly one per record,
  asserted), `evidence.geo_note` (Paris standard wording), and `evidence.originals` (only when a
  field was corrected — the raw value preserved verbatim; asserted equal to raw per field).
- Nothing invented: no field was filled from general knowledge; every correction is an enum
  landing or a null mandated by the validator, with the original preserved.
- Regression: the bridge script is deterministic — re-running it reproduced all 12 files
  byte-identically (sha256 checked before/after).

## Correction policies (with precedent)

1. **capacity**: `capacity_comfortable` null → 0 with basis `unknown` (WoMa/Paris precedent;
   score_venues treats 0 as unknown-capacity, never as a fact). Prose `capacity_basis`
   "theatre (…)" → `seated` (Paris precedent: theatre/seated prose → enum).
2. **catering_policy**: 7 records carried researcher prose outside the closed enum (courtyard
   restaurant + kitchen self-prep; package-included non-alcoholic; in-house partner; bookable
   beverage service; bookable catering; in-house chef; bookable packages). All describe an
   on-site/in-house catering route → `in_house_available` (the enum's value for in-house
   catering available; it carries no finer distinction). Originals preserved. The richer
   per-check statuses stay verbatim in `evidence.food_drink_checks`.
3. **recording_suitability**: SCCM "available_via_technology_partner" → `unknown`. The venue
   publishes recording/streaming as a MEDIATEC-arranged service, not as an assessment of
   self-run recording; the open question (self-run permission) is kept as a question. Original
   preserved; `evidence.technical_facts` keeps the partner-service fact.
4. **cost_rate_unit**: null → `unknown` where basis is unknown (bfv, tum); prose per-day rates
   → `day` (do-ht, do-atlas "person/day", mtz "full day", sccm "person per day", werk1
   "day (8h), net") per the Paris published_rate convention (every Paris per-day rate is `day`).
   Per-person bases are preserved in the originals.
5. **rate fields**: `hourly_rate_usd`, `estimated_hours`, `rate_estimate_note`,
   `hourly_rate_local`, `rate_currency` nulled wherever `cost_basis != estimated_from_rate`
   (validator rule; Paris precedent nulled the same fields on published_rate/unknown records —
   Dublin originals show the identical key set). Nulling loses no evidence: published amounts
   stay in `estimated_cost_usd`/`cost_local_*` and the prose in `evidence.originals`.
6. **event_window_evidence**: unknown status → null (validator anti-fabrication rule); 8 records
   carried prose strings, preserved in originals. st-erika (allows_to_5) keeps the claim dict
   trimmed to `{url,title,accessed_on,claim}` — the extra `capture` key moved to originals
   (Batignolles precedent).
7. **verification_question_kinds** — question texts were never touched; only kind slots:
   - `availability` → `event_window` where the paired question is the access-hours/window
     question and window status is unknown (11 records; Paris precedent: Morning Laffitte,
     Station F, Bowmann, Villette, WoMa).
   - `cost` → `cost_unknown` where cost is null with unknown basis (bfv q0, tum q1; Bowmann
     precedent — Joe's amendment 1: no price is OK, the venue stays in consideration with a
     confirm-cost question).
   - invalid `recording` kind → `other_material` on recording questions (skill mapping
     recording→other_material; London uses other_material on recording questions throughout;
     Dublin TOG likewise). Applies to do-ht q6, do-atlas q5, sccm q5, tum q6.
     JUDGMENT FLAG for reviewer: 6 Munich records label their recording question
     `booking_terms` (soft) in raw; those were left as-is (minimal intervention — valid kind,
     no validator requirement). The result is a mixed soft/material split across the city for
     the same question class; score_venues tiers material kinds as lead reasons, so the 5
     remapped venues carry a material recording gap. If the reviewer prefers city-wide
     consistency, the 6 `booking_terms` recording questions are the ones to revisit — that is a
     tiering decision, not a schema fix, so it was not made unilaterally.
   - invalid `recording` kind on WERK1 q6 — the paired question is a ROOM-ASSIGNMENT question
     → `room_assignment` (topic match; the raw label was a mislabel, not a recording question).
   - MTZ crossed kinds: q5 (a RECORDING question) carried `location`, q7 (the TRANSIT
     question) carried `room_assignment`. The consumer reads kinds positionally, so crossed
     kinds render wrong labels and put the material location flag on the wrong question.
     Fixed to the honest pairing: q5 → `other_material` (recording, per the city remap above),
     q7 → `location` (transit→location, skill + Paris Choose-and-Work precedent). MTZ keeps
     exactly one material kind, now on the question that is actually the location gap.
   - Every changed record preserves the original kinds array in `evidence.originals`.
8. **TUM fused question split** (the one structural change): TUM carries ONE verification
   question covering both AV/screen and Wi-Fi with a single `screen` kind slot, while
   screen_status and wifi_status are both unknown — the validator requires BOTH kinds. Per the
   skill's fused-question pitfall: no relabeling, no new question authored. The Dublin manager
   ruling of 2026-12-05 (Joe confirmed option 1) resolved the identical fact pattern: decompose
   into separate screen-kind and wifi-kind questions in the fused question's own clause order,
   using ONLY content already in the fused question, preserving the fused question and original
   kinds verbatim in `evidence.originals`, and recording the ruling in
   `evidence.originals.split_ruling_note`. Applied by analogy (identical fact pattern; the
   ruling text is quoted in that note). The fused lead-in "Screen/Wi-Fi (screen):" is kept
   verbatim on both halves. TUM goes 8 → 9 questions/kinds: […, screen, wifi, …].
   JUDGMENT FLAG for reviewer: the ruling was a Dublin-specific manager decision; this card
   applies it by analogy rather than blocking — veto here reverts TUM to a blocked record.

## Closed / pre-opening venues

- Closed venues rule: kept. Among the 12 deep-dived venues, 11 are `open` and 1 is
  `pre_opening` — **St. Erika (St. Oberholz)**, kept with its pre-opening state recorded
  honestly in `evidence.venue_status`/`venue_status_note` (pages describe the location as
  "taking shape"; capacity unknown → 0/unknown; café planned spring 2027 → the catering
  question stays open).
- The truly closed/defunct Munich venues (Bürgerbräukeller — demolished; MMA — closed 2019)
  were dispositioned during discovery (candidates.json dispositions) and never entered
  `venues/`; there was nothing to bridge and nothing was dropped by this card.

## Per-record log

Format: corrections applied → declared gaps (verification questions are the declared gaps;
all 12 records keep `needs_human_verify: true`).

- **bfv-event-arena-brienner-gärten** (6 corrections): catering prose → in_house_available;
  cost_rate_unit null → unknown; rate_estimate_note nulled; window evidence prose → null;
  kinds q0 cost→cost_unknown, q1 availability→event_window.
  Declared gaps (8 questions): hire cost/quote; access hours + Saturday possibility; room
  format for 50-125; terrace size 190 vs 192 m² discrepancy + December weather; catering
  route (Cotidiano vs Convivio naming); transit lines/walking times; TV setup + recording
  permission; booking terms/lead time. Capture gaps: brochure pages 4/6 image-only (no OCR in
  lane); Google Maps embed not statically citable → Nominatim geocode recorded instead.
- **design-offices-highlight-towers** (7): capacity_basis theatre prose → seated; catering →
  in_house_available; cost_rate_unit person/day prose → day; rate_estimate_note nulled; window
  evidence prose → null; kinds q0→event_window, q6 recording→other_material.
  Declared gaps (8): Saturday bookability; main-room choice + quote; 19th-floor space
  discrepancy (EN vs DE/floor plans); room assignment; alcohol policy (licence question);
  transit (no station named); recording permission; cancellation tiers.
- **design-offices-münchen-atlas** (7): same shape as Highlight Towers (kinds q0→event_window,
  q5 recording→other_material). Shared-provider note preserved in evidence (provider-level
  facts recorded in both records).
  Declared gaps (7): Saturday bookability; quote/main room; room assignment; alcohol; transit
  (Ostbahnhof proximity only); recording; cancellation tiers.
- **house-of-communication-serviceplan-überlab** (3): catering → in_house_available; window
  evidence prose → null; kinds q1→event_window.
  Declared gaps (9): quote for Worklab 1/Creator Space; full-day + Saturday access; room tech
  support; Wi-Fi capacity for 50-125 devices; catering/alcohol policy; transit (two-column
  expose reconstruction); recording permission; breakout rooms; capacity discrepancy
  (425 vs 420 qm; "bis zu 1.300 Gästen" scope). Capture gaps: booking page is a contact-form
  shell; expose PDFs fragment in the text layer.
- **impact-hub-munich** (1): kinds q0→event_window only — the cleanest record; everything else
  already schema-conform.
  Declared gaps (8): Saturday full-day hosting (hours cover Mon–Fri only); quote; Beamer/screen
  inclusion; event Wi-Fi; catering/alcohol policy; transit (no station published); recording
  permission; breakout rooms. Note in evidence: Sprintcenter capacity discrepancy (15-35 vs
  the detail card) recorded, not resolved.
- **mtz-munich-technology-center** (9): catering → in_house_available; cost_rate_unit prose →
  day; estimated_hours/rate_estimate_note/rate_currency nulled; window evidence prose → null;
  kinds q1→event_window, q5 location→other_material (recording question), q7
  room_assignment→location (transit question — crossed-kind fix).
  Declared gaps (8): extern full-day rate confirmation (800 EUR net published); bookable day
  window for external organisers; screen; Wi-Fi capacity; catering/alcohol; recording;
  breakout rooms; transit line types. Capture gaps: both terms PDFs 404 (wayback copies used
  where captured); one room photo 404 (verified, excluded).
- **munich-urban-colab** (1): kinds q0→event_window only.
  Declared gaps (5): Saturday non-member admission 09:00-17:00 (FAQ weekend contradiction);
  quote; room/layout assignment; recording (livestream published as a use case, FAQ requires
  advance notice); alcohol + outside catering. Note in evidence: discovery capture carries the
  full 10-space capacity table (candidates listed five figures).
- **science-congress-center-munich-sccm** (8): catering → in_house_available;
  recording_suitability partner prose → unknown; cost_rate_unit prose → day;
  estimated_hours/rate_estimate_note nulled; window evidence prose → null;
  kinds q1→event_window, q5 recording→other_material.
  Declared gaps (8): quote (package rates only, per-person assumption); access hours +
  Saturday; room combination for 50-125; catering deliveries/alcohol (venue serves alcohol as
  a published service — licence question open); transit walking times; self-run recording vs
  MEDIATEC services; screen inclusion per room; enquiry route/lead time.
- **st-erika-st-oberholz** (2): capacity null → 0 (basis unknown); window evidence trimmed to
  4 keys (capture key → originals). Pre-opening venue KEPT. Window allows_to_5 on the
  published "24/7 open" statement.
  Declared gaps (7): opening/bookability at the event date (venue "taking shape"); which space
  + capacity; quote (no Munich rate published; USD 5,000 check); screens; catering (café
  planned spring 2027) + alcohol; transit ("close to the main train station" only); recording.
- **the-byro** (2): catering → in_house_available; kinds q1→event_window.
  Declared gaps (9): quote; full-day + Saturday access; projector/AV inclusion; Plaza Wi-Fi;
  catering/alcohol; transit (no station published); recording; breakout rooms; internal
  discrepancy (Plaza 250 vs 200 sqm; Tresor 10-15 vs 10-13).
- **tum-main-campus-stammgelände-foyers-and-lecture-halls** (4 + split): cost_rate_unit null →
  unknown; rate_estimate_note nulled; window evidence prose → null; fused Screen/Wi-Fi
  question split per the Dublin ruling (see policy 8); kinds q1 cost→cost_unknown,
  q2→event_window, q6 recording→other_material. booking_url null kept (no public web form —
  email Raumantrag route; booking_url_note preserved in evidence).
  Declared gaps (9 questions): eligibility for an outside community event; Nutzungsentgeld
  quote (fee exists, amount unpublished); access hours + Saturday; which spaces fit 50-125;
  screen equipment; guest Wi-Fi; catering/kitchen + alcohol (Artikel 19 LStVG route);
  recording; per-space walking times. Capture gaps: mediaTUM anti-bot wall; Confluence page
  renders campus sections client-side.
- **werk1-werksviertel-mitte** (10): catering → in_house_available; cost_rate_unit prose →
  day; all five rate fields nulled (hourly_rate_usd 540.05 / estimated_hours 8 /
  rate_estimate_note / hourly_rate_local 500 EUR / rate_currency EUR — published 4000 EUR
  base stays in cost_local_* and the estimate prose in originals); window evidence prose →
  null; kinds q0→event_window, q6 recording→room_assignment (mislabel on a room question).
  Declared gaps (8): Saturday exception to the Mon-Fri booking window; quote (4000 EUR net
  base + VAT + fees); AV inclusion; catering deliveries/alcohol (beer & wine optional
  service); transit detail; recording; Schlosserpassage/Café + Rooftop Terrace alongside the
  Event Space; December/January rooftop usability.

## Run A completeness assessment (report only — no work done)

### candidates.json — discovery record, complete as a discovery artifact
- Schema `coe-events-discovery/1`, phase run-a-discovery-sweep, task t_d290da62,
  generated 2026-12-05. 28 candidates (coworking/tech hubs 9, university 1, conference 6,
  historic 4, museums/galleries 3, makerspaces 5), each with source_url, capture, fit_reason,
  capacity_published (null where not published — none inferred), accessed_on.
- 11 dispositions cover the dead ends: platform registry (no active coverage), Bürgerbräukeller
  (demolished), MMA (closed 2019), LMU + Vorhoelzer Forum (DNS-unreachable), The Spectrum
  (Anubis anti-bot), eventlocations.com (403), scc-munich.com home (404 → working page used),
  archive-snapshot provenance (Konferenzzentrum München 503 → Wayback), event-platform lane
  (corroboration only), Hofbräuhaus booking route (listing cannot be enquired through).
- 12 of the 28 advanced to deep-dive (`venues/`); the remaining 16 have captures in
  `captures/discovery/` (41 files) but no explicit per-candidate disposition line — the sweep
  notes cover the large-venue formats (Eventim directory extras: Feierwerk, Philharmonie im
  Gasteig, Technikum STROM, Schlachthof, Allianz Arena — outside the 50-125 format). Provenance
  observation for the audit card only: store-build consumes venues/ + communities + calendar,
  not candidates.json, so this is not a blocker.
- Event context matches the standing profile (Decentralized AI Day, 50-125, Saturday
  preferred, USD 5,000 soft, 2027).

### communities.json — complete and schema-valid; store-build ready
- 17 entries; passes `validate_schema.py local_community` (exit 0, fresh run).
- Activity: 11 active, 4 intermittent, 2 dormant (dormant = W3MUC, RLadies+ — historical
  context, never presented as fresh). Cohost-open: 4. All entries carry source_url (own
  platform pages, not directories), needs_human_verify true, verification questions, and
  observed_facts/inference evidence. Focus tags within the closed taxonomy.
- Paris precedent: `communities.json` → `communities.raw.json` was structurally identical
  (same parsed JSON; 1-byte difference = trailing newline), so the Munich community bridge for
  store-build is a copy-and-validate, not a transformation.

### calendar_conflicts.json — complete and schema-valid
- 7 entries (5 related + 2 major_other); passes `validate_schema.py calendar_conflict`
  (exit 0, fresh run). Paris carried 10 (5+5); Munich's set is smaller but v2.7-conformant:
  MSC 2027 + Oktoberfest as major_other (sev none, logistics framing), NAICE 27, DATA
  festival, MunichTech EXPO, betterCode Agentic AI Summit, MLcon as related.
- Capture trail documented: `captures/calendar/INDEX.md` + `fetch_status.txt` (every fetch with
  HTTP status; 403s kept for the audit trail; naice.events byte-identical to the official page,
  sha256 recorded).
- School-holiday pass recorded in `captures/calendar/school_holiday_research.json`: Bavaria
  sets statewide Ferienordnung (host authority DE-BY known, no separate Munich city calendar);
  4 school-holiday records + 5 adjacent events; 2 declared unknowns (school-free Saturdays
  left to schools; no amendment check on the 2022 Ferienordnung edition). `registry_writes`:
  none — collecting the registry Bavaria (DE-BY) scope is explicitly "a separate later card".

### Store-build prerequisites noted (not this card's scope)
- Registry stub: `munich-de` exists in plan-event `references/cities.json` (wave-1 stub done);
  `research/published-cities.json` does not carry Munich yet (expected — not published).
- The six-layer holiday set needs the Bavaria (DE-BY) school scope — per the calendar INDEX and
  memory bank, that registry collection is a separate later card; the school-holiday research
  evidence for it is already captured.
- `venues-bridged/` (this card) + a communities.raw.json copy + calendar_conflicts.json are the
  venue/community/calendar inputs the store-build card needs. Photos are a separate lane
  (untouched here, per the card).

## Deliverable hashes (sha256, bytes)

- bfv-event-arena-brienner-gärten.json — 5fb6f1c636e1dff0cd0123508883b6d645b74b377902726b85e577fcb9e89df4 — 47,073 B
- design-offices-highlight-towers.json — 0e80486c17329b1735bc298991bd15eb2882233ff317a2c0d050dde9e9f30908 — 49,630 B
- design-offices-münchen-atlas.json — b08752d1dc957ad17e060bd3d590da1a5ed2ad4a21f764df1d66b123b30b731d — 50,024 B
- house-of-communication-serviceplan-überlab.json — 36f51e57403ff967b24ba519a246644a2ae279cd6320bea484d8a887366ff20c — 64,432 B
- impact-hub-munich.json — d66b18acc6e9c00bb28dddc0d57026ec979701f70db51ba22835632a451a5dfc — 32,035 B
- mtz-munich-technology-center.json — 1ea38794fb5cf8a5e3c4390edb96648f918dd2da4862335bd624a330899d4abb — 46,216 B
- munich-urban-colab.json — 6d3668e6ac4206bc43f38668fbb95eb366420ebf912f493abd199734ce1b5def — 42,060 B
- science-congress-center-munich-sccm.json — 29c696498063f477902ecaa3919ae82b1e01547e17dae2d814e5b221ab898f2e — 63,755 B
- st-erika-st-oberholz.json — 727bb169e50a95d7fc9c521fb58ed502df7ac9ce155bc57851bb35001b85f46e — 32,543 B
- the-byro.json — 05fbb58ee19b6f8626355660deb2b99fb2761418477f2071ee1efd73aa34e1f0 — 34,877 B
- tum-main-campus-stammgelände-foyers-and-lecture-halls.json — 91c8ebcf9663e8ae7bb12979200bcc35c5bdbd4b1d359585a5df3d641bb02eed — 44,245 B
- werk1-werksviertel-mitte.json — 2fe40ee0c34ea90fe94a72c707efc22f6249ee08d6af0b449788e182868b6e9f — 48,141 B

## Independent verification (post-write script, 0 errors)

Per file: top-level key order == Paris template; no script-owned fields; every raw key present
at top level or in evidence; every `originals` value byte-equal to the raw value; every
top-level change covered by an originals entry; kinds/questions parallel and inside the closed
enum; format round-trip (indent=1, ensure_ascii=False, trailing newline); every `captures/...`
path referenced in evidence exists on disk; lat/lon paired with HTTP(S) evidence.geo;
city_slug munich-de. TUM split specifics (9/9 questions/kinds, screen+wifi at positions 4/5,
fused question + ruling note preserved, no split word outside the fused question) and
st-erika (capacity 0/unknown, 4-key window evidence, verbatim originals) checked separately.