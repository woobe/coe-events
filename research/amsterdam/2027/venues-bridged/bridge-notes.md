# Amsterdam venue bridge notes — Run A → store venue schema

Card: t_f1dd91e3 (R1 amsterdam-nl: 2027 research)
Date: 2026-12-13 (UTC), worker jnr-research
Input: `research/amsterdam/2027/venues/*.json` — 24 records, all `record: run-a-venue-deep-dive/1`,
`city_slug: amsterdam-nl` (Munich bundle key-set, 61 top-level keys per record).
Output: `research/amsterdam/2027/venues-bridged/` — 24 files, one per venue, store schema
(34 top-level keys + `evidence` block, the Munich/Geneva raw-record shape), plus
`research/amsterdam/2027/venues.raw.json` (the 24-record array the validators consume).

## Gate results (fresh runs, 2026-12-13)

- `validate_schema.py venue research/amsterdam/2027/venues.raw.json` — exit 0 PASS (24 rows).
- `validate_schema.py local_community research/amsterdam/2027/communities.raw.json` — exit 0 PASS (13 rows).
- `validate_schema.py calendar_conflict research/amsterdam/2027/calendar_conflicts.json` — exit 0 PASS (15 rows).
- `score_venues.py venues.raw.json --output venues.shortlist.json --budget-usd 5000 --target-attendance 50 --event-date 2026-12-13`
  — exit 0; output md5 `f7c1f2acd2a8eff51b2213585936f183`; tiers 0 eligible / 0 shortlist_ready / 24 lead.

## Closed-venue separation

Four closed rows (venu-closed, kanteen25-closed, nieuw-dakota-closed, club-atelier-closed) are
kept, labelled in `name` and `category`, carry `evidence.open_status.status = closed` with the
printed closing evidence, and are written to the end of every array — never deleted, never
ranked as bookable.

## Coordinate provenance

Every `latitude`/`longitude` in the bridged records is read at build time from the venue's own
saved Nominatim response (`captures/geo/<geo-slug>-nominatim.json`); no pin is hardcoded.
Dokzicht's pin is a locality-area match (no street address printed); the Buro De Pijp street
address comes from the geocoder match, not the capture — both declared in the records.

## FX

One dated rate: EUR→USD 1.07961 (open.er-api.com/v6/latest/EUR, time_last_update_utc
'Sun, 13 Dec 2026 00:02:32 +0000', capture `captures/venues/fx-eur-usd.json`). Printed EUR
figures convert at 2 dp; quote-only venues keep cost unknown. Hourly published rates follow the
Chicago `estimated_from_rate` precedent (rate fields populated, product tolerance honoured);
day/package prices follow the Geneva `published_rate` precedent (rate fields null).
