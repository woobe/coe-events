# Evidence summary — Seoul 2027 R1 refresh (2027-01-01)

Work root: `~/repo_dev/coe-events`. Target month: April 2027. Brief: 50 people, 09:00-21:00 preferred,
09:00-17:00 acceptable if the venue is strong, soft budget USD 5,000, calendar 2027 only.
No date is recommended.

## 1. Counts and their source files

- 23 rooms in `venues.raw.json` (16 prior + 7 added; 21 in Seoul, 2 in Pangyo outside Seoul — see `venue_discovery_log.md`).
- Canonical scorer output `venues.shortlist.json`: 0 eligible, 0 shortlist_ready, 23 lead (md5 `96209c1068b7aba0303ab4a1254bfbe9`).
  Lead classification is driven primarily by the material `accessibility` verification question (and an explicit
  `location` question on 13 rooms with no printed station), matching published precedents
  `research/zagreb/2027/venues.shortlist.json` (0/0/25) and
  `research/riyadh/2027/venues.shortlist.json` (0/1/25). All 23 remain lead by design.
- 3 rooms with unknown price and 1 room with unknown capacity in `venues.raw.json`.
- 12 distinct saved Nominatim geocoder responses source all 23 coordinates; 0 unsourced pins
  (`reviewed-inputs.json` `venue_coordinates`). Precision tiers by distinct response: 6 building,
  3 different-POI, 1 road-level street, 1 road segment, 1 park centroid; by room: 12 building,
  1 shared-complex POI, 6 different-POI, 2 road-level, 1 road segment, 1 park centroid.
- 14 communities in `communities.raw.json`, 7 holiday conflicts in `calendar_conflicts.json`,
  11 event rows in `events_2027.json` (9 included organiser-dated: 5 in April 2027 and 4 non-April 2027;
  2 explicit exclusions), 23 room rows in `photos.raw.json` (3 photo candidates, 20 withheld sourced gaps,
  4 `view_kinds_needed` per room), 4 platforms in `platform_manifest.json` `platforms[]`
  (4 `sources`, 2 `source_platforms`, 4 `venue_platforms`).
- 26 holiday rows (21 `KR` + 5 `KR:seoul`), 3 coverage rows and 5 ledger rows (3 `KR` + 2 `KR:seoul`)
  copied verbatim into `holiday_2027.json`.
- 54 distinct HTTP 200 web captures and 117 total files in `captures/` (116 capture files plus `INDEX.md`),
  48 extracted text files in `captures_src/` (`summary_counts.json`, `fetchlog_all.json`).

## 2. Events (one capture per required source)

Organiser-dated April 2027 events included in `events_2027.json` (5 rows):

- AI EXPO KOREA 2027 — 2027-04-14 to 2027-04-16, COEX Hall A (`captures/aiexpo_kr.html`).
- World IT Show 2027 — 2027-04-21 to 2027-04-23, COEX (`captures/wis2027_en.html`).
- Seoul Meta Week 2027 — 2027-04-29 to 2027-04-30, COEX Grand Ballroom (`captures/smw2027_en.html`).
- The MINT Seoul 2027 — 2027-04-15 to 2027-04-16, COEX (`captures/event_mintseoul2027.html`).
- Automotive World Korea 2027 — 2027-04-21 to 2027-04-23, Hall D, COEX (`captures/event_awk2027.html`).

Organiser-dated non-April 2027 events included as 2027 context (4 rows, with the dates and venues printed
in their 2027-01-01 captures and in `calendar_conflicts.json`):

- AI Summit Seoul & Expo 2027 — 2027-08-11 to 2027-08-13, COEX Grand Ballroom & Hall B, Seoul
  (`captures/aisummitseoul_2027.html`, "2027 Aug 11–13 WED – FRI COEX Grand Ballroom & Hall B, Seoul").
