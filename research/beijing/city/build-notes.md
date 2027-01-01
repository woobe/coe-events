# Beijing store build — what was run

Build date 2026-12-24. Research bundle `research/beijing/2027` (24 venue records,
0 closed; 0 eligible / 21 shortlist_ready / 3 lead; 4 communities; 0 dated 2027
events with 5 exclusions; shortlist md5 `dbecd05fbf75004eb1d656e4b8c6047a`),
city slug `beijing-cn`. No git, no commit, no push, no `memory_bank.md` edit;
the manager publishes.

## Pipeline (reproducible)

1. `build/prepare_reviewed_inputs.py` → `build/reviewed-inputs.build.json`
   (Munich-style precision step). Sourced venues get `building` precision from
   their saved Nominatim capture verbatim; unsourced venues get `area` precision
   from the record's own rounded lat/lon. `holiday_registry` prose moves to
   `notes`; only `host_jurisdiction_id` (`CN:beijing`) stays. `event_context`
   moves to `notes`; the paired brief is built from `city_input.json`.
   `declared_gaps` become `{kind, text, verified_at}`; `local_requirements` are
   three dated claims (language, alcohol, food) built from captured sources.
   Approved file never edited.

2. `research_to_city_run.py --bundle build/bundle-staging --registry
   references/editions/school_holidays-c0db3d96.json --updated-at
   2026-12-24T18:00:00Z --run-id run-20261224-beijing-cn-b1`
   → 24 venues, 0 events, 4 communities, 29 sources. The staging copy converts
   the bundle's holiday-conflict list to an empty event list (0 dated events)
   and `name` → `group_name` for communities; the approved bundle is untouched.
   Converter re-run produces a byte-identical `seed.json` (sha256
   `92f5a9eb910e3e3df2262dbdba174eb639fdda2e3ecc68047d498b2e30a684e3`).

3. `city_store.py --merge-run build/city-run.json --store build/seed.json --out
   city.json --registry references/editions/school_holidays-c0db3d96.json`
   → 24 venues, loss check clean, `noop=false`.

4. `prune_holidays.py` — keeps the 32 comparison ids plus `CN` and `CN:beijing`:
   **34 scopes / 359 rows / 92 coverage** (344 base rows + 13 `CN` + 2
   `CN:beijing`; 88 base coverage + 2 `CN` + 2 `CN:beijing`). The five
   `substitute_workday` rows (31 Jan, 14 Feb, 8 May, 26 Sep, 9 Oct) never
   paint as holidays. `CN:beijing` school rows: winter break 18 Jan–21 Feb
   2027 (寒假) and summer break 6 Jul–31 Aug 2027 (暑假), compulsory-education
   stage only (京教办〔2026〕4号); 2027/28 year pending (BJ-COV-02).

## Gates

- `city_store.py --check research/beijing/city/city.json`: **OK** (city-store/1,
  24 venues).
- `prune_holidays.py --check`: all counts OK (359/359, 92/92, 34 ids).
- `school_completeness.py`: **PASS** for `CN:beijing` (shape `cn-beijing`,
  2 expected / 2 present / 0 gaps).
- `holiday_gloss_lint.py`: **PASS**, 15 non-Latin labels all glossed.
- `calendar_label_gate.py`: **0 red** — `labels: expected=26 painted=26 red=0
  forms={'pair': 26}`, key parity store=9 page=9.
- `city_page.py`: `summary/beijing-summary.html` (1,496,821 bytes).
- Manifest: `beijing-cn` appended as `planned` (74th entry) with both digests
  repinned (store `daf51ffe…`, page `a65abeff…`). No other entry touched;
  `index.html` not rebuilt (manager's publish step).

## Closed venues

`research/beijing/2027/venues.closed.json` is `[]`. No Beijing venue was
evidenced as closed on an operator page; all 24 records carry `lifecycle: open`.
