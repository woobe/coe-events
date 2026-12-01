# Lisbon holiday rebuild — 2026-12-01

Card `t_fc89be35`. Scopes: `PT` (national public and public-school layers),
`PT:lisbon` (the city's municipal day). Window `2027-01-01..2028-01-07`.
Work root `~/repo_dev/coe-events` + the installed skill `~/.hermes/skills/plan-event`.

## 1. Sources captured (official only)

All files in `research/lisbon/city/captures/pt-2027/`.

- `dr-8368-2024.pdf` (107,397 b, sha256 f4b7b76b…232a0c) and its text extract
  `dr-8368-2024.txt` (sha256 cec8f5aa…569c4b) — **Despacho n.º 8368/2024**,
  Diário da República 2.ª série n.º 143, 2024-07-25, Gabinete do Ministro da
  Educação, Ciência e Inovação. PDF fetched from
  `files.diariodarepublica.pt`. Anexo I (term start/end) and Anexo II
  (interrupções) read in full, both school years.
- `dr-10430-2026.pdf` (111,162 b, sha256 0678d69d…b8870) — **Despacho
  n.º 10430/2026** (2.ª alteração), read to confirm it moves only the 2026-27
  secondary start (21 September 2026) and leaves every 2027 and 2027/28 date
  unchanged. Despacho n.º 9989/2025 likewise changed only the 2025-26 Christmas
  break.
- `pgdl-art234.html` / `.txt` (sha256 3d643b31…3404f) — Consolidação oficial
  (PGDL) of **Código do Trabalho, art. 234.º (Feriados obrigatórios)**: the
  closed list of thirteen days and the two movement rules (n.º 2 local Easter
  observance, n.º 3 specific legislation).
- `pgdl-art235.html` / `.txt` (sha256 17eaaa25…37bb) — **art. 235.º
  (Feriados facultativos)**: Carnival Tuesday and the municipal day are
  facultative, by collective agreement or contract.
- `pgdl-lei75-2013-art25.html` / `.txt` (sha256 395b0067…bebf6) — **Lei
  n.º 75/2013, art. 25.º n.º 2 m)**: "Fixar o dia feriado anual do município".
- `aml-santo-antonio-2024.html` (sha256 7edd8e24…1c) and
  `aml-santo-antonio-2023.html` (sha256 f501bc81…c3) — Assembleia Municipal de
  Lisboa news items stating "No dia 13 de junho, feriado municipal e dia de
  Santo António em Lisboa…".
- `dge-calendario-escolar.html` (sha256 96e9cb1c…3484) — the DGE (Direção-Geral
  da Educação) "Calendário Escolar" page, read to establish that it lists only the
  2010/11-2014/15 early-years calendars and carries no 2026/27 or 2027/28 dated
  calendar: the binding school instrument is the Despacho, not a DGE page.
- `dr-15085a-2025-dom.html` (sha256 c9e6de33…c73) — **Despacho
  n.º 15085-A/2025** of 18 December 2025, the most recent tolerância-de-ponto
  instrument (24, 26 and 31 December 2025), captured as the pattern evidence
  that no 2027 bridge-day despacho exists at the access date.

Sources checked and refused as authorities: `www.lisboa.pt` (Câmara Municipal)
answers HTTP 403 to this host; DGERT `/feriados` and `/feriados-2027` answer
HTTP 404; `gov.pt` carries no year-specific holiday table (its news URL is a
WAF block); the secondary calendars already in `captures/` (calendarioescolar.pt,
prazos.pt) are corroboration only and no row rests on them any more.

## 2. Row counts before and after

Before (stored 2026-11-26): PT public 13 · PT:lisbon municipal 1 · PT school 3 —
**17 local rows**, 3 coverage rows (each ending 2027-12-31, so the 2028 tail was
uncovered), **0 comparison rows**.

