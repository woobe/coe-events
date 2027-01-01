# REVIEW VERDICT — t_5f9dd756 DXB-RELEASE-PREP

Round 1, artifact lens + full independent re-execution. Reviewer: reviewer profile.
Verdict: **APPROVE**.

## Scope

Land the approved Dubai relevance candidate (from APPROVED card t_29f5e7d9, verdict 1187)
after the manager hold cleared (BLR/BUD/ADH all published live), repin dubai-ae only,
run the gates, keep the tree dirty for the manager's publish lane.

## Preconditions (verified before judging the landing)

- Branch: `main` ✓
- HEAD: `bf4c7b26f77f43b92d09cbc4ce51ff06df14fb1f` — the Abu Dhabi publish commit named in
  the manager unblock comment; 0 ahead / 0 behind `origin/main` (no push by this card) ✓
- `abu-dhabi-ae` manifest pins: store `c8b9a381…9794c` / page `2aacbc50…824d1337e` — exact
  match to the task's stated values (third city in the serial queue done) ✓
- Dubai old pins at HEAD: store `7c6d681a…592b`, page `d986271a…7afc` — exact match ✓
- Candidate attachments present with stated SHAs: store `6fb9c2a0…8117`, page `75be5237…af51`,
  `removed_ids_sorted.txt` `dcb41224…43` ✓

## Landing verification (all recomputed independently)

- Landed store `research/dubai/city/city.json` sha256 = `6fb9c2a0251fe792076a9fdf237692a0ac92b5a1070dc02579ed4af01ace8117`
  — byte-exact to the approved candidate ✓
- Landed page `summary/dubai-summary.html` sha256 = `75be5237c42d5b1f338fc66d48a8ac74bd0043cfa5ddd2c4ef27aafdca38af51`
  — byte-exact to the approved candidate ✓
- Sidecar `research/dubai/city/holiday-supplement.json` sha256 = `adc2120e…200f` — unchanged,
  untracked ✓
- Backup `summary/previous/dubai-summary-20261210T161220Z.html` sha256 = `d986271a…7afc`
  — equals the old page pin, byte-identical to the HEAD pre-image, untracked ✓
- Backup mtime 16:12:20 precedes overwrite mtime 16:12:22 ✓
- Manifest diff vs HEAD: exactly 2 lines — `dubai-ae` `store_sha256` + `page_sha256` only ✓
- Manifest: 571 lines before and after (formatting preserved); `cities` length 52 unchanged;
  `mexico-city-mx`, `bengaluru-in`, `budapest`, `abu-dhabi-ae` pins identical to HEAD ✓
- Non-event store sections: `jq -S del(.events)` diff HEAD vs landed empty ✓
- Schema: `city-store/1`, 24 venues (city_store gate agrees) ✓

## Gates (re-run independently, not just trusted from the handoff)

1. `python3 -B plan-event/scripts/city_index.py` → exit 0, wrote both hub pages ✓
2. `python3 -B plan-event/scripts/city_index.py --check` → exit 0,
   "city_index: ok — every input agrees and both pages are current" ✓
3. `python3 -B …/city_store.py --check research/dubai/city/city.json` → exit 0,
   "OK: research/dubai/city/city.json (schema city-store/1, 24 venues)" ✓
4. `.venv/bin/python plan-event/tests/calendar_label_gate.py --city dubai` → exit 0,
   `sha=75be5237…` matches the landed page (gate audited the real artifact),
   key_parity store=25 page=25 missing=0 extra=0, G1–G6 GREEN,
   gaps disclosed: hidden lane office-only closures; no recorded span 2027-06/07/08/11 ✓

Index diff scope: none — hub pages byte-identical to HEAD (`index.html` `46cb262a…`,
`previous-research.html` `5a4a7545…`), and idempotent across my re-run (hashes unchanged).

Reproduced the implementer's tooling note: `--city dubai-ae` misresolves to
`summary/dubai-ae-summary.html` (BLOCKER path error); `--city dubai` resolves via the
manifest `summary_href`. Known quirk, not a defect of this card.

## Event set and records

- HEAD store 24 event keys → landed 19; removed 5; added 0 ✓
- Removed ids equal `removed_ids_sorted.txt` exactly (sorted diff empty) ✓
- `removed_ids_sorted.txt` NOT copied into the repo (find count 0) ✓
- KEEP trio retained with full records:
  - `dubai-ev-01881278296e` Forex Expo Dubai 2027 ✓
  - `dubai-ev-817cf95c8ff7` SuperReturn Middle East 2027 ✓
  - `dubai-ev-cb52ef0aa1fa` CoinFerenceX Dubai 2027 ✓
- MEBIS `dubai-ev-414f8501f021` retained: `needs_human_verify: true`,
  1 verification question ("Confirm the venue hall and 2027 agenda nearer the edition."),
  full evidence block intact ✓
- Page content: 19/19 retained names present (grep -cF ≥ 1 each); 5/5 removed names absent
  (count 0, no gap-provenance remnants) ✓
- Holiday/gap disclosures intact on the page (office-only closure text, gap-kind entries) ✓

## Hygiene

- Nothing staged (`git diff --cached` empty) ✓
- No commit/push/publish/live-curl by this card (HEAD unchanged, 0/0 vs origin) ✓
- No sentinels (`.hermes-commit-approved` / `.hermes-push-approved` absent; 0 sentinel files) ✓
- `research/calendar-reference-state.json` untouched (mtime 12:50, pre-landing) ✓
- `memory_bank.md` untouched (mtime 16:02, pre-landing; card forbids memory edits) ✓
- Tracked modified: `memory_archive.md` (pre-existing M, untouched) + the 3 in-scope Dubai
  files only — no non-Dubai tracked change ✓
- Untracked data: 83 entries = pre-existing set + the new backup; none touched ✓
- Disk: 20G free on `/` at boundary ✓

## Verdict

APPROVE. All acceptance criteria are satisfied with independently recomputed evidence.
The tree is correctly left dirty and unstaged for the manager's publish lane.

## Residual risk (non-blocking)

- Label-gate `--city` flag: use `dubai`, not `dubai-ae` (path misresolution quirk).
- The page's gap text references `dubai-ev-0b2c84c39aaf`, an id from an earlier pruning
  wave (not in the HEAD store) — informational provenance only, part of the approved
  candidate reviewed at t_29f5e7d9.
- Publishing remains the manager's serial lane; this card intentionally does not commit.