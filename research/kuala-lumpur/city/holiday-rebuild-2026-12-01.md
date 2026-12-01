# Kuala Lumpur holiday rebuild — 2026-12-01

Card t_5428e3e6. Scopes: `MY` (federal public), `MY-14` (Federal Territory of
Kuala Lumpur public and KPM Kumpulan B school). Window 2027-01-01..2028-01-07.

## 1. Sources captured

All captures in `research/kuala-lumpur/city/captures/my-2027/`.

- `hka-2027.pdf` (153,834 b, sha256 4b13d6b9…2f96f9) — "Jadual Hari Kelepasan
  Am Persekutuan dan Negeri 2027", Bahagian Kabinet, Perlembagaan dan
  Perhubungan Antara Kerajaan, JPM. Read via the Internet Archive snapshot
  `web.archive.org/web/20260904160020/…/HKA_2027.pdf` because
  `kabinet.gov.my` times out from this host (60–90 s, no response). The capture
  is the official PDF, not a re-typeset copy; page 1 carries the federal table,
  pages 2–3 the state table and pages 4–6 the combined (P)/(N) table.
- `bkpp-hka.html` (18,613 b, sha256 c60cb2de…) — the BKPP "Hari Kelepasan Am"
  page (snapshot 2026-11-10) naming only the 2027 PDF, i.e. the 2028 schedule
  is not published.
- `bkpp-home.html` (28,858 b, sha256 0d005aa1…) — BKPP home page snapshot
  2026-11-10 carrying the printed substitution rule (a holiday falling on the
  weekly rest day moves to the next day; if that day is already a holiday, the
  day after that).
- `kpm-surat-siaran-1-2026.pdf` (2,123,610 b, sha256 f1d465bf…) — Surat Siaran
  KPM Bil. 1/2026, Kalendar Akademik Tahun 2027. Scanned PDF; read with
  RapidOCR (200 dpi). Lampiran B prints Kumpulan B (KL named) terms and breaks;
  Lampiran C prints the KPM additional festival days; para 4 prints the
  3 January 2028 session start.
- `kpm-kalendar-semasa.html` (101,640 b, sha256 7d633851…) and
  `kpm-takwim.html` — the KPM calendar index; lists sessions up to 2027 only,
  so no 2028 academic calendar is published.
- `moe-kalendar-2027.pdf` — the image-only Takwim copy of the same calendar
  (kept for provenance; the OCR text above comes from the circular PDF).

State education departments: `jpwpkl.moe.gov.my` does not resolve to an
address that answers from this host and has no 2027 capture in the Internet
Archive; `jpnselangor.moe.gov.my` resolves but times out. No 2027 state-level
variation is published or reachable, so none is claimed — this is a written
exclusion, not an empty finding.

## 2. Row counts before and after

Before (stored 2026-11-26):
- MY public 13 · MY-14 public 8 · MY-14 school 14 — 35 rows, 0 comparison rows.

After:
- MY public 15 · MY-14 public 8 · MY-14 school 15 — 38 local rows.
- Comparison layers 334 rows across 32 scopes.
- Store total 372 holidays, 90 coverage rows.

Changes of substance: Deepavali 2027-10-28 moves from MY-14 to MY (the JPM
table prints it as federal (P)); Hari Raya Qurban (Hari Kedua) 2027-05-18 is
added as federal (it was missing); 2028-01-01 New Year is added as a
rule-derived MY-14 row; 2028-01-01..02 is added as the derived carry-over of
the 2027 year-end school break.

## 3. Evidence grades (row counts)

- MY public: 8 `dated_table`, 7 `authority_flagged`: five of the seven print the
  JPM asterisk "tertakluk kepada perubahan" (Aidilfitri ×2, Qurban ×2,
  Deepavali); the other two (Awal Muharram, Maulidur Rasul) are lunar dates
  printed without an asterisk but still subject to the official announcement.
- MY-14 public: 3 `dated_table`, 1 `authority_flagged` (Nuzul al-Quran — a
  lunar date printed without an asterisk, subject to the official
  announcement), 4 `rule_derived` (8 Feb, 8 Jun, 16 Aug 2027 replacement days;
  1 Jan 2028).