After:
- PT public **14** (13 in 2027 plus 1 January 2028)
- PT:lisbon municipal **1** (13 June 2027)
- PT school **9** (six printed breaks, three summer rows by stage)
- local total **24 rows**, **3 coverage rows** reaching 2028-01-07
- comparison layers **334 rows / 81 coverage rows** across 32 scopes
- store total **358 holidays / 84 coverage rows**

Changes of substance: the school layer gained the summer break (three stage
rows), the 2026/27 Christmas anchor and the 2027/28 Carnival and Easter rows;
the 2028-01-01 public boundary row; all three coverage rows extended to
2028-01-07; every row graded; the public rows re-captured from PGDL rather than
the prior secondary-calendar quotation.

## 3. Evidence grades (row counts)

- PT public: **14 `rule_derived`**. Portugal publishes no annual dated holiday
  table; the statute is a closed list and the 2027 occurrences are its annual
  dates (Easter Sunday 28 March 2027 fixes Good Friday, Easter Sunday and
  Corpus Christi). Nothing is labelled `dated_table`.
- PT:lisbon municipal: **1 `rule_derived`** (fixed 13 June, stated by the city's
  own assembly; the day is facultative for private employers under art. 235.º).
- PT school: **6 `dated_table`** (Natal 2026, Carnaval 2027, Páscoa 2027, Natal
  2027, Carnaval 2028, Páscoa 2028 — every span printed in Anexo II) and
  **3 `derived_complement`** (the summer rows, bounded by printed term end and
  the printed 13-15 September start window).
- Coverage: 2 `rule_derived` (PT, PT:lisbon), 1 `dated_table` (PT school).

`needs_human_verify` is set only where a real open question exists: the three
Easter-period public rows (art. 234.º n.º 2/3 moves) and the three summer rows
(the school's own first day inside 13-15 September and the n.º 2.3/2.5
allowances).

## 4. Reconciliation

Every date printed in the authorities read is a row or a written exclusion.

Anexo II (public pre-school/basic/secondary):
- 2026-2027: 16-31 December 2026 → row (before the window; disposes of no
  window day); 8-10 February 2027 → row; 22 March-2 April 2027 → row.
- 2027-2028: 20-31 December 2027 → row; 28 February-1 March 2028 → row (after
  the window, kept for school-year completeness); 3-17 April 2028 → row (after
  the window, kept for school-year completeness).

Anexo I (term bounds — terms, not breaks, so no row):
- 2026-2027: period 1 `entre 11 e 15 de setembro de 2026`-15 December 2026
  (before the window); period 2 **4 January 2027**-19 March 2027; period 3
  5 April 2027-4 June 2027 (9.º, 11.º, 12.º) / 11 June 2027 (5.º-8.º, 10.º) /
  30 June 2027 (pré-escolar, 1.º ciclo). Each printed end is the day before a
  stored summer row.
- 2027-2028: period 1 **13-15 September 2027**-17 December 2027; period 2
  **3 January 2028**-31 March 2028. These printed bounds are what make
  2027-01-01..2028-01-07 fully disposed of: 1 January 2027 and 1 January 2028
  are statutory holidays that fall on Friday/Saturday, 2-3 January 2027 and
  1-2 January 2028 are the printed weekend between a break end and a term
  start, and 3-7 January 2028 is printed as term.

Exclusions written down rather than stored:
- **Anexo III/IV** (private special-education schools) print different dates
  (e.g. Christmas 21-24 December 2026 / 20-24 December 2027, Easter
  25 March-2 April 2027, 13-21 April 2028). They are a different layer and are
  never applied to the public rows.
- **Carnaval** (9 February 2027) is a facultative day under art. 235.º, not a
  national public holiday; it is stored only as the public-school break
  (8-10 February 2027).
- **School-level allowances** — n.º 2.3 (two days of the third interruption
  replaced by other activities, up to two days moved), n.º 4 (semester
  organisation), n.º 5 (one week closed in August for staff) — are per-school
  decisions, recorded as verification questions on the break rows, never as
  dates.
