# Evidence summary — Taipei 2027, Run A

Access date for every source: **2026-12-02**. Work root `~/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no registry edit, no memory-bank edit. Currency TWD, converted at a dated reference rate to USD.

## 1. What was produced

- `venues.raw.json` — **23 live venue records across 11 venue families** (TICC/TAITRA, TWTC, GTB, SPACECO, Evergreen ICC, HKXF, GIS NTU, CHT, TAITRA Nangang, Songshan Cultural Park, Marriott/W Taipei), schema 2.4, validated (`PASS: venues.raw.json is valid [venue]`), **23 of 23 with a numeric coordinate that equals a coordinate in the saved geocoder response for that venue or building** (20 building/named-venue matches, 3 street-level pins; 12 Nominatim responses plus one Photon fallback).
- `venues.shortlist.json` — scorer output: **0 eligible / 20 shortlist_ready / 3 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **0 records**, with a declared gap: no operator page in the set states a closure.
- `communities.raw.json` — **8 records**: 3 active, 4 intermittent, 1 dormant; **8 of 8 carry a public contact route**; no record claims co-host openness.
- `calendar_conflicts.json` — **3 organiser-dated 2027 rows**: two `related` (COMPUTEX TAIPEI, Smart City Summit & Expo) and one `major_other` logistics row (BIO Asia-Taiwan). Validated as one array.
- `photos.raw.json` — **10 verified operator images across 8 rooms**; 15 rooms have no identifying image and are listed in `rooms_without_image`.
- `city_input.json`, `reviewed-inputs.json`, `fx_evidence_2026-12-02.md`, `holiday_2027.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.
- `captures/` — **126 files**: 113 at the captures root (every cited page and PDF, a text extract beside each, the FX file and `INDEX.md`) plus 13 geometry responses in `captures/geo/` (12 Nominatim responses plus one Photon fallback). `INDEX.md` maps file to URL and closes the refused lanes.

Cluster spread: **Xinyi 7** (TICC 201A, TICC 105, TICC 4F 雅軒, TICC 101A/D, TWTC A+, GTB 市府中心, W Taipei), **Zhongshan/Zhongzheng 5** (SPACECO 多功能展演廳, SPACECO 大會議室, Evergreen 1006, Evergreen 1002, Evergreen 1005), **Da'an 5** (華岡大安 合併大空間, GIS 亞歷山大廳, GIS 拉斐爾廳, GIS 蘇格拉底廳, CHT 2F 會議廳), **Songshan/Nangang 6** (Nangang 601, 602, 603, 401, 702/703, 松山文創 多功能展演廳). **Neihu 0** — see gaps.

## 2. Real yield, and why it looks like this

Taipei is a **printed-price public-hall market with an enquiry-only hotel and foundation layer**.

