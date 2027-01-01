# Venue discovery log — Busan 2027

Access date **2026-12-30**. Sources read in Korean and English. Work root `~/repo_dev/coe-events`, research only.

## Lanes opened

- Web search in Korean and English for Busan 50-person seminar / party-room / hotel rentals across Seomyeon/Bujeon, Haeundae/Centum, Gwangalli/Suyeong and Busan Station/Jung-gu (and Yeongdo / BIFC as adjacent).
- Direct HTML capture of SpaceCloud (`www.spacecloud.kr/space/<id>`), Modlounge, Spurban, CKL Busan, Central Hotel, Jung-gu Youth Hall and F22 BIFC; normalized text saved as `captures/<slug>.txt` with HTTP status in `fetchlog_all.json`.
- Photon geocoder saved responses (`captures/geo/*.json`).
- ECB daily FX XML (`captures_src/fx_ecb_latest.xml`).

## Records by cluster (`venues.raw.json` + `venues.shortlist.json`)

- Busan Station/Jung-gu: 6 rooms, 2 shortlist_ready, 4 lead, 0 eligible, 3 distinct saved geocoder captures.
- Busan Station/Jung-gu (Yeongdo, across the bridge): 1 rooms, 0 shortlist_ready, 1 lead, 0 eligible, 1 distinct saved geocoder captures.
- Gwangalli/Suyeong: 6 rooms, 3 shortlist_ready, 3 lead, 0 eligible, 4 distinct saved geocoder captures.
- Haeundae/Centum: 6 rooms, 1 shortlist_ready, 5 lead, 0 eligible, 3 distinct saved geocoder captures.
- Other/adjacent (Nam-gu BIFC): 2 rooms, 1 shortlist_ready, 1 lead, 0 eligible, 1 distinct saved geocoder captures.
- Seomyeon/Bujeon: 6 rooms, 6 shortlist_ready, 0 lead, 0 eligible, 4 distinct saved geocoder captures.
- Seomyeon/Bujeon (Beomcheon, Busanjin-gu): 1 rooms, 0 shortlist_ready, 1 lead, 0 eligible, 1 distinct saved geocoder captures.
- Seomyeon/Bujeon (Yangjeong, Busanjin-gu): 1 rooms, 1 shortlist_ready, 0 lead, 0 eligible, 1 distinct saved geocoder captures.
- Total: 29 rooms, 14 shortlist_ready, 15 lead, 0 eligible, 18 distinct saved geocoder captures, 0 unsourced.

## Rules applied

- Every coordinate comes from a saved geocoder response, or the pin is marked unsourced; listing street text is never used for a coordinate.
- Every number in prose equals what the JSON and captures contain; each asserted count names its file.
- A claim with no capture behind it is written as `unknown` with a verification question.
- Catering, food delivery and alcohol are three separate yes/no/unknown checks per room.
- School-break and public-holiday rows are copied verbatim from `school_holidays-3b72deae.json`; no date is recommended.
