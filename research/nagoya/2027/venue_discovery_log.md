# Venue discovery log — Nagoya (nagoya-jp) 2027

Access date **2026-12-30**. Sources read in Japanese and English. Work root `~/repo_dev/coe-events`, research only. No date is recommended.

## Lanes opened

- Operator venue sites and official booking/price pages (TKP貸会議室ネット, タイムオフィス名古屋, イオンコンパス名古屋駅前会議室, リファレンス名古屋栄, 中日ホール＆カンファレンス, アイミックレンタルスペース, ショップカウンター, 千代田ヴィレッジ, MIRAIE LEXT HOUSE NAGOYA, imy会議室, 名古屋都市センター): the only lane that produced priced room records.
- Saved geocoder responses (`captures/geo/*.json`, Nominatim): 17 files saved, 16 with numeric lat/lon, 1 (`garage_nagoya.json`) with no result; 12 distinct files used by the 28 scored records.
- Third-party listings (Kaijosearch 50, meetingnavi): checked for context; no third-party price figure was used as a venue rate.
- Blocked/dead lanes recorded in `fetchlog_all.json` (122 rows total: 111 `captures/` + 11 `captures_src/`): 13×403 (`kashispace_chikusa`, `kashispace_kanayama`, 5 community pages, 3 miragather event-source pages + their text extracts), 8×404, 3×000 DNS (`nagoya_ic`, `jptower_nagoya`, `voltage_nagoya`), 1×202.

## Records by cluster

Counts from `venues.raw.json` and `venues.shortlist.json` (0 eligible / 0 shortlist_ready / 28 lead):

- Meieki (Nagoya Station 名駅): 8 records — 8 lead; 3 distinct geo captures (`tkp_ekimae.json`, `timeoffice.json`, `aeon_ekimae.json`).
- Sakae (栄): 8 records — 8 lead; 3 distinct geo captures (`tkp_sakae.json` shared by the 4 TKP名古屋栄 rooms, `reference_sakae.json`, `chunichi_hall.json`).
- Osu / Kamimaezu (大須・上前津): 5 records — 5 lead; 4 distinct geo captures (`imic_kamimaezu.json`, `shopcounter_osu.json`, `chiyoda_village.json`, `miraie_fujimicho.json`).
- Kanayama / Chikusa (金山・千種): 7 records — 7 lead; 2 distinct geo captures (`imy_chikusa.json`, `nup_kanayama.json`).
- Total: 28 records, 12 distinct saved geocoder captures, 28 sourced rooms, 0 unsourced rooms.

## Rules applied

- Every coordinate comes from a saved geocoder response, or the pin is marked unsourced; no pin was invented.
- Every number in prose equals what the JSON and captures contain; asserted counts name their file.
- A claim with no capture behind it is written as unknown.
- Catering, food delivery and alcohol are three separate yes/no/unknown checks per room (`venues.raw.json`).
- Hourly rates are converted at the 8-hour fallback window using ECB 2026-12-29 (`fx_evidence_2026-12-30.md`); day/package figures are not converted as hourly rates.
- School-break spans are copied verbatim from the named registry edition (`holiday_2027.json`), never from prose.
- Never recommend a date.

## Separated (not in scored set)

- TKPガーデンシティPREMIUM名古屋新幹線口 (`venues.holds.json`, `status: unknown`): no 2027 availability established; kept separate, not asserted closed.
- TKP名古屋駅前カンファレンスセンター 5A (`venues.holds.json`, `status: held_out`): prints `177名` (school) / `202名` (theater) in `captures/tkp_ekimae_5A.txt`; held out as oversized for the ~50-person brief, not asserted closed.

## Declared gaps

1. 28 of 28 rooms withheld in photos (`photos.raw.json`); no operator image naming any room was downloaded.
2. 0 confirmed closures in `venues.closed.json` (empty array); 2 separated holds in `venues.holds.json`.
3. 1 of 28 rooms (MIRAIE LEXT HOUSE NAGOYA) prints no rental price.
4. 3 of 28 rooms have `event_window_status: unknown` (中日ホール Room 1 and Room 3, MIRAIE LEXT HOUSE NAGOYA).
5. 7 of 28 rooms have `screen_status: unknown` and 5 have `wifi_status: unknown`; 23 of 28 have `recording_suitability: unknown` (5 `confirmed_good`: 4 imy会議室 rooms and ショップカウンター 大須).
6. Capacity assumption flagged for 名古屋都市センター 第1/2/3会議室 (50 printed only as theater capacity) and unknown for ショップカウンター 大須.
7. 4 of 28 rooms list no transit station (`transit_station: null` in `venues.raw.json`: Reference Sakae SK908/SK902 and アイミック 上前津 4F/3F); see `source_uncertainty_notes.md`.
