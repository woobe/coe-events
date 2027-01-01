# Community discovery log — Busan 2027

Access date **2026-12-30**. Sources read in Korean and English. 6 records written, every one with a real group/contact URL and its saved capture; canonical `validate_schema.py community` exit 0 (6 rows).

## Lanes opened

- Korean and English web search for Busan AI, Web3/blockchain, data and startup communities.
- Direct HTML capture of SouthBridge (`southbridge.kr`), AI클럽 (`aiclub.kr`), BusanStartups and Busan Operators Community (Meetup), Busan Blockchain Meetup (`busanblockchainmeetup.tmcowork.com`) and 애사모 (Inflearn study page).
- Required event-source checks: Miragather (JS shell), AI Tinkerers all_cities (zero "Busan"), Decentralized AI Days Luma calendar (no dated event).

## Records (`communities.raw.json`)

1. SouthBridge (사우스브릿지) — contact: https://southbridge.kr/ — capture: `captures/community_southbridge.html`.
2. AI클럽 부산 커뮤니티 — contact: https://www.aiclub.kr/ — capture: `captures/community_aiclub_www.html`.
3. BusanStartups — contact: https://www.meetup.com/busanstartups/ — capture: `captures/community_busanstartups.html`.
4. Busan Operators Community — contact: https://www.meetup.com/busan-operators-community/ — capture: `captures/community_busan_operators.html`.
5. Busan Blockchain Meetup — contact: https://busanblockchainmeetup.tmcowork.com/ — capture: `captures/community_busan_blockchain.html`.
6. 애사모 부산 AI 실전 활용 스터디 — contact: https://www.inflearn.com/studies/1599026/부산-ai-실전-활용을-위한-4주-집중-스터디-애사모 — capture: `captures/community_aesamo.html`.

## Declared gaps

- Two groups print stale activity: `BusanStartups` latest printed past event 2019-05-30; `애사모` Inflearn study dated 2025-05-24. Both carry `needs_human_verify: true` and a verification question; no 2027 activity is asserted.
- `Busan Blockchain Meetup` timeline ends at 2024 and prints "RSVP ended :)"; no 2025–2027 dated meetup is printed.
- `Busan Operators Community` prints "Sat, Dec 12" without a year; 2027 status is unknown.
- `AI클럽` Busan community prints a 2026-10-17 in-person seminar in Busan, but no 2027 schedule; SouthBridge prints a 2026 preparation note, not a 2027 calendar.
- No generic `luma.com/` or `meetup.com/` root is used as a contact route.
