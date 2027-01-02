# Source uncertainty notes — Seoul 2027 R1 refresh (2027-01-01)

1. **COEX Conference Room 300 and Studio 159 prices remain unknown.** The official 2027 notice
   (`captures/coex_2027_rental_notice.html`) states H1 2027 availability and that contracts are made
   at the 2026 rate pending 2027 rate finalisation; `captures/coex_rental_policy_2026.pdf` and
   `captures/venue_coex_lease_info.html` print no per-room conference rate. A third-party search snippet
   quoted 6,300,000 KRW/day for Studio 159 but the page could not be fetched, so no figure is asserted.
   COEX CR300 300-person capacity is a generic 남 3F room range (20-300), not a printed room capacity;
   kept as lead with the assumption flagged in `verification_questions`.
2. **성공 스페이스 room-hire fee remains unknown.** `captures/venue_seonggong_news.html` prints
   "이용권 1일권 1만 5천 원" for an individual coworking day pass, not a meeting-room hire rate.
   The 110-person capacity in `venues.raw.json` comes from the earlier `sd.go.kr` booking row, and its
   coordinate is a road-segment point for 왕십리로 135, not a mapped building (`captures/geo_seonggong.json`).
3. **노들섬 노들라운지 could not be re-verified.** Direct curl to `https://nodeul.org/facility/nodeul-lounge/`
   returned HTTP 0 (curl rc 7) on 2027-01-01; Jina proxy reported `net::ERR_CONNECTION_REFUSED`; Wayback
   returned HTTP 429. The prior 2026-11-28 figures (1,346,000 KRW weekend, 10:00-21:00 summer) are retained
   in `venues.raw.json` but explicitly marked unverified on refresh; capacity remains 0/unknown because the
   page says "수용인원 행사 운영에 따라 상이". The `nodeul_lounge.html` capture was removed after the
   failed refresh and is NOT listed as 2027-01-01 evidence. `captures/nodeul_livehouse.html` and
   `captures/nodeul_rent_guide.html` from 2026-11-28 remain on disk.
4. **Blocked / failed captures excluded from evidence**: `venue_sangsangmadang_sportsboy.html` (HTTP 403),
   `event_coffeeexpo2027.html` (curl rc 6), `nodeul_lounge.html` (HTTP 0/404), `sd_facility_list.html`
   (curl rc 60), initial AIEXPO/PAI attempts (HTTP 0 / rc 92, later recovered with no User-Agent).
   Zero-byte destinations are unlinked by `w_fetch.py`. `captures/INDEX.md` marks the retired
   `nodeul_lounge.html` line as removed and superseded by this note, and lists every file in `captures/`.
5. **Accessibility, food delivery, alcohol and transit**: no captured page prints a complete set for any
   room. All 23 rooms carry an `accessibility` material verification question, and flat `evidence.checks`
   records `unknown` where unprinted. SpaceShare Samsung rooms print `음식물반입비 10만원` and in-house
   catering; Korcham prints LSC푸드 contact; MongSang prints catering from 10,000 KRW/person. Ten rooms
   print a station name with a source capture in `evidence.checks.transit`; the other 13 carry the explicit
   `location` verification question kind. Different-POI / road-level Nominatim responses (COEX, COCOC,
   MongSang, Euljiro, Seonggong, Marronnier) are labelled with precision tiers in `reviewed-inputs.json`.
6. **April 2027 room calendars** are not published in any captured source; every room has an explicit
   April-2027 availability question. No date is recommended.
7. **Community captures** date from 2026-11-28; they were reframed to the canonical `community` schema
   without asserting new 2027 activity, and each retains a real group/contact URL and its capture.
