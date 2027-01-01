# Captures index — Auckland city calendar cross-check (card t_297bd90b, T31)

Dated capture manifest for the T31 five-city cross-check. No capture files
are copied here — every cited source resolves in place to one of the two
capture trees below (T26 conflict captures = the card-blessed set; T22
holiday-source captures = the cited sources of the NZ host rows). Verified
2026-12-08 by jnr-research (run 982); sha256 + byte size recomputed from
disk at verification time.

## T26 conflict captures (fetched 2026-12-08, card t_272e82f1)

Location: `research/auckland/2027/captures/calendar/` (202 fetches recorded
in `_fetchlog.jsonl`; full inventory + statuses in that tree's `INDEX.md`,
re-verified 38/38 rows against disk — sha256 prefix + byte size, 0 problems).

- `INDEX.md` — 823a473b681073f6626259eb0250d49bca7779555c44ad74a444633fcd8144b3
- `calendar_conflicts.json` (deliverable, 165 records) —
  abb1ff4501aa2a46113fe64fc122d726d2de2dc0a03ae2a45c5ddb9c239b6a21
  (matches the sha recorded in INDEX.md)
- `registry_spans_verbatim.json` —
  f1620ec4fdd5fa024175a1bf79f1b4971595246fa833232116e41dd83c116944
- `holiday_crossref.json` —
  3a7d803145ada96c7f01f08ea02fb392d966a57beaea544b4f67028faec24d8c
- `_fetchlog.jsonl` —
  c85e4c6909fa7e4a66cb91b980435f45cccc9480c4a40235837997143eee6063
- 38 standing-sweep/probe captures + 164 organiser ticket pages
  (`eb_event_*.html`): every file referenced by store event evidence
  (143 distinct) exists in this tree; per-file shas in that tree's INDEX.md.

## T22 holiday-source captures (fetched 2026-12-07)

Location: plan-event skill tree `references/nz-captures/` (both trees).
These are the cited sources of the NZ + NZ:auckland host rows; the registry
rows carry the same source_url + accessed_on 2026-12-07. URL-slug + title
content verified inside each file.

- `employment-nz-public-holidays-2026-12-07.html` 477696 B —
  da850310d5a4260a78e8197c6ebbc94d87a031b759d6415f3c292e317e44db31
  (source of the 14 NZ public-holiday rows;
  employment.govt.nz .../public-holidays-and-anniversary-dates)
- `employment-nz-previous-years-2026-12-07.html` 506019 B —
  cc660842899e360cbc40c92f372e7b2b428c5a3f970f148921d6f90e4adca49a
  (supporting: the 2022 previous-years table cited by the NZ coverage row)
- `govt-nz-public-holiday-dates-2026-12-07.html` 44453 B —
  1ba374fbe87d1e84fafc5d28336cd273f7de10a97213b49d55cc8b1c4dd85c6d
  (supporting: govt.nz 'Dates for public holidays and anniversary days')
- `moe-school-terms-and-holidays-dates-2026-12-07.html` 309821 B —
  c3675078c8d4f207f77638011dbeea223848bdbd25a77986768f1c8b3a6a9ac0
  (source of the 7 NZ:auckland school rows;
  education.govt.nz/school-terms-and-holidays-dates)
- `auckland-council-summer-opening-hours-wayback-2026-02-03.html` 73288 B —
  bf2a158440be907c2ae8302304837e61477b8f0db2ca5fbaa0fb8bf9c32aa4e0
  (supporting; opening hours, not a holiday source)

## Registry

- `references/school_holidays.json` (plan-event tree, both trees identical)
  — d3c86155dd1b300099f4977d518496396ced16fbbf491f4387c833554f353cbc
  (== edition `references/editions/school_holidays-d3c86155.json` == the
  store `holiday_registry.path` + `sha256` pin)