- KES 2027 — 2027-10-12 to 2027-10-15, COEX; 2027-10-20 to 2027-10-22, KINTEX
  (`captures/kes2027_home.html`, "KES 2027 2027.10.12–15 | COEX 2027.10.20–22 | KINTEX").
- Korea Build Week 2027 — 2027-08-04 to 2027-08-07, 서울 코엑스
  (`captures/koreabuild_home.html`, "2027 코리아빌드위크" / "8. 4(수) – 7(토) ㅣ서울 코엑스").
- Physical AI EXPO KOREA 2027 — 2027-09-09 to 2027-09-11, Songdo Convensia, Incheon
  (`captures/paiexpo2027_en.html`, "Physical AI EXPO KOREA 2027, September 9 (Thu) – 11 (Sat), 2027 at Songdo Convensia, Incheon").

Explicit exclusions (2 rows): MiraGather (`captures/miragather_root.html`, plus `miragather_side.html`
and `miragather_ai.html`), Luma decentralized AI past events (`captures/luma_decentralized_past.html`).
Required-source check: `aitinkerers.org/all_cities` (`captures/aitinkerers_all_cities.html`) is a real
city directory, not a challenge shell; its Seoul row links to `https://seoul.aitinkerers.org` and prints no
dated 2027 event, so no event row is added. The three prior `needs_human_verify` claims in
`calendar_conflicts.json` (Physical AI EXPO, KES, Korea Build) are resolved in
`events_2027.json` from their organiser captures with `needs_human_verify: false` and printed
dates/venues; AI Summit Seoul was already `needs_human_verify: false`, and the three prior
`needs_human_verify` claims in `calendar_conflicts.json` retain their original quoted lines verbatim.

## 3. Venues

- FX: ECB 2026-12-31 (1 EUR = 1.0585 USD, 1 EUR = 1406.06 KRW; 1 USD = 1328.35144 KRW;
  1 KRW = 0.0007528128 USD), exact quotes in `fx_evidence_2027-01-01.md`. Every `estimated_cost_usd`
  in `venues.raw.json` is recomputed from this rate, and every `refreshed_2027_01_01.fx_rate` note
  states the same arithmetic.
- Filled price gaps from new captures: KT&G 상상마당 홍대 라이브홀 2,420,000 KRW weekend/holiday
  10-hour event package (`cost_rate_unit: event`, VAT included, USD 1,821.81) and 185 seated / 400 standing
  (`captures/venue_sangsangmadang_matrix.html`, cross-checked with `captures/venue_sangsangmadang_bandboom.html`);
  SpaceShare Samsung 컨퍼런스B룸 900,000 KRW/day (`captures/venue_spaceshare_samsung_rooms.html`).
- Filled capacity gap: Sangsangmadang Live Hall 185 seated (same capture).
- COCOC 대강당 capacity reconciled to the refreshed 2027-01-01 capture
  (`captures/cococ_product_auditorium.html`): "대강당 (최대 160석)" and "고정 좌석 140석과 이동의자 20석이 있으며,
  최대 160명까지 수용할 수 있습니다" → `capacity_comfortable: 160`. The 2026-11-28 capture printed 170석;
  the dated conflict is recorded in the room's verification question, `source_title`, `evidence.observed_facts`
  and `evidence.checks.capacity`.
- Unresolved (explicitly unknown, no fabricated numbers): COEX CR300 price, COEX Studio 159 price,
  성공 스페이스 room-hire price, 노들섬 노들라운지 capacity (site unreachable 2027-01-01).
  See `source_uncertainty_notes.md`.
- New central-district rooms (7): 3 Korcham rooms (`captures/venue_korcham_rent.html`), 3 SpaceShare
  Euljiro rooms (`captures/venue_spaceshare_euljiro_pricing.html`), 1 SpaceShare Samsung C room
  (`captures/venue_spaceshare_samsung_rooms.html`). All 7 carry printed capacity, printed day rate,
  printed window, and saved geocoder responses (`captures/geo_korcham3.json`, `captures/geo_euljiro51.json`).
