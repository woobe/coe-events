# Source uncertainty notes — Nagoya (nagoya-jp) 2027

Access date **2026-12-30**. What is weak, what is inferred, and what a reader should not conclude. No date is recommended.

## 1. Geocoder responses

- **12 distinct saved geocoder captures** back all **28 sourced rooms** (`venues.raw.json` `evidence.geo_capture`, `captures/geo/*.json`, `reviewed-inputs.json` `venue_coordinates`), **0 unsourced rooms**. Two rooms sharing one building capture count once as a distinct capture.
- 17 geo files exist; `captures/geo/garage_nagoya.json` returned no result and is unused. Precision is building, landmark or neighborhood/station tier only: the address field is taken from the saved geocoder `display_name`, not from listing text, so house numbers may differ from operator pages.

## 2. Prices and rates

- Only FX basis: ECB `<Cube time='2026-12-29'>` in `captures_src/fx_ecb_latest.xml` (EUR 1 = USD 1.0662, EUR 1 = JPY 173.57, 1 JPY = USD 0.00614277). All 27 numeric `estimated_cost_usd` figures in `venues.raw.json` equal `cost_local_amount × 0.00614277`; details in `fx_evidence_2026-12-30.md`.
- Hourly rates are nominal 8-hour estimates, not all-in quotes and not 12-hour 09:00–21:00 quotes. 中日ホール charges per 3-hour block (`48,000円/3h～`, `25,000円/3h～`), 名古屋都市センター per daypart (`48,400`/`51,700` for 全日 9:00–21:00), ショップカウンター 大須 `32,000円／8時間(10:00~18:00)` and 千代田ヴィレッジ `8時間通しでも26,400円` — none is an hourly rate.
- MIRAIE LEXT HOUSE NAGOYA has `cost_basis: unknown` with no printed rental price on the operator page or captured Kaijosearch 50 listing.
- NGK2027S admission fees in `captures/comm_ngk2027s.txt` (昼の部 無料 / 夜の部 社会人 4,000円・学生 1,000円) are event admission fees, not room rates.
- 10% consumption tax and 2027 availability are not confirmed; all priced records carry material or soft verification questions.

## 3. Capacity and access

- 名古屋都市センター 第1/2/3会議室 print 50 only as シアター capacity (30 口の字) in `captures/nup_price.txt`; a 50-person seated classroom capacity is an assumption, flagged in `evidence.capacity_assumption_flag` with a material `capacity` verification question, never stated as printed.
- ショップカウンター 大須 prints no capacity: `capacity_comfortable: 0`, `capacity_basis: unknown`, material `capacity` question.
- Accessibility is printed only for TKP名古屋駅前 and TKP名古屋栄 (バリアフリー / エレベーター3基以上 in `captures/tkp_ekimae.txt` and `captures/tkp_sakae_access.txt`); ショップカウンター 大須 prints エレベーター, トイレ and the 7F location (`captures/shopcounter_osu.txt`) but not step-free route or accessible toilet. All rooms that print nothing carry a material `accessibility` question and a declared gap.
- Transit is null for 4 rooms (Reference Sakae SK908/SK902 and アイミック 上前津 4F/3F); the other 24 carry a station plus a saved capture citation in `evidence.research_fields.transit_evidence`.
- Sourced event windows: 23 `allows_to_6`, 2 `allows_to_5`, 3 `unknown` (中日ホール Room 1 and Room 3, MIRAIE LEXT HOUSE NAGOYA).

## 4. Holidays and registry

- Registry edition **`school_holidays-38ca6ba5.json`** (sha256 `38ca6ba5a93a3c8d502e18aabb878cc81ceb4fe0eab513b744d50dbb726b2aae`) copied verbatim into `holiday_2027.json` and `reviewed-inputs.json`: `JP` 18 public_holiday rows, `JP:nagoya` 6 school_holiday rows (5 `dated_table` + 1 `authority_flagged` 2027-11-26 県民の日学校ホリデー, all `needs_human_verify: true`) and 10 coverage rows (5 attested, 5 unknown `printed_none`), 0 substitute_workday rows.
- All 6 `JP:nagoya` school rows need human verification of the host school type. Spring break differs by school type: 2027-03-25..2027-04-05 for kindergartens/elementary/junior high/special-needs (`JP-NAG-SCH-02`) vs 2027-03-21..2027-04-04 for full-time and part-time city high schools (`JP-NAG-SCH-03`).
- 2027-11-26 県民の日学校ホリデー is `authority_flagged` from a Board of Education 協議題 whose meeting result is 「ー」, not a certified school-calendar decision.
- Ledger conflict: task-start ledger 156 scopes / 806 rows (`ledger_revision: 2`, edition `school_holidays-38ca6ba5.json`); observed during generation 158 scopes / 845 rows (`ledger_revision: 2`, edition `school_holidays-2212bf5f.json`, sha256 `2212bf5f7def81bff42131f3e2731b35c8333c39912ab8cf4ed586407119331d`). `JP` and `JP:nagoya` rows are identical in both editions. No registry file was edited.

## 5. Events and required event sources

- `miragather.com`, `miragather.com/?tab=side` and `miragather.com/ai` returned **403 Cloudflare challenge** pages (`captures_src/miragather_root.txt`, `miragather_side.txt`, `miragather_ai.txt`) — challenge shells, not evidence.
- `aitinkerers.org/all_cities` (`captures_src/aitinkerers_all.txt`) is a 200 challenge/JS shell with 0 occurrences of "Nagoya"; `luma.com/decentralized_ai_events?period=past` (`captures_src/luma_past.txt`) is a 200 JS shell with no dated 2027 event text. Recorded as such, not counted as evidence.
- **5** organiser-dated 2027 events come from their own organiser pages (`events_2027.json`, `captures/event_japanit.html`, `event_sfe2027.html`, `event_accc.html`, `ayc_meetup.html`, `comm_ngk2027s.html`).
- ACCC 2027 venue conflict: page title says 「ACCC 2027 - Aichi Sangyo University Kanayama Campus, Japan」 while the body says 「at Nagoya Congress Center」; both lines are quoted whole and the conflict is flagged rather than resolved. Japan IT Week Nagoya 2027 and ACCC 2027 print no daily event hours.
- Chunichi Hall Room3 notice 「中日ビル5F 漏水に伴う足場設置のお知らせ」 (2026-10-21, `captures/chunichi_hall.txt` line 195) has a truncated period on the captured homepage; confirm before any date selection.
- NGK2027S prints 「（時間は多少前後する可能性があります）」; its 12:00–21:00 window is organiser-printed but provisional.

## 6. Photos and blocked lanes

- `photos.raw.json` withholds all 28 rooms (`empty_state_reason: no_downloaded_room_photo`), each with 4 `view_kinds_needed` (exterior, room_wide, screen_wall, access_route); 0 room photographs were downloaded.
- `fetchlog_all.json` (122 rows = 111 `captures/` + 11 `captures_src/`) preserves every attempt verbatim, including 13×403, 8×404, 3×000 DNS and 1×202; none of those pages is counted as claim evidence.
