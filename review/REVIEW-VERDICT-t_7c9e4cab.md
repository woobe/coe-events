# REVIEW VERDICT — t_7c9e4cab BLR-RELEASE-PREP

- Verdict: APPROVED
- Review round: 1 (no prior changes_requested attempts) — artifact lens + full independent re-execution
- Reviewer session: local-5151270482bdebf15e20b01b39e21ccbb18b52dc13ac3b1cdaadb79109031b5f (run 1381), 2026-12-10 UTC
- Scope: Bengaluru only; landing of the APPROVED candidate from t_db34581f (verdict 1176); no commit/push/publish.

## Independent checks (all re-run by the reviewer; none taken from the handoff)

Preconditions:
1. Branch `main`; HEAD == origin/main == `9f55c9f1e0b4dc5d59b7133651661cb810efb42e` (Mexico City landed) — PASS.
2. `mexico-city-mx` pins in the working manifest: store `d879c9edfe5d28f84269be551257b32b02b71648cf59c6f4704781bec3758c56`, page `6653eda6a26d20a63e7fb298e49539936428d37c19a55bf69ece0a24e7e1e506` — exact match to required values — PASS.
3. Bengaluru pre-landing pins at git HEAD: store `99dfd444…ee0527`, page `f0327114…e74e4d8`; sidecar `df129231…2fc2f0` (file mtime 2026-12-09 08:54) — PASS.

Byte-exact landing:
4. `research/bengaluru/city/city.json` sha256 `bce13ca946da57080c690e86bc01bbb6158aacae8a5111beed692e05efa7197f`; `cmp` identical to the candidate attachment, which still hashes to the SHA recorded at approval (source artifact unchanged since t_db34581f) — PASS.
5. `summary/bengaluru-summary.html` sha256 `525afb34f9af2ee62d27fdd4869f07fc4c82b65d63f599e44d8964b6ea05bb25`; `cmp` identical to render-candidate-1.html — PASS.
6. Backup `summary/previous/bengaluru-summary-20261210T1520Z.html` sha256 `f0327114…e74e4d8` == old page pin == git HEAD blob of the page; untracked (`??`) — PASS.
7. `removed_ids.txt` (sha `227b23d3…f7239`) stayed out of the repo (find: no match under the tree) — PASS.

Manifest repin:
8. `git diff research/published-cities.json` = exactly 2 insertions / 2 deletions; formatting preserved.
9. Deep JSON compare HEAD vs working over all 52 entries: exactly 2 field diffs, both on `cities[49]` (bengaluru-in) `store_sha256` + `page_sha256`; every other entry equal; `status`, `store_path`, `summary_href` intact; Mexico City pins untouched — PASS.

Gates (re-run from project root):
10. `python3 ~/.hermes/skills/plan-event/scripts/city_index.py`: exit 0; index.html `46cb262a…ec4f91` and previous-research.html `5a4a7545…03ca23860` byte-identical before and after the render — index diff scope: none — PASS.
11. `python3 ~/.hermes/skills/plan-event/scripts/city_index.py --check`: exit 0 — "city_index: ok — every input agrees and both pages are current" — PASS.
12. `/home/joe/repo_dev/hermes-skills/.venv/bin/python ~/.hermes/skills/plan-event/tests/calendar_label_gate.py --city bengaluru`: exit 0 — G1–G6 GREEN, key parity store=83 page=83 missing=0 extra=0, labels expected=92 painted=92 red=0, spans=83 views=22, page sha `525afb34…` — matches handoff claims exactly — PASS.
13. `python3 ~/.hermes/skills/plan-event/scripts/city_store.py --check research/bengaluru/city/city.json`: exit 0 — "OK: schema city-store/1, 30 venues" — PASS.

Store integrity (HEAD store vs landed store, deep compare):
14. Events 104 -> 64; removed = 40, added = 0; removed key set exactly equals removed_ids.txt (both directions empty); all 64 retained events deep-equal; internal `event_id` consistent with keys — PASS.
15. Every top-level field except `events` deep-equal (diff count 0): holidays 363, coverage 93, declared_gaps 21, venues 30, communities 17, sources_consulted 84, photos 0, holiday_registry unchanged, `updated_at` `2026-12-09T08:30:00Z` unchanged — holiday/gap disclosures intact — PASS.
16. Sidecar `research/bengaluru/city/holiday-supplement.json` byte-identical (`df129231…`) and unstaged — PASS.

Scope and prohibitions:
17. Tracked changed set == declared edit set exactly: the 3 release files + pre-existing `memory_archive.md` (346 insertions, mtime 13:21, already documented dirty in the bank at 13:37). No extra paths — PASS.
18. Nothing staged (`git diff --cached` empty); HEAD == origin/main (no commit/push); no `.hermes-commit-approved` / `.hermes-push-approved` sentinels; run-window file-touch scan shows only the 3 release files, the backup, the two index outputs, and memory_bank.md — PASS.
19. `calendar-reference-state.json` untouched (mtime 12:50:10, pre-run); other cities and untracked data untouched — PASS.

## Bounded caveats (non-blocking)
- `memory_bank.md` mtime 15:20:46 falls inside the implementer run window, but its content carries no landing update (header still 13:37 UTC; queue line reads manager-owned "BLR prep t_7c9e4cab running"), consistent with the bank's manager-owns rule and the handoff claim that the bank update was left to the manager.
- "No curl of live pages" is not verifiable from the tree; no publish artifacts or sentinels exist and the landed hashes match the approved candidate, so the no-publish claim stands on the available evidence.
- Small volume `/` at 84% (20G free) — within the bank's documented 19–22 GB settle band; recheck at the next card boundary.

## Residual risk
- The landed store/page are uncommitted by design (manager commits on publish). Manifest pins match the landed bytes, so the publish verification will be clean as long as no further edits land before the manager's commit.
- The index render embeds no per-city SHA (events-only change left both index outputs byte-identical); a future store change without re-render would desynchronize the index — the `city_index.py --check` gate catches that class.

Verdict: APPROVED. Ready for the manager to commit/publish per the serial release lane (next held cards: BUD t_c76cbae5, ADH t_041abffe).