- **Substitution**: Portuguese law does not move a holiday that falls on a
  weekend unless specific legislation says so (art. 234.º n.º 3). Five 2027
  national dates fall on a Saturday or Sunday (25 April, 1 May, 15 August,
  28 March, 25 December) and are stored at their nominal dates; no substitute
  row is invented.
- **Bridge days**: no 2027 tolerância-de-ponto despacho is published at
  2026-12-01, so no bridge day is claimed (declared gap recorded in the store).
- **Municipal list**: no national official list of municipal holidays exists
  (each assembleia municipal fixes its own day); only Lisbon's own day is
  stored.

## 5. Translation gate

24 of 24 local rows carry `name_en` with `translation_provenance.kind =
curator_translation`: Ano Novo → New Year's Day, Sexta-Feira Santa → Good
Friday, Domingo de Páscoa → Easter Sunday, Dia da Liberdade → Freedom Day,
Dia do Trabalhador → Labour Day, Corpo de Deus → Corpus Christi, Dia de
Portugal → Portugal Day, Assunção de Nossa Senhora → Assumption of Our Lady,
Implantação da República → Republic Day, Todos os Santos → All Saints' Day,
Restauração da Independência → Restoration of Independence, Imaculada
Conceição → Immaculate Conception, Natal → Christmas Day, Santo António →
St Anthony's Day (Lisbon municipal holiday), Interrupção letiva → school
break (Carnaval / Páscoa / Natal / Verão). `scripts/holiday_gloss_lint.py` on
the store: PASS.

## 6. Coverage partition

Day-level tiling over 2027-01-01..2028-01-07 (372 days) from the store's own
coverage arrays:

- PT public: **372/372 days, 0 missing, 0 overlaps**
- PT:lisbon municipal: **372/372 days, 0 missing, 0 overlaps**
- PT school: **372/372 days, 0 missing, 0 overlaps**

No unknown span remains in any Portuguese scope: the statute is a closed list,
the municipal day is a single fixed date, and Anexos I-II print both school-year
belts and both seam dates. The report is reproducible with the card script
`local/pt/partition_report.py` (skill workspace). The shared coverage ledger is
unchanged: Portugal stays a store-only overlay and no PT scope is claimed there,
so no ledger row is asserted for a lane the ledger does not cover.

## 7. Comparison layers

Copied verbatim from the newly pinned registry edition
`references/editions/school_holidays-b27c1aec.json`
(sha256 b27c1aec9d27c91390463b72e05f852b1a4f9a025782c8eeef0592098c7eb12a):
US (`US`, `US-CA`, `US-NY`, `US-NY:nyc`, `US-WA` plus the four district school
sets `US-CA:lausd`, `US-CA:sfusd`, `US-NY:nycps`, `US-WA:sps`), UK
(`GB:eng-wls`, `GB-SCT`, `GB-NIR` plus `GB-ENG:camden`, `GB-SCT:edinburgh`,
`GB-WLS:cardiff`, `GB-NIR` school), Canada (`CA`, `CA-BC`, `CA-ON`, `CA-QC`,
`CA-QC:montreal` plus the seven boards `CA-BC:vsb`, `CA-ON:tdsb`,
`CA-QC:cssdm`, `CA-QC:cssmb`, `CA-QC:csspi`, `CA-QC:emsb`, `CA-QC:lbpsb`),
Germany (`DE`, `DE-BE`, `DE-BY`, `DE-HE` public and school) and Ireland
(public and school). **334 rows, 81 coverage rows, 32 scopes.** The copy was
asserted equal to the Kuala Lumpur store's already-approved CoE set before
writing (row and coverage key sets, 0 differences). The store moved from the
old e37cb4cc pin (which had no Québec boards) to b27c1aec so the comparison
set is complete.

## 8. Store and registry counts

`holiday_registry.holiday_rows` = **358** = `len(holidays)`;
`coverage_rows` = **84** = `len(coverage)`; `base_holiday_rows` = 334;
`base_coverage_rows` = 81; `base_jurisdiction_ids` = 32; `jurisdiction_ids` =
34 (32 comparison + `PT` + `PT:lisbon`). `holiday-supplement.json`: 24 rows,
3 coverage rows, sha256 806cbc76…33c0, pinned in the store.

