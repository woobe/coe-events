# Source uncertainty notes — Busan 2027

Access date **2026-12-30**. What is weak, what is inferred, and what a reader should not conclude.

## 1. Geocoder and coordinates

- 18 distinct saved Photon geocoder responses back all 29 rooms (`captures/geo/*.json`; 23 response files on disk, 18 used by venue rows); 0 rooms are unsourced. The listing housenumber is never used as the coordinate source; geocoder-based addresses/localities are used for rows 9, 12, 19, 21 and 28. Coordinates are landmark/neighborhood level (street-tier), not building pins. SpaceCloud prints only a neighborhood (`부산 전포동 인근`) in JSON-LD and hides exact street addresses until booking, so no listing street address is used as a coordinate source.
- Every `evidence.geo` URL is the exact Photon query that produced the saved response (parsed from `geo.py`); `centum_city` matches the saved probe `captures/geo/geo_probe_centum.json` from `https://photon.komoot.io/api/?limit=1&q=Centum+City%2C+Busan`.

## 2. Prices and units

- FX basis: `captures_src/fx_ecb_latest.xml`, `<Cube time='2026-12-29'>`, `USD rate='1.0662'`, `KRW rate='1419.40'`, so 1 KRW = 0.000751162 USD.
- The 14 hourly `published_rate` rows convert the printed KRW/hour rate over the nominal 8-hour window (rate × 8 × 0.000751162 USD/KRW), matching `fx_evidence_2026-12-29.md` and the Barcelona precedent; all 14 carry `final_quote_required` or `booking_terms` questions. Package/day/free rows are kept at their printed basis with no hourly conversion claimed.
- `스페이스051 파티룸 서면점` prints `100,000` / `패키지` for the 낮타임 (12시~17시) 6-person base, `최소 5시간 부터`, `초과인원 1인당 10,000원 추가` and an `₩80,000` deposit; `2시간` appears only in a refund sentence, not as a 2-hour package price.
- `스페이스예 카페 50인 수용 공간` prints `100,000` / `시간` plus `다양한 음료, 디저트류 구비` and `카페 음료, 디저트(별도 구매)` (recorded in `catering_in_house: yes`); no per-visit `대관료 30만원` is printed.
- `더클라세움 세미나실 (capacity conflict)` structured field `최소 1명 ~ 최대 1명` conflicts with prose `최대 50명 규모`; recorded as `capacity_basis: venue_claim` with a material `capacity` question and downgraded to `lead`.
- Rooms with no printed price carry `cost_status: unknown`, `cost_local_amount: null` and a `cost_unknown` verification question; no price is inferred from a third-party listing without a capture.

## 3. Holidays

- Verbatim registry edition `school_holidays-3b72deae.json` (sha256 `3b72deae76618f8f70e6b6dcb0d0e367b5d2f338537e748bd29f32715ee53855`): `KR` 21 rows, `KR:busan` 3 rows, `KR:busan` coverage 11 rows (1 attested, 10 pending), `KR` coverage 2 rows; ledger revision 2, registry edition `school_holidays-00fa3b37.json`, 155 scopes / 796 rows. No holiday is restated from prose or memory.
- `KR-BUS-SCH-01` (2027-02-04, 혜광고등학교 재량휴업일) is `authority_flagged/needs_human_verify`; `KR-BUS-WRK-01` and `KR-BUS-WRK-02` (2027-01-09) are `substitute_workday` rows and are workdays, never painted as holidays.
- `calendar_conflicts.json` contains holiday logistics rows only (24 rows from the named edition); `events_2027.json` is the dated-event file.

## 4. Events and required sources

- `miragather.com`, `miragather.com/?tab=side`, `miragather.com/ai`: saved HTML is JS-shell; normalized `.txt` is 48 bytes of nav-only text, and root (md5 3883a1d69adc4ab8382eac649fed016b) and `?tab=side` (md5 5a157760594dd76ca259a8fda7ebd848) HTML are distinct JS shells first differing at byte 2356 in the Cloudflare script hash; not counted as evidence.
- `aitinkerers.org/all_cities`: saved HTML has zero case-insensitive "Busan" occurrences; recorded as challenge/city-filter gap, not evidence.
- `luma.com/decentralized_ai_events?period=past`: prints "Decentralized AI Days", "Events for those who are interested in AI x Web3.", "February 2027", and "You have 0 events pending approval by the calendar admin." No organiser-dated 2027 Busan event appears.
- The 2 organiser-dated 2027 events in `events_2027.json` come from `captures/event_kmis2027.html` and `captures/event_icaisc2027.html`; all 3 excluded required-source rows carry an explicit `exclusion_reason`. No date is recommended.

## 5. HTTP failures and invalid captures (from `fetchlog_all.json`)

- `wework_seomyeon`: HTTP 403, 3080 bytes -> `captures/wework_seomyeon.html` (not evidence).
- `sc_71393_centum`: HTTP 404, 5777 bytes -> `captures/sc_71393_centum.html` (not evidence).
- `sc_43938_suyeong`: HTTP 404, 5775 bytes -> `captures/sc_43938_suyeong.html` (not evidence).
- `bcci_rental008`: HTTP 0, 0 bytes -> `None` (not evidence).
- `eurasia_facilities`: HTTP 0, 0 bytes -> `None` (not evidence).
- `bcci_rental002`: HTTP 0, 0 bytes -> `None` (not evidence).
- `ecentum_hotel`: HTTP 0, 0 bytes -> `None` (not evidence).
- `avani_meeting`: HTTP 403, 158085 bytes -> `captures/avani_meeting.html` (not evidence).
- `community_busan_ccei`: HTTP 0, 0 bytes -> `None` (not evidence).

- Additional capture classification: `sc_71393_centum.html` (HTTP 404, excluded), `sc_43938_suyeong` (no normalized text, excluded); `community_ourbusan.html` exists (17,276 bytes, real "Start discovering..." page, no group/contact route; not used as a community), `community_busan_ccei.html` does not exist on disk (fetchlog HTTP 0, path `None`), `community_busan_blockchain.html` is USED as the saved capture for Busan Blockchain Meetup in `communities.raw.json` while its stale timeline ("RSVP ended :)", history ending 2024) is declared as a gap; `miragather_root.html` / `miragather_side.html` are distinct JS shells (md5 3883a1d6… vs 5a157760…, differ at byte 2356 in the Cloudflare script hash, both 48-byte nav-only text), `aitinkerers_all_cities.html` (no Busan entry).

## 6. Communities

- 6 groups in `communities.raw.json` with a real group/contact URL and its saved capture; generic `luma.com/` or `meetup.com/` roots are not used. `BusanStartups` latest printed event is 2019-05-30 and `애사모` study page prints timestamp `2025-05-24T12:27:29.930Z` and period `2025년 6월 7일 ~ 6월 28일`: recorded with `needs_human_verify` and a verification question, not asserted as active in 2027.