- MY-14 school: 14 `dated_table`, 1 `derived_complement` (1–2 Jan 2028).

No row is labelled `dated_table` unless the capture prints that date for that
scope.

## 4. Reconciliation

Federal table (Lampiran Persekutuan) — 15 printed dates, all rows:
6 Feb, 7 Feb, 10 Mar, 11 Mar, 1 May, 17 May, 18 May, 20 May, 6 Jun, 7 Jun,
15 Aug, 31 Aug, 16 Sep, 28 Oct, 25 Dec.

State table — the Kuala Lumpur column is marked on four dates, all rows:
1 Jan (Tahun Baharu), 22 Jan (Thaipusam), 1 Feb (Hari Wilayah Persekutuan),
24 Feb (Nuzul al-Quran). Every other printed state entry is an exclusion for
Kuala Lumpur because the FT Kuala Lumpur column is not marked:

- 6 Jan / 26 Dec Israk dan Mikraj (Kedah, N9, Perlis, Selangor, Terengganu)
- 14 Jan N9 ruler's birthday · 20 Feb Melaka declaration day · 4 Mar Terengganu
  coronation · 12 Mar Aidilfitri third day (Melaka) · 23 Mar Johor sultan ·
  26 Mar Good Friday (Sabah, Sarawak) · 30 Mar Sabah governor · 26 Apr
  Terengganu sultan · 16 May Hari Arafah (Kelantan, Selangor) · 17 May Perlis
  Raja · 22 May Pahang Sultan Ahmad Shah memorial · 30–31 May Kaamatan (Sabah,
  Labuan) · 1–2 Jun Gawai (Sarawak) · 20 Jun Kedah sultan · 7 Jul Penang world
  heritage day · 10 Jul Penang governor · 11 Jul Johor Sultan Iskandar
  memorial · 22 Jul Sarawak Day · 30 Jul Pahang sultan · 24 Aug Melaka
  governor · 29–30 Sep Kelantan sultan · 9 Oct Sarawak governor · 5 Nov Perak
  sultan · 11 Dec Selangor sultan · 24 Dec Christmas Eve (Sabah) ·
  7 Feb CNY second day and 18 May Qurban second day also appear as (N)
  entries; both dates are already federal rows, so they are not duplicated.

Two remaining combined-table entries are written exclusions, not rows:

- 8 Feb Awal Ramadan (combined-table entry 9, marked (N); the state table
  prints it as "8 Februari Awal Ramadan *7"). The state table marks it only
  for Johor and Kedah, so the Kuala Lumpur column is not marked and it is
  excluded. This is a different item from the Kuala Lumpur CNY replacement
  holiday that falls on the same date (see below).
- Selangor-only entries are listed above and are not Kuala Lumpur rows.

Replacement days: the BKPP page prints the substitution rule; 7 Feb (Sunday),
6 Jun (Sunday) and 15 Aug (Sunday) fall on the Federal Territory weekly rest
day, and 7 Jun is already a holiday, so 8 Feb, 8 Jun and 16 Aug are derived
rows with the rule quoted.

2028: no JPM schedule and no KPM 2028 calendar are published.
2028-01-01 New Year is a fixed-date recurring KL holiday → `rule_derived`;
school 2028-01-01..02 is between the printed 31 Dec 2027 break end and the
printed 3 Jan 2028 session start → `derived_complement`. Everything else in
2028-01-01..07 is an audited unknown with the reason recorded.

## 5. Translation gate

38 of 38 local rows carry `name_en` (Malay → English), each with
`translation_provenance.kind = curator_translation`. `holiday_gloss_lint.py`
passes. Names include Tahun Baharu → New Year's Day, Hari Wilayah Persekutuan →
Federal Territory Day, Cuti Ganti … → … replacement holiday.

## 6. Coverage partition

Day-level tiling over 2027-01-01..2028-01-07 (372 days) for every scope:
- MY public 372/372 days, 0 missing, 0 overlaps.
- MY-14 public 372/372 days, 0 missing, 0 overlaps.
- MY-14 school 372/372 days, 0 missing, 0 overlaps.

Unknown spans: MY public 2028-01-01..07; MY-14 public 2028-01-02..07;
MY-14 school 2028-01-03..07 — each with `reason_code: unpublished` and the
capture that proves the absence.

