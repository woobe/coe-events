# Venue discovery log — Seoul 2027 deep refresh, 2026-11-28 (April-2027 refresh 2027-01-01)

Method: 37 English and Korean searches in total across the bundle (this log's own venue/district list is 23; the other 14 are the calendar and community searches listed in `community_discovery_log.md`). Each surviving venue's own page was then fetched and captured; aggregators were discovery-only. A venue is only recorded when its own page (or the operating institution's own record) could be captured today.

## Queries — venue and district sweep (23)

1. 서울 이벤트 스페이스 대관 50명 세미나실
2. 서울 회의실 대여 시간당 가격 강남 세미나실 대관
3. 성수동 공간 대관 행사 스페이스 50명
4. 서울 스타트업 이벤트 공간 대관 커뮤니티
5. 스페이스클라우드 서울 강남 세미나실 50명 가격
6. Seoul event space rental 50 people hourly price Gangnam
7. 코엑스 회의실 대관 요금 컨퍼런스룸 300
8. DDP 동대문디자인플라자 대관 요금 디자인랩 신청
9. 스페이스쉐어 강의장 회의실 가격 시간당 대관
10. 한국컨퍼런스센터 강남 대관 요금 세미나실 정원
11. 코엑스 컨퍼런스룸 대관료 1일 사용료 홈페이지
12. SETEC 세텍 전시장 컨벤션홀 대관료 요금
13. 마포구 공공시설 대관 회의실 세미나실 신청 요금
14. 성동구 시설 대관 다목적실 회의실 요금 신청 성수
15. KT&G 상상마당 홍대 라이브홀 대관 요금 수용인원
16. 노들섬 공간 대관 라이브하우스 다목적홀 요금
17. 프론트원 Front One 마포 서울창업 공간 대관 요금
18. 경기창조경제혁신센터 판교 대관 회의실 요금 신청
19. site:eshare.go.kr 서울 강당 다목적실 50명 이용요금
20. 몽상공간 문래 대관 요금 수용인원
21. 전경련회관 컨퍼런스센터 여의도 대관 요금 회의실
22. 서울창업허브 공덕 대관 강의장 요금 신청
23. 시민청 대관 신청 공간 요금 수용인원 서울시청 지하

## District sweep

- **Jung-gu / Euljiro** — queries 8, 23 → DDP Design Lab (3 rooms recorded), 시민청 (30-person rooms, below brief), 을지로 district halls (no operator rate page)
- **Gangnam** — queries 1, 2, 7, 9, 10, 11 → COEX meeting rooms (2 recorded), COCOC (2 recorded), SpaceShare Samsung (1 recorded), Gangnam district 유휴공간 (fee table image-only, excluded)
- **Seocho / Gangnam station** — query 2 → COCOC
- **Seongsu** — queries 3, 14 → 성동구 자치회관 halls (weekday-only rentals, excluded), 성공 스페이스 (recorded, no fee published), 성수한옥 (site unreachable)
- **Hongdae / Mapo** — queries 15, 17, 22 → KT&G 상상마당 (recorded), 서울창업허브 공덕 (client-rendered list, no capture), 프론트원 (DNS failure — front1.kr now redirects to D.CAMP)
- **Jongno / Daehak-ro** — query 19 → 마로니에공원 다목적홀 (recorded)
- **Yeouido** — query 21 → FKI Tower conference centre (no public rate page; page captured as a redirect shell only, nothing carried)
- **Jamsil** — covered by the general Seoul queries; no Jamsil operator rate page surfaced (롯데월드타워 event spaces are inquiry-only)
- **Mullae** — query 20 → 몽상가들 스페이스 (recorded; only the sub-room rate is published)
- **Pangyo (Bundang)** — query 18 → 경기창조경제혁신센터 (2 rooms recorded)
- **Itaewon / Yongsan** — queries 16, 23 → 노들섬 (2 rooms recorded); Itaewon itself returned only aggregator listings
- **Gwanak** — query 19 → 관악청년청 다목적강당 (50 persons, 30,000 KRW) reviewed and dropped: no geocoder returned a building-level point, so the coordinate would have been wrong-district

## Platform lane (registered platform, opened and closed)

- **Space Cloud (space-cloud, active in `references/venue_platforms.json`)** — opened with four listing captures (`spacecloud_48685.html`, `sc_82926.html`, `sc_56454.html`, `sc_78369.html`). Disposition: **closed, nothing carried**. The platform publishes capacity, price and amenities, but withholds the exact address until booking ("자세한 주소는 예약 확정 후 예약 내역에서 확인할 수 있습니다"), so no platform-only record can carry a real address or a geocoded coordinate pair.
- Aggregators seen and not used as evidence: shareit.kr, spacecloud listings via search, naver blogs, junkangworld, platformdodam, chrisandpartners, event-us.

## Retained — 16 prior rooms from 2026-11-28 (current USD recomputed from ECB 2026-12-31 in `venues.raw.json`)

- 1. DDP 디자인홀 (110) — 3,256,000 KRW/day — USD 2,451.16
- 2. DDP 잔디사랑방 (150) — 2,988,000 KRW/day — USD 2,249.40
- 3. DDP 서울-온 화상스튜디오 (80) — 2,651,000 KRW/day — USD 1,995.71
- 4. 한국컨퍼런스센터 대강당 (160 max; 2026-11-28 capture printed 170) — 2,420,000 KRW/9h package — USD 1,821.81
- 5. 한국컨퍼런스센터 컨퍼런스룸 A (54) — 176,000 KRW/h × 8 — USD 1,060.00
- 6. COEX 컨퍼런스룸 300 (300) — unpublished — null
- 7. COEX Studio 159 (100) — unpublished — null
- 8. 경기창조경제혁신센터 대회의실 (68) — 264,000 KRW/day — USD 198.74
- 9. 경기창조경제혁신센터 국제회의장 (540) — 2,640,000 KRW/day — USD 1,987.43
- 10. 마로니에공원 다목적홀 (100) — 30,000 KRW / 2 h = 15,000 KRW/h × 8 h = 120,000 KRW — USD 90.32
- 11. 몽상가들 스페이스 서브 세미나룸 (70) — 55,000 KRW/h × 8 — USD 331.20
- 12. 노들섬 라이브하우스 (456) — 4,000,000 KRW/weekend — USD 3,011.25
- 13. 노들섬 노들라운지 (capacity unpublished) — 1,346,000 KRW/weekend (unverified on 2027-01-01 refresh) — USD 1,013.29
- 14. KT&G 상상마당 홍대 라이브홀 (185 seated, filled in refresh) — 2,420,000 KRW weekend 10-hour (filled in refresh) — USD 1,821.81
- 15. 스페이스쉐어 삼성역센터 컨퍼런스 B룸 (60) — 900,000 KRW/day (filled in refresh) — USD 677.53
- 16. 성공 스페이스 (110) — unpublished — null

(The scorer's canonical `venues.shortlist.json` is the authority for ranking; 7 additional rooms were added in the 2027-01-01 refresh below, for 23 rooms total.)

## Reviewed and excluded (with reason)

- **성동구 자치회관 다목적실 (성수1가제1동 30, 성수2가제1동 50, 용답동 50)** — the 용답동 record states weekend and public-holiday rentals are not accepted; the same 자치회관 pattern applied to the other two, so a Saturday event cannot be booked. Excluded rather than recorded as shortlist-ready.
- **관악청년청 다목적강당 (50, 30,000 KRW, 120-240 minutes)** — right size and price, but no geocoder returned a building-level point for 남부순환로 1759 (Nominatim returned a street centroid in a different district, and Overpass answered HTTP 400 on the name search).
- **마포구청 시청각실 (80)** — the 구청 page's fee table is not rendered in the captured HTML, and the only figures found came from a public-data aggregator, which is not acceptable final evidence.
- **서울창업허브 공덕 대강당 (200)** — the rental list is client-rendered; the room rows (including the 200-person 대강당) are not in the HTML and therefore not capturable.
- **SETEC 컨벤션홀 / 세미나실 1-3 (362 / 189 m²)** — the facility pages give areas but the fee table and capacities are rendered by script; no rate or headcount could be captured, and the venue is a convention-scale hall.
- **시민청 (서울시청 지하)** — rooms cap at about 30 persons, below the brief.
- **FKI 타워 컨퍼런스센터 (여의도)** — no public rate page; the site answered a JavaScript shell.
- **프론트원 / D.CAMP 마포** — front1.kr no longer resolves and redirects to D.CAMP; no rental rate published.
- **성수한옥** — TLS connection failed on two host forms; no capture, so nothing carried.
- **강남구 유휴공간 다목적강당 (80석, 143,000원/2시간)** — the list page carries the address and the fee only outside the rendered HTML (fee rows are images).
- **SpaceShare 서울중부센터 토파즈홀 (70) / 을지로입구 넥서스홀 (120)** — the centre's fee tables are published only on a Naver blog and in date-selected booking widgets, not on a static page.

## Open items carried to the reviewer (current 2027-01-01 bundle)

1. Three records have no published room-hire price (COEX 컨퍼런스룸 300, COEX 스튜디오 159, 성공 스페이스); each carries a `cost_unknown` question, and none has been estimated. The previously unknown prices at KT&G 상상마당 홍대 라이브홀 and 스페이스쉐어 삼성역센터 컨퍼런스 B룸 were filled from 2027-01-01 captures (see below).
2. One record has no published headcount (노들섬 노들라운지; capacity '행사 운영에 따라 상이', site unreachable on 2027-01-01). The previously unknown capacity at KT&G 상상마당 홍대 라이브홀 was filled as 185 seated from `captures/venue_sangsangmadang_matrix.html`. COEX CR300's 300 figure comes from a generic 남 3F room range (20-300) and is flagged as an assumption in `verification_questions`.
3. Station-to-venue step-free transit details are not printed for district/public venues; station names are asserted only where captured, with explicit gaps recorded in `reviewed-inputs.json`.
4. DDP and 노들섬 both publish 10:00 openings, so neither can serve a 09:00 start; this is recorded as an availability question, not smoothed over.
5. Accessibility is unknown at all 23 rooms, food-delivery and alcohol policies are unprinted at most rooms, and April-2027 room-level calendars are not published; all are recorded in `evidence.checks` and `reviewed-inputs.json` `declared_gaps`.



## 2027-01-01 April-2027 refresh additions

Method: live web searches and 54 distinct HTTP 200 page captures fetched into `captures/` with extracted
text in `captures_src/`; every new coordinate comes from a saved Nominatim response in `captures/`.
All USD values in `venues.raw.json` are recomputed from ECB 2026-12-31 (1 EUR = 1.0585 USD,
1 EUR = 1406.06 KRW; 1 KRW = 1.0585 / 1406.06 = 0.0007528128 USD), recorded verbatim in `fx_evidence_2027-01-01.md`.

### New rooms (7, central districts)

1. 대한상공회의소 상공회의소회관 — 지하2층 중회의실A (96 seats, 1,800,000 KRW full day, USD 1,355.06) — `captures/venue_korcham_rent.html`, `captures/geo_korcham3.json`.
2. 상공회의소회관 — 중회의실B (80 seats, 1,400,000 KRW full day, USD 1,053.94) — same captures.
3. 상공회의소회관 — 소회의실3 (42 seats, 1,000,000 KRW full day, USD 752.81) — same captures.
4. 스페이스쉐어 을지로입구센터 — 인사이트1 (54 seats, 1,100,000 KRW full day, USD 828.09) — `captures/venue_spaceshare_euljiro_pricing.html`, `captures/geo_euljiro51.json`.
5. 스페이스쉐어 을지로입구센터 — 인사이트2 (60 seats, 1,200,000 KRW full day, USD 903.38) — same captures.
6. 스페이스쉐어 을지로입구센터 — 넥서스2 (80 seats, 1,600,000 KRW full day, USD 1,204.50) — same captures.
7. 스페이스쉐어 삼성역센터 — 컨퍼런스C룸 (64 recommended / 80 max, 900,000 KRW full day, USD 677.53) — `captures/venue_spaceshare_samsung_rooms.html`, `captures/geo_spaceshare_samsung.json`.

### Existing-room price and capacity refresh

- KT&G 상상마당 홍대 라이브홀: `captures/venue_sangsangmadang_matrix.html` prints 185 seated / 400 standing
  and 2,420,000 KRW weekend 10-hour rate (USD 1,821.81); `captures/venue_sangsangmadang_bandboom.html`
  cross-checks capacity and rates. This fills the previously unknown capacity and one unknown price.
- 스페이스쉐어 삼성역센터 컨퍼런스B룸: `captures/venue_spaceshare_samsung_rooms.html` prints
  60 recommended / 80 max and 900,000 KRW full day (USD 677.53), filling one unknown price.
- COEX 2027 availability: `captures/coex_2027_rental_notice.html` prints H1 2027 (Jan-Jun) meeting-room
  applications opened 2026-07-01 09:00 with 2027 rates pending; `captures/coex_rental_policy_2026.pdf`
  and `captures/venue_coex_lease_info.html` print no per-room conference rate, so COEX CR300 and
  Studio 159 remain price-unknown.
- 성공 스페이스: `captures/venue_seonggong_news.html` prints only a 15,000 KRW individual coworking
  day pass, not a meeting-room rate; remains price-unknown.
- 노들섬 라이브하우스 / 노들라운지: `nodeul.org` unreachable on 2027-01-01 (curl rc 7, Jina
  ERR_CONNECTION_REFUSED, Wayback HTTP 429); prior figures retained as unverified, capacity still unknown.

### Coordinate provenance

12 distinct saved Nominatim responses in `captures/` source all 23 room coordinates; 0 unsourced pins
(`reviewed-inputs.json`, `platform_manifest.json`), with precision tiers per pin: 6 building-level responses source 12 rooms plus 1 shared-complex POI for 노들라운지, 3 different-POI responses source 6 rooms (COEX restaurant, MongSang hairdresser, Euljiro convenience store), 1 road-level street sources 2 rooms, and 1 road segment and 1 park centroid source 1 room each. Korcham uses `captures/geo_korcham3.json`
("대한상공회의소, 서소문로12길, 서소문동, 소공동, 중구, 서울특별시, 04513, 대한민국"), and SpaceShare Euljiro uses
`captures/geo_euljiro51.json` ("CU 내외빌딩점, 51,, 을지로, 을지로2가, 명동, 중구, 서울특별시, 04539, 대한민국"),
taking the address verbatim from the saved geocoder response rather than listing prose.

### Failed or excluded captures

`captures/venue_sangsangmadang_sportsboy.html` (HTTP 403), `captures/event_coffeeexpo2027.html`
(curl rc 6), `captures/nodeul_lounge.html` (HTTP 0/404, removed), `captures/sd_facility_list.html`
(curl rc 60), initial AIEXPO/PAI attempts (HTTP 0/rc 92, recovered with no User-Agent). See
`source_uncertainty_notes.md` and `fetchlog_all.json`.