- **Price is printed widely.** **18 of 23** records carry a printed TWD rate: four TICC rooms at NT$15,000-18,500 per four-hour session, TWTC A+ at NT$17,000 per session, GTB 市府中心 at NT$10,500 half-day / NT$21,000 full day / NT$15,750 evening (tax-inclusive), five Nangang rooms at NT$1,250-4,250/hour, three GIS halls at NT$7,000-19,000 per session, two SPACECO halls at NT$2,000-3,000/hour, 華岡's combined space at NT$1,880/hour, and CHT's 2F hall at NT$15,000/day. The other **5** print no amount and carry a `cost_unknown` question. Cost alone never demotes a record: the three leads fail on capacity or scale, not on price.
- **The priced set is far under budget.** The printed unit prices run from **NT$1,250/hour (USD 37.99)** to **NT$21,000 per full-day session (USD 638.22)**. No printed price approaches the USD 5,000 soft budget.
- **Capacity clusters near the brief.** **16** records are seated configurations, **13** of them between 45 and 120; three are larger (GIS Socrates 145, Evergreen 1002 165, Nangang 702/703 180). **6** are operator claims (`venue_claim`) and **1** (Songshan Cultural Park) prints floor area only. Only W Taipei's 800-guest ballroom is an order of magnitude above target.
- **Evening access is often printed.** **16** records print a session or closing time at or after 21:00, including TICC's 18:30-22:30 session, Nangang's night rate to 22:00, GIS sessions to 21:30 and 華岡's weekday 09:00-21:00 interval. 華岡 is the only record whose printed weekday hours cover the preferred 09:00-21:00 window; no page prints a 12-hour hire tariff or package.
- **Alcohol is a licensing question and the pages stay silent.** Every one of the 23 records is `unknown`: no captured venue or caterer page states that a hired room may serve or sell alcohol. No hotel bar is read as a yes.
- **Food rules are partly printed.** TICC forbids bringing tea, snacks and boxed meals; its 4 records are `in_house_only` and infer delivery as not permitted from that printed 禁止自帶 rule (no explicit delivery rule is printed). GTB and W Taipei offer in-house or order-in catering (2 `in_house_available`); SPACECO and 華岡 leave food to the hirer (3 `outside_allowed`); 14 are `unknown`.
- **Technical readiness is partial.** Screen is confirmed on **12** and unknown on **11**; wifi is confirmed on **4** and unknown on **19**; recording is `likely_good` on **1** (華岡, which invites hirers to bring cameras) and unknown on **22**.
- **Transit is printed by five operators.** Nine records name a station printed on the venue's own page (TICC's four rooms, GTB, SPACECO's two halls, 華岡, CHT); the other **14** carry an explicit unknown and no stop is inferred.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 20
lead: 3
top selectable: HKXF Daan Center 合併大空間 — combined classroom space (score 0.9302, tier shortlist_ready)
```

Top ten by score (from `venues.shortlist.json`):

```
0.9302  HKXF Daan Center 合併大空間 — combined classroom space     availability_unconfirmed,final_quote_required
0.8226  SPACECO 大會議室 — meeting hall (松江南京館)               availability_unconfirmed,final_quote_required,duration_unconfirmed
0.8214  SPACECO 多功能展演廳 — event hall (中山國小館)             availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7795  GTB 市府中心 會議中心 — conference centre                  availability_unconfirmed,final_quote_required
0.6943  TICC 201A — conference room                               wifi_unknown,availability_unconfirmed,final_quote_required
0.6906  TICC 101A/D — conference room                             wifi_unknown,availability_unconfirmed,final_quote_required
0.6900  TICC 105 — conference room                                wifi_unknown,availability_unconfirmed,final_quote_required
0.6900  TICC 4F 雅軒 — conference room                            wifi_unknown,availability_unconfirmed,final_quote_required
0.6665  GIS NTU Alexander Hall — conference room                  wifi_unknown,availability_unconfirmed,final_quote_required
0.6647  GIS NTU Raphael Hall — tiered classroom                   wifi_unknown,availability_unconfirmed,final_quote_required
```

The three leads are **material-gap records**: **Evergreen 1005** (printed 45 theatre, below the 50-person target and carrying a capacity question), **Songshan Cultural Park 多功能展演廳** (no printed seated capacity, so it cannot be sized) and **W Taipei Mega Room** (an 800-guest ballroom, an order of magnitude above the brief). Each stays visible with `score: null` and is never selectable.

No `eligible` tier is claimed: eligible needs confirmed screen **and** wifi **and** a sourced cost **and** no open questions. No record has all four, and every record carries an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 23
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 23/23 (20 building/named-venue, 3 street; every pin equals a coordinate in the saved geometry response)
records with a printed price or rate: 18   unpriced: 5
records naming a transit stop on their own page: 9 (from 6 captured operator sources)   explicit unknown: 14
event-window status sourced allows_to_6: 16   unknown: 7
screen confirmed: 12   wifi confirmed: 4   recording likely_good: 1
alcohol unknown: 23   food-delivery unknown: 19 / not permitted: 4
catering: in_house_only 4 / in_house_available 2 / outside_allowed 3 / unknown 14
decision_checks present (catering, food_delivery, alcohol): 23/23
over soft budget: 0
capacity basis: seated 16 / venue_claim 6 / unknown 1
communities: 8 (3 active, 4 intermittent, 1 dormant) with 8 stored contact routes
calendar rows: 3 (2 related, 1 major_other)
closed venues: 0
```

Photos (`photos.raw.json`):

```
rooms inventoried: 23
unique operator images kept: 10 (8 rooms)
rooms with >=1 verified image: 8
rooms with 0: 15
view_kind: 10 interior (each operator caption or filename names the room)
```

`view_kind` is asserted only where the operator's caption or filename identifies the room; nothing is labelled from a visual inspection.

## 5. Calendar yield

Three organiser-dated 2027 rows, each read from the organiser's own page:

- **COMPUTEX TAIPEI 2027** — 2027-06-01..04, TaiNEX 1 & 2 and TWTC. The organiser prints `Show Dates & Time:Jun 1-Jun 4, 2027, 9:30 a.m. - 5:30 p.m.` and `Venues: Taipei Nangang Exhibition Center, Hall 1 & 2 (TaiNEX 1 & 2)、TWTC`.
- **Smart City Summit & Expo 2027 (臺北智慧城市展)** — 2027-03-16..19, venue not printed. The Taipei City Government Information Bureau page prints `明（2027）年3月16日至19日臺北智慧城市展期間`. The row carries a venue question.
- **BIO Asia-Taiwan 2027** — 2027-07-27..31, TaiNEX. The organiser site prints `July 27-31, 2027` and `TaiNEX, Taipei`. This is a `major_other` logistics row only: a five-day exhibition at Nangang concentrates hotel and transport demand.