`city_store.py --check --registry school_holidays-b27c1aec.json` → **OK, exit 0**
(schema `city-store/1`, 51 venues).

## 9. Render and index

- Previous page backed up to
  `summary/previous/lisbon-summary-20261201T0606Z.html`.
- New page `summary/lisbon-summary.html`, 1,757,284 bytes, sha256
  **9d58783e71ca20073edacd66ba3ef4e91646b9bf483d7276adce68a0d25943a7**.
- Store sha256 **d73e7b460addaddbbb58f36468b896a5d4765215b6963306b6a709a834dc0f03**.
- `research/published-cities.json` repinned: both digests for `lisbon`.
- `scripts/city_index.py` rewrote `index.html` and `previous-research.html`;
  `--check` reports "city_index: ok — every input agrees and both pages are
  current".

Calendar payload after the render: 6 tabs, Portugal 29 spans (13 public,
1 municipal, 4 merged school bars, 11 events), US 17, UK 19, Canada 12,
Germany 21, Ireland 16 — every comparison tab now draws its holiday and school
layers instead of an empty grid.

## 10. Label gate on the rendered page

`tests/calendar_label_gate.py --city lisbon` (G1-G6), JSON at
`local/pt/label-gate.json`:

- 22 rendered views (11 month pairs × 2 widths), 29 spans: 13 public,
  1 municipal, 4 school bars (6 in-window school rows merged into 4), 11 event.
- key_parity store 29 / page 29, missing 0, extra 0.
- G1 GREEN 2 rows named · G2 GREEN 26/26 · G3 GREEN 24/24 · G4 GREEN
  `portugal-17` merged from 3 summer variants, 0 problems · G5 GREEN 100/100
  · G6 GREEN, 0 duplicate pairs. 0 red labels.
- Label forms: 50 expected, 50 painted — pair 38, english-only 12, full 12,
  marker 3.
- Data gaps reported by the gate: **none**.

## 11. Environment and suite

- `df -h`: `/` 127G total, 20G available (84%); `/home/joe/repo_dev` 932G
  total, 512G available (46%).
- Focused suite (`tests/test_city_store.py`, `test_calendar_holidays.py`,
  `test_holiday_coverage_ledger.py`, `test_holiday_glosses.py`):
  **144 passed, 0 failed** (basetemp on `/home/joe/repo_dev`, deleted after).
- `tests/test_calendar_label_gate.py`: 16 failures are
  `ModuleNotFoundError: playwright` in this environment (the gate itself was
  run through `uv --with playwright` and is green), and 1 is the frozen
  Montreal fixture hash: `FROZEN_SHA` 29f580df… is stale against
  `summary/montreal-summary.html` (sha 7a6f200e…), which was re-rendered on
  2026-12-01 by the calendar-label release — a pre-existing repository drift,
  no Lisbon file involved.
- `scripts/holiday_store_lanes.py --write` regenerated the derived lane
  inventory after the store gained the comparison lanes; `--check` now passes
  (14 stores, 136 pairs, 55 authorities).

## 12. Open items / exclusions recorded

- No 2027 tolerância-de-ponto despacho exists at 2026-12-01; the 2027 bridges
  (27 May, 10 June, 5 October windows) are therefore unclaimed.
- The Câmara Municipal de Lisboa site answers HTTP 403; the municipal day rests
  on the Assembleia Municipal's own pages plus Lei 75/2013.
- The summer end is the last day before the printed 13-15 September 2027 start
  window, so it is complement-derived and school-specific; the per-school
  n.º 2.3/2.5/4 allowances remain open questions.
- Private special-education calendars (Anexos III-IV) are a separate layer and
  are not claimed.
- No 2028 national dated table exists either; 1 January 2028 is the statute's
  annual date and the 2-7 January 2028 tail carries no further national
  holiday under the closed list.