- COEX 2027 availability: official notice (`captures/coex_2027_rental_notice.html`) prints H1 2027
  (Jan-Jun) all meeting rooms open for application since 2026-07-01 09:00, with 2027 rates pending;
  `captures/coex_rental_policy_2026.pdf` was also captured and parsed.
- Wifi, catering, opening hours, event window, accessibility, food delivery and alcohol checks are
  recorded in one flat `evidence.checks` map on all 23 rooms; unprinted values are `unknown`.
- Transit: 10 rooms print a station with its source capture in `evidence.checks.transit`
  (COCOC, Pangyo ×2, KT&G 상상마당, SpaceShare Samsung ×2, Korcham ×3); the other 13 rooms carry an
  explicit `location` verification question kind and unknown transit.
- Coordinate precision tiers are recorded per pin in `reviewed-inputs.json` `venue_coordinates`:
  different-POI responses for `geo_coex.json` (홍대돈부리), `geo_mongsang.json` (라벨르) and
  `geo_euljiro51.json` (CU 내외빌딩점); road-level `geo_cococ.json`; road-segment `geo_seonggong.json`;
  park-centroid `geo_marronnier4.json`; shared-complex pin for 노들라운지; building-level for the rest.

## 4. Holiday context

- Registry edition `school_holidays-b10b4b74` (sha256 `b10b4b747a74bf65d3a604a73afcf29a5e06499f3071ee82a61c962936b150cb`),
  ledger revision 2. Exact rows copied verbatim into `holiday_2027.json`: `KR` 21 holiday rows,
  2 coverage rows, 3 ledger rows; `KR:seoul` 5 school_holiday rows, 1 coverage row, 2 ledger rows
  (5 ledger rows total).
- April 2027 has 22 Mon-Fri dates (2027-04-01..2027-04-30); 0 registry rows land on any of them,
  so 0 named holiday-conflict dates in April 2027 (derived from the copied row dates, not estimated).

## 5. Communities and photos

- 14 groups in `communities.raw.json`, each with a real group/contact URL and its saved capture
  (2026-11-28 captures retained; no new 2027 activity claimed without capture); provenance in
  `community_discovery_log.md`. No generic `luma.com/` or `meetup.com/` root or placeholder record.
- `photos.raw.json` uses the precedent object shape (`generated_on`, `city_slug`, `note`, `venues[]`)
  with 23 room rows: 3 official facility pages with inline imagery as photo candidates, 20 withheld
  rooms with `empty_state_reason` and `photo_gap`, and `view_kinds_needed`
  (`exterior`, `room_wide`, `screen_wall`, `access_route`) on every room.

## 6. Canonical checks

- `python3 -B ~/.hermes/skills/plan-event/scripts/validate_schema.py venue venues.raw.json` → PASS, exit 0, 23 rows.
- `python3 -B ~/.hermes/skills/plan-event/scripts/validate_schema.py community communities.raw.json` → PASS, exit 0, 14 rows.
- `python3 -B ~/.hermes/skills/plan-event/scripts/validate_schema.py calendar_conflict calendar_conflicts.json` → PASS, exit 0, 7 rows.
- `python3 -B ~/.hermes/skills/plan-event/scripts/score_venues.py venues.raw.json --output venues.shortlist.json --budget-usd 5000 --target-attendance 50 --event-date 2027-01-01` → exit 0,
  md5 `96209c1068b7aba0303ab4a1254bfbe9` (0 eligible, 0 shortlist_ready, 23 lead).
- G-05 `r1_bundle.py` shape checks: `reviewed-inputs.json` schema and declared gaps PASS,
  `photo-coverage` PASS (23 rooms, 3 candidates, 20 sourced gaps), `listing-join` PASS,
  `id-join` PASS; `platforms[]` carries 4 dispositions including Space Cloud closed with nothing carried.