The early-year shape, recorded without ranking any week: **Lunar New Year falls on 6 February 2027** and the statutory block runs 4-10 February, so ordinary hiring is removed from that block; the 28 February Peace Memorial Day falls on a Sunday and is compensated on Monday 1 March. **No date is proposed here.**

Not recorded, and why: **SEMICON Taiwan 2027**, **COSCUP 2027**, **Taipei Tech Week 2027** and **ETHTaipei 2027** are not asserted because no organiser page with usable 2027 dates was captured — the SEMICON lane hit a Cloudflare challenge, the others were absent, undated or 404. `captures/INDEX.md` records the refused SEMICON lane. ETHTaipei's captured site publishes only its 2026 edition.

## 6. Community yield

Three active groups. **AI Tinkerers Taipei** held its kickoff on 8 October 2026 at PicCollage and is part of a 281-city network. **Taipei dbt Meetup** (2,536 members) met on 12 November 2026 (#51) at the Dcard office in Da'an and on 22 October 2026 (#50). **ETHTaipei** ran its 2026 conference on 13-14 September and prints a monthly TLDR and Featured Talk cadence, with a Telegram contact.

Four intermittent. **The AI Collective Taiwan** has a 3 December 2026 forum in Da'an and a 17 December 2026 build night in Taipei (both after the access date, so not counted as observed activity). **GDG Taipei** prints 5,449 members but no dated 2026 event in the capture. **PyData Taipei** prints 49 members and an empty event list. **Startup Grind Taipei** prints 575 members and a monthly intent but only undated virtual past events.

One dormant. **R-Ladies Taipei** (2,272 members) has no dated activity after 15 March 2025.

The honest shape: **the AI layer is young and active; the data layer has one strong monthly and two thin chapters; the Web3 layer rests on ETHTaipei; the start-up layer is a chapter without a dated local event; and the co-host route is unproven** — no captured group publishes venue-partnership language, so no co-host badge is claimed.

## 7. Holiday interaction

The registry carries the approved **TW** public layer and **TW:taipei** school layer. Public holidays that fall on candidate weekdays in 2027 (17 dates):

```
2027-01-01  Founding Day of the ROC                  Friday
2027-02-04  Little New Year (小年夜)                  Thursday
2027-02-05  Lunar New Year's Eve (除夕)               Friday
2027-02-08  Lunar New Year, third day                 Monday
2027-02-09  Lunar New Year compensatory holiday       Tuesday
2027-02-10  Lunar New Year compensatory holiday       Wednesday
2027-03-01  Peace Memorial Day compensatory holiday   Monday
2027-04-05  Tomb Sweeping Day (Qingming)              Monday
2027-04-06  Children's Day compensatory holiday       Tuesday
2027-04-30  Labour Day compensatory holiday           Friday
2027-06-09  Dragon Boat Festival                      Wednesday
2027-09-15  Mid-Autumn Festival                       Wednesday
2027-09-28  Teachers' Day                             Tuesday
2027-10-11  National Day compensatory holiday         Monday
2027-10-25  Retrocession Day                          Monday
2027-12-24  Constitution Day compensatory holiday     Friday
2027-12-31  Founding Day compensatory (for 2028)      Friday
```

**Early-year interaction.** Lunar New Year Day 1 is **6 February 2027** (Saturday). The statutory block runs **4-10 February** (小年夜 and 除夕 plus the first three lunar days, with 9-10 February compensating the weekend), so 4-10 February is a statutory closure. The 28 February holiday is a Sunday, compensated on Monday 1 March, making 27 February-1 March a long weekend. The exact business closure of small venues across the lunar period is not printed anywhere and stays unknown.

**School year (TW:taipei).** Winter break runs **2027-01-21..2027-02-10** and summer break **2027-07-01..2027-08-29**. The registry's coverage rows span 2027-01-01..01-20, 2027-01-21..02-10, 2027-02-11..06-30, 2027-07-01..08-29 and 2028-01-08..2028-06-30; the uncovered window is **2027-08-30..2028-01-07**, because the 116學年度 (2027/28) Taipei first-semester calendar was not published at the access date. The bundle does not infer a first-semester start. School breaks matter here mainly as family-travel and venue-staff availability, not as a hard closure.

## 8. Declared gaps for a reader

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **5 of 23 records print no usable price** and carry a `cost_unknown` question; 18 carry a printed TWD rate, including GTB 市府中心's tax-inclusive weekday sessions (NT$10,500 half-day / NT$21,000 full day / NT$15,750 evening).
3. **The twelve-hour preferred window is unconfirmed everywhere.** One venue (華岡大安中心/HKXF) prints weekday hours 09:00-21:00 that cover the window, but no captured venue prints a 12-hour hire tariff or package. 16 print an evening session reaching 21:00 or later and 7 carry an unknown window.
4. **Alcohol is unanswered on all 23 records.** No captured venue or caterer page states an alcohol permission or licence route for a hired room.
5. **Food delivery is unanswered on 19 records** and inferred not permitted on 4 (TICC), from the printed 禁止自帶 rule rather than a printed delivery rule; catering is answered on 9 and unknown on 14.
6. **Screen is unknown on 11 records and wifi on 19; recording is unknown on 22** and no record is judged recording-good except 華岡 (`likely_good`).
7. **Transit is explicitly unknown on 14 records.** The other 9 name a station printed on the venue's own page; no stop is inferred from an address.
8. **All 23 coordinates equal a coordinate in the saved geocoder response, but 3 are street-level pins** (SPACECO's two halls and the CHT lane), not house-number matches. The other 20 are named-venue or house-number matches. No pin is hardcoded or taken from a directory.
9. **Photos are thin**: 10 operator images across 8 rooms, 15 rooms with none.
10. **Neihu is empty.** t.Hub's official page prints no event-space capacity or price, so no Neihu record was created rather than filling the cluster with an unverifiable entry.
11. **No closed venue is recorded.** No operator page states a closure, so `venues.closed.json` is empty rather than populated from an unverified directory status.
12. **The Web3 community layer is thin**: ETHTaipei is the only web3 group with a dated 2026 in-person event; Taipei Ethereum Meetup's captured events page lists no dated event.
13. **Only three 2027 event rows could be captured from an organiser page.** SEMICON Taiwan 2027, COSCUP 2027, Taipei Tech Week 2027 and ETHTaipei 2027 are not asserted because the captured pages were blocked, undated or 404.
14. **The Smart City row's venue is not printed in the captured government sentence**, so it is flagged with a venue question rather than assumed.
15. **The TICC price list is the 2026 edition** (published 115年9月4日); the capture prints no tax wording, so its tax status is unknown (a VAT question is carried), and AV/projector is charged separately. It is a current printed rate, not a 2027 quote.
16. **Make-up working weekends (補班) are not in this bundle**; their absence here is not evidence that none exist.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- TICC — https://www.ticc.com.tw/wSite/sp?BaseDSD=7&CtUnit=99&ctNode=322&mp=1&roomId=201A (room page) and the 115年 price list PDF (published 4 September 2026) https://www.ticc.com.tw/wSite/public/Attachment/f1788514896919.pdf
- TWTC — https://www.twtc.com.tw/meeting11
- GTB 市府中心 — https://www.globaltown.com.tw/services-detail/CityHallCenter_conference-center
- SPACECO — https://spaceco.tw/
- Evergreen ICC — https://icc.cyff.org.tw/servlet/PUF1_ControllerServlet.do?action=VIEW_INDEX&func=INTRO&lang=zh-TW&menu=PBF1
- 華岡大安中心 — https://daan.hkxf.org/space
- GIS NTU — https://www.meeting.com.tw/ntu/alexander.php, /raphael.php, /socrates.php
- CHT 大安 — https://www.chttl.com.tw/rent.html
- Nangang Exhibition Hall 2 — https://www.tainex.com.tw/front-api/app/278 (TAITRA fee basis PDF, 2026-08-01)
- 松山文創園區 — https://www.songshanculturalpark.org/news/5aa23380-9b06-47ce-bf57-0c61564538c5 and /news/article/65d84620-e958-4d45-bf23-9aa71a2b7f90
- W Taipei — https://www.marriott.com/en-us/hotels/tpewh-w-taipei/events/
- Events — https://my.computex.biz/2027/show/Info.aspx?content=registrationInfoForForeign; https://doit.gov.taipei/News_Content.aspx?n=4B2B1AB4B23E7EA8&s=7DAA8471653E5777; https://www.bioasiataiwan.com/
- Communities — https://taipei.aitinkerers.org/; https://luma.com/aic-ta-12-3; https://luma.com/aic-ta-12-17; https://www.meetup.com/taipei-dbt-meetup/; https://www.meetup.com/taipei-dbt-meetup/events/317031222/; https://gdg.community.dev/gdg-taipei/; https://www.meetup.com/pydata-taipei/events/; https://www.meetup.com/r-ladies-taipei/; https://ethtaipei.org/; https://www.startupgrind.com/taipei/
- Holidays and school — plan-event registry `references/school_holidays.json` (TW and TW:taipei rows), whose captures are in the skill's `references/tw-captures/`; the DGPA 116年 calendar is https://www.dgpa.gov.tw/information?uid=30&pid=12982
- FX — https://open.er-api.com/v6/latest/USD (2026-12-02); the Bank of Taiwan CSV lane was blocked and is recorded as refused
- Coordinates — https://nominatim.openstreetmap.org/search (per-address responses in `captures/geo/`)
