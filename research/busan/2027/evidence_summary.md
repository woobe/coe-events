# Evidence summary — Busan 2027

Access date **2026-12-30**. Work root `~/repo_dev/coe-events`, research dir `research/busan/2027/`. Research only; no date is recommended.

## Declared gaps (read first)

1. **Required event sources**: `miragather.com`, `miragather.com/?tab=side` and `miragather.com/ai` are JS-shell captures with 48-byte nav-only text (`captures/miragather_root.txt`, `miragather_side.txt`, `miragather_ai.txt`; root and `?tab=side` HTML are distinct JS shells (md5 3883a1d69adc4ab8382eac649fed016b vs 5a157760594dd76ca259a8fda7ebd848, first differing byte 2356 in the Cloudflare script hash)); `aitinkerers.org/all_cities` has zero "Busan" occurrences (`captures/aitinkerers_all_cities.html`); `luma.com/decentralized_ai_events?period=past` prints no dated Busan event (`captures/luma_decentralized_past.txt`). None is counted as evidence for a dated event.
2. **Photos**: no operator image naming a specific room was downloaded. `photos.raw.json` withholds all 29 rooms with `empty_state_reason: no_downloaded_room_photo` and four `view_kinds_needed` (exterior, room_wide, screen_wall, access_route).
3. **Coordinates**: all 29 rooms have coordinates from 18 distinct saved Photon geocoder responses, at landmark/neighborhood (street-tier) precision, not verified building pins; 0 rooms are unsourced. SpaceCloud hides exact street addresses until booking.
4. **Blocked / invalid pages**: 403, 404, empty or JS-shell pages are listed in `source_uncertainty_notes.md` and are not evidence; `captures/sc_71393_centum.html` is HTTP 404 and excluded.
5. **Closed venues**: `venues.closed.json` is empty (0 permanently closed venues found). Per-room closed-day restrictions are in `evidence.checks.closed_days`.
6. **School layer**: `KR:busan` school_holiday `KR-BUS-SCH-01` is `authority_flagged/needs_human_verify`; 10 of 11 `KR:busan` coverage rows are pending. The 2 `substitute_workday` rows `KR-BUS-WRK-01/02` are workdays and are never painted as holidays.

## Counts (each tied to its file)

- `venues.raw.json`: 29 rooms across 8 clusters — Busan Station/Jung-gu 6; Busan Station/Jung-gu (Yeongdo, across the bridge) 1; Gwangalli/Suyeong 6; Haeundae/Centum 6; Other/adjacent (Nam-gu BIFC) 2; Seomyeon/Bujeon 6; Seomyeon/Bujeon (Beomcheon, Busanjin-gu) 1; Seomyeon/Bujeon (Yangjeong, Busanjin-gu) 1.
- `venues.shortlist.json` (canonical `score_venues.py --budget-usd 5000 --target-attendance 50 --event-duration-hours 8`): 14 shortlist_ready, 15 lead, 0 eligible, output md5 `6e5596d252537ecdd4584f49e7749a8a`
- `communities.raw.json`: 6 Busan AI / Web3 / startup / data groups, each with a real group/contact URL and its saved capture; all 6 validated `community` exit 0.
- `events_2027.json`: 2 organiser-dated 2027 event rows (KMIS 2027: 2027-05-20 to 2027-05-22 at Centum Campus, Dongseo University; ICAISC 2027: 2027-03-15 at Ibis Ambassador Busan City Centre), 3 required-source rows declared excluded with reasons, and 3 captured non-2027/undated organiser-dated event rows declared excluded (SouthBridge Connect 2026, 2026-10-17 AI클럽 seminar, undated Tech Night Busan). Total 8 rows.
- `holiday_2027.json` / `calendar_conflicts.json`: registry edition `school_holidays-3b72deae.json` (sha256 `3b72deae76618f8f70e6b6dcb0d0e367b5d2f338537e748bd29f32715ee53855`), `KR` 21 rows, `KR:busan` 3 rows (1 school_holiday + 2 substitute_workday), `KR:busan` coverage 11 rows (1 attested, 10 pending), `KR` coverage 2 rows; KR rows covering at least one Mon–Fri date in 2027 = 13 rows / 15 weekday dates; KR-PUB-21 (2028-01-01) is explicitly declared as an adjacent statutory row outside calendar 2027; ledger revision 2 with registry edition `school_holidays-00fa3b37.json`, 155 scopes / 796 rows. `calendar_conflicts.json` has 24 holiday logistics rows.
- `photos.raw.json`: 29 venue photo records, 29 withheld with a declared gap.

## FX basis

- `captures_src/fx_ecb_latest.xml` (`https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`, HTTP 200): `<Cube time='2026-12-29'>`, `USD rate='1.0662'`, `KRW rate='1419.40'`. 1 KRW = 1.0662 / 1419.40 = 0.000751162 USD. Every printed KRW figure is kept in `cost_local_amount` with `cost_local_currency: KRW`, its printed unit in `cost_rate_unit`, and USD conversions in `estimated_cost_usd`; the 14 hourly published-rate rows use the nominal 8-hour window (printed KRW/hour × 8 × 0.000751162), while package/day/free rows are kept at their printed basis.

