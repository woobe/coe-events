# REVIEW VERDICT — t_c76cbae5 BUD-RELEASE-PREP: land approved candidate and repin one city

**Verdict: APPROVED** (round 1 — artifact lens, then full independent re-execution)
Reviewer profile: reviewer; run 1385; 2026-12-10 UTC.
Source card: t_66c19ad9 (BUD-RELEVANCE-FIX, approved run 1374). Manager hold released after
Bengaluru t_7c9e4cab approved and published live (commit c0e231e verified ancestor of HEAD;
re-trigger commit 734d0b3e8e2fe41ba982509a672ecb43495d3f73).

## Preconditions (verified at HEAD 734d0b3)
- branch = main — PASS
- bengaluru-in store_sha256 bce13ca946da57080c690e86bc01bbb6158aacae8a5111beed692e05efa7197f /
  page_sha256 525afb34f9af2ee62d27fdd4869f07fc4c82b65d63f599e44d8964b6ea05bb25 — PASS
- Budapest HEAD store d609d9b05a826cd7b9fa61adc5044fd377bec5b7162df7e834ec5a249e2051e0,
  page d95163aa701b1b227c01803c25574a0f7d1e929bc10b15e3f311080989d2bf96,
  sidecar c0a218cfa70cb66600eeb3399610882c5becb2607196c73749e565adb5a66317 — PASS

## Approved source artifacts (attachment dir t_66c19ad9)
- budapest-city-candidate.json sha256 279ad3f51fdcbe350b49f5d13d4d42d250c13ab3210892f2f15b8eaee41f3511 — PASS
- budapest-summary-candidate-1.html sha256 0329f6ba8fb01231e0d6a36af013a8aaf2d1e75e923bfdc38970db7ceb30dae3 — PASS
- effective_10_remove_ids_sorted.txt sha256 6ff94708c3a636932f6be5c5d4a6c762d546e3f6fe506c367eaa5a70d1b73a85 — PASS;
  confirmed NOT copied into the repo (find over repo: no match)

## Landing verification (independent, reviewer-computed)
1. Store byte-exact: research/budapest/city/city.json sha256 = 279ad3f5… equals candidate — PASS
2. Page byte-exact: summary/budapest-summary.html sha256 = 0329f6ba… equals candidate — PASS
3. Backup: summary/previous/budapest-summary-20261210T154745Z.html sha256 = d95163aa… = old page pin
   AND equals HEAD pre-image page — PASS; untracked (?? in git status) — PASS;
   mtime 15:47:46Z precedes the 15:47:48Z overwrite — PASS (correct order)
4. Manifest: git diff HEAD research/published-cities.json = single hunk, exactly 2 changed lines:
   budapest store_sha256 d609d9b0…→279ad3f5…, page_sha256 d95163aa…→0329f6ba… — PASS.
   All other 51 entries byte-preserved, incl. mexico-city-mx (d879c9ed…/6653eda6…) and
   bengaluru-in (bce13ca9…/525afb34…). Total entries 52. — PASS

## Gates (reviewer re-executed; all exit 0)
- `python3 -B plan-event/scripts/city_index.py` (render): exit 0; index.html sha 46cb262a… and
  previous-research.html sha 5a4a7545… byte-identical pre/post re-run and vs HEAD.
  Index diff scope: NONE — PASS (matches handoff claim)
- `python3 -B plan-event/scripts/city_index.py --check`: exit 0 —
  "city_index: ok — every input agrees and both pages are current" — PASS
- `python3 -B plan-event/scripts/city_store.py --check research/budapest/city/city.json`: exit 0 —
  "OK: research/budapest/city/city.json (schema city-store/1, 31 venues)" — PASS
- `hermes-skills/.venv/bin/python plan-event/tests/calendar_label_gate.py --city budapest`: exit 0 —
  CITY Budapest sha=0329f6ba… (matches landed page), spans=19 views=22,
  key_parity store=19 page=19 missing=0 extra=0,
  G1–G6 all GREEN, labels expected=34 painted=34 red=0,
  data gaps disclosed ("hidden lane: office-only closures …; no recorded span in 2027-02") — PASS

## Content checks
- Events: HEAD store 14 → landed store 4. Removed set == the 10 reference IDs exactly;
  added set empty — PASS. Retained: budapest-ev-050fa1458167, -45e2817688ca, -aa0bfb05b462, -b8bf2988e44e.
- Removed event names absent from rendered page except "Magyar Marketing Fesztivál 2027", which appears
  ONCE on the landed page inside the declared-gap provenance text (gap-kind "events"), byte-identical to
  HEAD's declared_gaps — historical research record as approved on t_66c19ad9, not a rendered calendar
  event (HEAD page: 10 occurrences incl. calendar bar hungary-17; landed page: zero calendar occurrences) — PASS
- All 4 retained event names present on the landed page — PASS
- Section diff HEAD vs landed store: ONLY `events` differs; city_registry, communities, coverage,
  holidays (351), venues (31), photos (31), declared_gaps (11), pending_event_matches ({}),
  sources_consulted (143), updated_at (2026-12-01T09:42:39Z), runs, schema_version — all identical — PASS
- Holiday/gap disclosures intact: 351 holidays identical; 11 declared_gaps identical; gap text rendered
  on page (92 "gap" mentions incl. community held-event gap disclosure) — PASS

## Scope and hygiene
- Tracked changes vs HEAD: exactly research/budapest/city/city.json, research/published-cities.json,
  summary/budapest-summary.html, plus pre-existing memory_archive.md (M, mtime 13:21:30Z, predates the
  card run) — PASS (no non-Budapest tracked change from this card)
- Footprint scan (files newer than 15:46Z): the 3 landed files + the backup + the reviewer's own
  byte-identical gate re-render. Nothing else touched — PASS
- Nothing staged (git diff --cached empty) — PASS
- No commit/push/publish: HEAD unchanged at 734d0b3 (manager's Bengaluru re-trigger) — PASS
- No sentinels: .hermes-commit-approved / .hermes-push-approved absent — PASS
- research/calendar-reference-state.json untouched (mtime 12:50:10Z) — PASS
- memory_bank.md untouched by this card (mtime 15:20:46Z, before run start 15:47:10Z) — PASS
- df / at card boundary: 20G free (within the known 19–22 GB envelope; cleanup script runs at publish,
  manager lane) — noted

## Residual risk (bounded, non-blocking)
- The live GitHub Pages site still serves the OLD Budapest page until the manager commits/pushes/publishes
  this prep — by design; this card is landing-prep only.
- Hub pages do not embed the repinned digests, so index.html/previous-research.html stay unchanged;
  --check confirms consistency anyway.
- The Magyar Marketing Fesztivál gap-provenance sentence remains by design; rewriting history text would
  be a new relevance card, not this one.

**All acceptance criteria satisfied with independent evidence. APPROVE; return to the manager publish lane.**