## 7. Comparison layers

Copied from the frozen edition `references/editions/school_holidays-b19d8a4d.json`
(sha256 b19d8a4d5541…f5f38b): US (US, US-CA, US-NY, US-NY:nyc, US-WA + LAUSD,
SFUSD, NYCPS, SPS), UK (GB:eng-wls, GB-SCT, GB-NIR + Camden, Edinburgh,
Cardiff, NIR school), Canada (CA, CA-BC, CA-ON, CA-QC, CA-QC:montreal + cssdm,
cssmb, csspi, emsb, lbpsb), Germany (DE, DE-BE, DE-BY, DE-HE public and
school), Ireland (public and school). 334 rows, 81 coverage rows, copied
verbatim; no comparison row was edited.

## 8. Store and registry counts

`holiday_registry.holiday_rows` = 372 = len(holidays);
`coverage_rows` = 90 = len(coverage); `base_holiday_rows` = 334;
`base_coverage_rows` = 81; `jurisdiction_ids` = 34 (32 comparison + MY + MY-14).
Supplement `holiday-supplement.json`: 38 rows, 9 coverage rows, digest pinned.

`city_store.py --check --registry school_holidays-b19d8a4d.json` → exit 0.

## 9. Render and index

- Previous page backed up to
  `summary/previous/kuala-lumpur-summary-20261201T0345Z.html`.
- New page `summary/kuala-lumpur-summary.html`, 1,839,122 bytes, sha256
  1a17039d13d87d83232878a58e7e50f1fd94b15abd26f3d37ce8f09fbcac753f.
- `research/published-cities.json` repinned: store
  8afeae691246551bebef6bfc09d05876a2242b49cdf07d02b3545001f501c9ed, page
  1a17039d13d8…ac753f. The re-render is byte-identical because the corrected
  evidence rationale strings are not painted on the page.
- `city_index.py` wrote index.html and previous-research.html; `--check`
  reports "every input agrees and both pages are current".

## 10. Label gate on the rendered page

`tests/calendar_label_gate.py --city kuala-lumpur` (G1–G6):
- 22 rendered views (11 month pairs × 2 widths), 49 spans: 22 public,
  14 school, 13 event.
- key_parity store 49 / page 49, missing 0, extra 0.
- G1 GREEN 8 rows named · G2 GREEN 12/12 · G3 GREEN 12/12 · G4 not asserted
  (no multi-variant school span) · G5 GREEN 106/106 · G6 GREEN, 0 duplicate
  pairs. 0 red labels.
- Label forms: 53 expected, 53 painted — pair 35, english-only 19, full 16,
  marker 18.
- Data gap reported by the gate: hidden lane "office-only closures" (the store
  records no office rows — a Kuala Lumpur city store has no office-closure
  layer, so the lane is absent rather than empty).

## 11. Environment and suite

- `df -h`: `/` 127G total, 18G available (86%); `/home/joe/repo_dev` 932G
  total, 512G available (46%).
- Focused suite (pytest 178 passed, 2 failed): both failures are pre-existing
  and outside this card —
  `test_city_calendar_spans.py::test_kyoto_rev3_carries_the_approved_census`
  and `::test_hong_kong_rev3_carries_the_approved_census`, which assert a
  declared-gap sentence that the currently published Kyoto/Hong Kong pages
  (last rendered 2026-12-01 01:59, before this card) do not carry. No Kyoto or
  Hong Kong file was touched here.

## 12. Open items / exclusions recorded

- 2028 federal and state schedules, and the 2028 KPM calendar, are unpublished
  (captures above). The 2028 window is consequently part attested/derived,
  part audited unknown.
- Selangor state holidays are a separate jurisdiction (`MY-10`) and are not a
  Kuala Lumpur scope; the Selangor-only rows in the JPM table (11 Dec, 16 May,
  6 Jan / 26 Dec Israk) are recorded as exclusions, not KL rows.
- Lunar (Hijri) dates carry `needs_human_verify` with the question to confirm
  against the official announcement, whether or not the table prints the
  asterisk; the rows whose printed quote does carry it also cite the printed
  "tertakluk kepada perubahan" caveat.