## Canonical validation (true exit codes)

- `scripts/validate_schema.py venue venues.raw.json` -> exit 0 (29 rows).
- `scripts/validate_schema.py community communities.raw.json` -> exit 0 (6 rows).
- `scripts/validate_schema.py calendar_conflict calendar_conflicts.json` -> exit 0 (24 rows).
- `scripts/score_venues.py venues.raw.json --output venues.shortlist.json --budget-usd 5000 --target-attendance 50 --event-duration-hours 8` -> exit 0; md5 `6e5596d252537ecdd4584f49e7749a8a`.

## Venue tier split by cluster (from `venues.shortlist.json` and `venues.raw.json`)

- Busan Station/Jung-gu: 6 rooms — 2 shortlist_ready, 4 lead, 0 eligible.
- Busan Station/Jung-gu (Yeongdo, across the bridge): 1 rooms — 0 shortlist_ready, 1 lead, 0 eligible.
- Gwangalli/Suyeong: 6 rooms — 3 shortlist_ready, 3 lead, 0 eligible.
- Haeundae/Centum: 6 rooms — 1 shortlist_ready, 5 lead, 0 eligible.
- Other/adjacent (Nam-gu BIFC): 2 rooms — 1 shortlist_ready, 1 lead, 0 eligible.
- Seomyeon/Bujeon: 6 rooms — 6 shortlist_ready, 0 lead, 0 eligible.
- Seomyeon/Bujeon (Beomcheon, Busanjin-gu): 1 rooms — 0 shortlist_ready, 1 lead, 0 eligible.
- Seomyeon/Bujeon (Yangjeong, Busanjin-gu): 1 rooms — 1 shortlist_ready, 0 lead, 0 eligible.

## Printed facts recorded per room

- `evidence.checks` keys: `catering_in_house`, `food_delivery`, `alcohol`, `access`, `accessibility`, `transit_station`, `transit_quote`, `coordinate_precision`, `district`, `cluster`, `closed_days`, `price_what_it_pays_for`, `photo_gap`; top-level `wifi_status`, `screen_status`, `catering_policy`, `recording_suitability`, `opening_hours`, `closing_time`, `event_window_status`, `capacity_basis`, `verification_question_kinds` and `verification_questions`. Each material unknown carries a verification question; 7 lead rooms with `transit_station: unknown` carry a `location` verification question.
- `capacity_40_49` flags rooms whose printed capacity is 40–49 rather than 50; `oversized_capacity` flags rooms significantly above 50; `duration_unconfirmed` flags rooms without a printed 8-hour window; `final_quote_required` and `availability_unconfirmed` flag 2027 pricing/availability not printed.
- `더클라세움 세미나실 (capacity conflict)` prints `최소 1명 ~ 최대 1명` in the structured field and `최대 50명 규모의 강의와 세미나` in prose; `capacity_basis: venue_claim` with a material `capacity` question downgrades it to `lead`.
- Central Hotel (`해운대 센트럴 호텔 세미나실`) prints no rate. `스페이스예 카페 50인 수용 공간` prints `100,000` / `시간` plus `다양한 음료, 디저트류 구비` / `카페 음료, 디저트(별도 구매)`. `스페이스051 파티룸 서면점` prints `100,000` / `패키지` for the 낮타임 (12시~17시) 6-person base with `최소 5시간 부터` and `초과인원 1인당 10,000원 추가`; `2시간` appears only in a refund sentence. Its USD figure is the printed package amount, not an hourly rate, with `final_quote_required` for 50 people in 2027.

## Sources

- Registry edition: `~/.hermes/skills/plan-event/references/editions/school_holidays-3b72deae.json` (read-only); ECO calendar 2027 source `https://www.kasa.go.kr/`.
- Venue pages: SpaceCloud (`https://www.spacecloud.kr/space/<id>`), Modlounge (`https://modlounge.co.kr/busan/?idx=186`), Spurban (`https://spurban.kr/gwangalli-1`), CKL Busan (`https://www.cklbusan.com/WWW/content/8`), Central Hotel (`http://www.centralhotel.kr/view/viewLink.do?page=homepage/KOR/facility/seminar`), Jung-gu Youth Hall (`https://young.busan.go.kr/index.nm?menuCd=57`), F22 BIFC (`https://f22.co.kr/space_introduction`).
- Community pages: `https://southbridge.kr/`, `https://www.aiclub.kr/`, `https://www.meetup.com/busanstartups/`, `https://www.meetup.com/busan-operators-community/`, `https://busanblockchainmeetup.tmcowork.com/`, `https://www.inflearn.com/studies/1599026/...`.
- Event pages: `https://kmis.or.kr/KMIS_Conference/2027_International/index.html`, `https://www.usrsociety.org/conferences/...-busan-south-korea-15th-march-2027`.
- Geocoder: Photon (`https://photon.komoot.io/api/`), saved responses in `captures/geo/`. FX: ECB daily XML in `captures_src/fx_ecb_latest.xml`. See `captures/INDEX.md` for the full capture list and HTTP status.
