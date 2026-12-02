# Evidence summary — Ho Chi Minh City 2027, Run A

Access date for every source: **2026-12-02**. Work root `~/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no registry edit, no memory-bank edit. Currency VND, converted at a dated Vietcombank rate to USD.

## 1. What was produced

- `venues.raw.json` — **28 live venue records across 17 operator groups** (Toong, BeBee Space, Tini, Deutsches Haus/Regus, Dreamplex, Sherwood Residence, GEM Center, New World Saigon, Riverside Palace, W Business Center, Novotel, Inspire Hub, Thiskyhall, Saigon Outcast, The Factory, White Palace, The Adora Center), schema 2.4, validated (`PASS: venues.raw.json is valid [venue]`), **28 of 28 with a numeric coordinate that equals a coordinate in the saved Nominatim or Photon response for that address** (17 building/address matches, 11 street-level pins).
- `venues.shortlist.json` — scorer output: **0 eligible / 25 shortlist_ready / 3 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **0 records**, with a declared gap: no operator page in the set states a closure. Two Google-listed coworkings show a permanently-closed status, but no usable capture corroborates it, so neither is asserted.
- `communities.raw.json` — **10 records**: 5 active, 3 intermittent, 2 dormant; **10 of 10 carry a public contact route**; no record claims co-host openness.
- `calendar_conflicts.json` — **5 organiser-dated 2027 rows**: four `related` (IEEE SMC 2027, AI Revolution Summit Vietnam, Vietnam Innovation Summit, Smart Tech Vietnam) and one `major_other` logistics row (HCMC Marathon). Validated as one array.
- `photos.raw.json` — **16 verified operator images across 16 rooms**; 12 rooms have no identifying image and are listed in `rooms_without_image`.
- `city_input.json`, `reviewed-inputs.json`, `fx_evidence_2026-12-02.md`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.
- `captures/` — 162 files: every cited page, the text extracts, the FX files and the 27 geometry responses (plus three geo batch-list files), with `INDEX.md` mapping file to URL and closing the refused lanes.

Cluster spread: **District 1 13** (Toong Nguyen Binh Khiem, Toong Pham Ngoc Thach, Toong Thi Sach, Toong Nguyen Thi Minh Khai, BeBee Medium, BeBee Large, Tini, Deutsches Haus, Dreamplex Nguyen Trung Ngan, Dreamplex Tran Quang Khai, Sherwood, GEM Center, New World), **District 3 4** (Toong Vo Thi Sau, Toong Vo Van Tan, W200 Pasteur, Novotel Champagne B), **District 7 / Thu Thiem / An Khanh 6** (W Signature Phu My Hung, Toong The Global City, Toong Oxygen, Inspire Hub 1, Inspire Hub 2, Thiskyhall Sala), **Thao Dien 2** (Saigon Outcast, The Factory), **Binh Thanh / Phu Nhuan 2** (White Palace, The Adora Center), **District 4 riverside 1** (Riverside Palace).

## 2. Real yield, and why it looks like this

Ho Chi Minh City is a **coworking-rate market with an enquiry-only hotel and banquet layer**. Coworking operators print a floor rate and often AV; hotels and banquet centres print capacity and route price to an enquiry.

- **Price is split.** **13 of 28** records carry a printed VND price or rate: eight Toong event venues at a VND 1,200,000/hour floor; Tini's VND 9,600,000 eight-hour package; W200 at VND 1,500,000 per event; W Signature at VND 2,000,000/hour; and two Inspire Hub rooms priced at the top of a printed VND 250,000-500,000/hour range (VND 500,000/hour). The other **15** print no usable price and carry a `cost_unknown` question (a soft check; none is demoted for it alone).
- **The priced set is far under budget.** It runs from **VND 1,500,000 per event** (W200, USD 57.71) to **VND 16,000,000 for eight hours** at W Signature (USD 615.62). No printed price approaches the USD 5,000 soft budget.
- **Capacity is bimodal.** **8** records sit at 40-60 comfortable capacity, **11** at 61-125, **6** above 125, **1** under 40 and **2** have no printed capacity. The near-50 stock is almost entirely coworking; the banquet centres are scale references.
- **The 09:00 start is not printed as a window.** No venue prints a 09:00-21:00 interval. W200 and W Signature print standard hours to 18:00 with a separate outside-hours rate; the two BeBee rooms print 09:00-17:00; the other 24 print no event-venue hours, so the 12-hour preferred window is unconfirmed everywhere.
- **Alcohol is a licensing question and the pages stay silent.** Every one of the 28 records is `unknown`: no captured venue or caterer page states that a hired room may serve or sell alcohol. No hotel bar is read as a yes.
- **Food delivery is a blind spot.** All 28 are `unknown`; catering is answered on 15 (14 `in_house_available`, 1 `in_house_only`) and unknown on 13.
- **Technical readiness is partial.** Screen is confirmed on **18** and wifi on **18**; recording is confirmed nowhere and judged `likely_good` nowhere.
- **Transit is almost never printed.** One record (Toong Thi Sach) names the metro line and the Bach Dang waterbus but not a station; the other **27** carry an explicit unknown and no stop is inferred.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 25
lead: 3
top selectable: W Business Center W200 Pasteur — event venue (score 0.8027, tier shortlist_ready)
```

Top ten by score (from `venues.shortlist.json`):

```
0.8027  W Business Center W200 Pasteur — event venue          availability_unconfirmed,final_quote_required
0.7804  W Business Center W Signature Phu My Hung — event space availability_unconfirmed,final_quote_required
0.7652  Toong Nguyen Binh Khiem — event venue                 availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7652  Toong Nguyen Thi Minh Khai — event venue              availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7652  Toong Oxygen — event venue                            availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7652  Toong Pham Ngoc Thach — event venue                   availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7652  Toong The Global City — event venue                   availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7652  Toong Thi Sach — event venue                          availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7652  Toong Vo Thi Sau — event venue                        availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7652  Toong Vo Van Tan — event venue                        availability_unconfirmed,final_quote_required,duration_unconfirmed
```

The three leads are **material-gap records**: **Dreamplex Nguyen Trung Ngan Floor 10** (printed 30 guests, below the 40-person floor), and **Saigon Outcast** and **The Factory** (no printed hire capacity, so they cannot be sized to 50). Each stays visible with `score: null` and is never selectable.

No `eligible` tier is claimed: eligible needs confirmed screen **and** wifi **and** a sourced cost **and** no open questions. No record has all four, and every record carries an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 28
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 28/28 (17 building/address, 11 street; every pin equals a coordinate in the saved geometry response)
records with a printed price or rate: 13   unpriced: 15
records naming a transit stop on their own page: 1 (line/waterbus, no station)   explicit unknown: 27
event-window status sourced: 4 (2 allows_to_6, 2 allows_to_5)   unknown: 24
screen confirmed: 18   wifi confirmed: 18   recording confirmed_good: 0   likely_good: 0
alcohol unknown: 28   food-delivery unknown: 28
catering: in_house_available 14 / in_house_only 1 / unknown 13
decision_checks present (catering, food_delivery, alcohol): 28/28
over soft budget: 0
capacity basis: venue_claim 20 / seated 6 / unknown 2
communities: 10 (5 active, 3 intermittent, 2 dormant) with 10 stored contact routes
calendar rows: 5 (4 related, 1 major_other)
closed venues: 0
```

Photos (`photos.raw.json`):

```
rooms inventoried: 28
unique operator images kept: 16 (16 rooms)
rooms with >=1 verified image: 16
rooms with 0: 12
view_kind: 4 interior / 2 exterior / 10 venue
```

`view_kind` is asserted only where the operator's caption or filename identifies the venue or room type; nothing is labelled from a visual inspection.

## 5. Calendar yield

Five organiser-dated 2027 rows, each read from the organiser's own page:

- **IEEE SMC 2027** — 2027-10-06..10, Sheraton Saigon Grand Opera Hotel. The organiser prints `October 6–10, 2027`, `hosted by the Ho Chi Minh City University of Technology and Engineering` and `in-person participation at the iconic Sheraton Saigon Grand Opera Hotel`.
- **AI Revolution Summit: Vietnam 2027** — 2027-06-09, Holiday Inn & Suites. The organiser prints `09 June 2027 Holiday Inn & Suites, Ho Chi Minh, Vietnam`.
- **Vietnam Innovation Summit 2027** — 2027-09-30..10-02, Ho Chi Minh City; venue not named. The organiser prints `Dates 30 Sep to 2 Oct 2027` and `30 Sep to 2 Oct 2027, Ho Chi Minh City`; the captured page names no venue and the word "venue" does not appear in the captured text.
- **Smart Tech Vietnam 2027** — 2027-05-06..08, SECC. The expo prints `06–08/05/2027 09:00 – 17:00` and `SECC, TP. Hồ Chí Minh`.
- **HCMC Marathon 2027** — 2027-01-17, city roads. The race site prints `17 JAN 2027`; this is a `major_other` logistics row for road closures and hotel demand.

The shape, recorded without ranking any week: **May, June, September and October each hold a dated technology event**, with the January marathon the only logistics row. **No date is proposed here.**

Not recorded, and why: BRAINCON 2027 (22-24 January, NTTU) and FRS Vietnam 2027 (25 February) appear only on aggregator calendars, not on an organiser page reached here; no 2027 date is asserted for DevFest HCMC, GM Vietnam or a Vietnam Web3 showcase.

**Tết's effect on the event calendar:** the statutory block is 4-10 February 2027 and the brief's practical closure is 5-13 February 2027 (see §7). No recorded 2027 event falls in that window, and the window is treated as effectively closed for events; the bundle records no event either side of it as a consequence.

## 6. Community yield

Five active groups. **GDG Ho Chi Minh City** (2,567 members) is the largest developer chapter and has a December 2026 DevFest series, including the main day on 13 December 2026. **Ho Chi Minh City Data Meetup Group** (2,298 members) is the largest data-specific audience, with #32 on 22 August 2026. **HCMC dbt Meetup** (1,249 members) met on 31 October 2026 at Inspire Hub 1 with 82 attendees. **AI Tinkerers Ho Chi Minh City** runs builder demos through 2026 (captured dates 7 March, 18 April and 15 October). **Saigon AI Hub (SAIH)**, co-founded by VNG and VNUHCM, held its Applied AI Lab Demo Day on 8 October 2026 and opens Cohort 2 in 2027.

Three intermittent. **GenAI Builders Vietnam** last captured edition is 16 December 2025. **Startup Grind Saigon** (3,500 followers, 42 events, 47,156 attendees) has an April 2026 fireside but no upcoming event listed. **Build Buddies Saigon** prints a weekly Saturday web3 cafe meetup with no date.

Two dormant. **Global AI Ho Chi Minh** (55 members) last met on 11 September 2025. **Web3 Saigon Community** advertises a monthly series but its only captured edition is dated 2024-07-14.

The honest shape: **the AI and data layers are live and well attended; the start-up layer is one strong series without a forward calendar; the Web3 layer is thin on current evidence; and the co-host route is unproven** — no captured group publishes venue-partnership language, so no co-host badge is claimed.

## 7. Holiday interaction

The registry carries the approved **VN** public layer and **VN:hcmc** school layer. Public holidays that fall on candidate weekdays in 2027:

```
2027-01-01  Tết Dương lịch / New Year              Friday
2027-02-04  Tết Nguyên đán, statutory day 1         Thursday
2027-02-05  Tết Nguyên đán, statutory day 2         Friday
2027-02-08  Tết Nguyên đán, statutory day 5         Monday
2027-02-09  Tết compensatory day                    Tuesday
2027-02-10  Tết compensatory day                    Wednesday
2027-04-16  Giỗ Tổ Hùng Vương                       Friday
2027-04-30  Ngày Chiến thắng 30/4                   Friday
2027-05-03  compensatory day for 1 May (Saturday)   Monday
2027-07-27  Ngày Tổ quốc tri ân / War Invalids Day  Tuesday
2027-09-02  Quốc khánh, day 1                       Thursday
2027-09-03  Quốc khánh, day 2                       Friday
2027-11-24  Ngày Văn hóa Việt Nam                   Wednesday
```

**Tết's effect.** The statutory block is **4-10 February 2027** (five statutory days 4-8 February plus compensatory 9-10 February). The brief's practical closure of **5-13 February 2027** is wider and is recorded as planning guidance; either way the first half of February is effectively closed for events.

The **VN:hcmc school layer** prints the 2026-2027 framework: tựu trường 17 August for first/final grades and 24 August for the others, khai giảng 5 September, semester I ending before 18 January, the year ending before 31 May, 35 teaching weeks, and **summer break 31 May-23 August 2027**. The pupil Tết break is delegated to the Sở Giáo dục và Đào tạo and is **pending** in the registry (bracketed 15 January-28 February 2027); no dated school Tết break is asserted. The 2027-2028 bounds are the same annual dates printed in the decision, not a new dated table.

What that means for candidate weekdays, stated without proposing any: **Tết removes the first half of February**, **30 April-3 May is a four-day block**, **2-3 September is a two-day National Day block**, and **27 July and 24 November are single midweek holidays**. The W Business Center venues additionally print that they are **closed on Sundays and public holidays**, which removes every listed public holiday from their bookable days.

## 8. Declared gaps for a reader

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **15 of 28 records print no usable price** and carry a `cost_unknown` question; 13 carry a printed VND price or rate.
3. **The twelve-hour preferred window is unconfirmed everywhere.** No venue prints a 09:00-21:00 interval; only W200 and W Signature print hours to 18:00 (with a separate outside-hours rate) and BeBee prints 09:00-17:00.
4. **Alcohol is unanswered on all 28 records.** No captured venue or caterer page states an alcohol permission or licence route for a hired room.
5. **Food delivery is unanswered on all 28 records**; catering is answered on 15 and unknown on 13.
6. **Screen is unknown on 10 records and wifi on 10; recording is unknown on all 28** and no record is judged recording-good.
7. **Transit is explicitly unknown on 27 records.** Toong Thi Sach names the metro line and waterbus but no station; no stop is inferred from an address.
8. **All 28 coordinates equal a coordinate in the saved geocoder response, but 11 are street-level pins** — the road segment nearest the venue block, with no house number in the response — rather than building matches. The other 17 are building/address matches (the response carries a house number). No pin is hardcoded or taken from a directory.
9. **Photos are real but thin**: 16 operator images across 16 rooms, 12 rooms with none.
10. **Tết:** the statutory block is 4-10 February 2027 and the brief's practical closure is 5-13 February 2027; the bundle keeps both and does not merge them.
11. **The VN:hcmc pupil Tết break is pending** (bracketed 15 January-28 February 2027); the 2027-2028 school bounds are rule-derived from the 2026-2027 decision.
12. **No closed venue is recorded.** No operator page states a closure, so `venues.closed.json` is empty rather than populated from an unverified directory status.
13. **The Web3 community layer is thin**: Web3 Saigon's only captured edition is 2024-07-14 and Build Buddies prints a cadence but no date.
14. **The Regus/Spaces, The Hive, Serepok and Landmark 81 lanes were blocked** (bot protection or TLS failure) and contributed no record; the attempts are in `captures/INDEX.md`.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- Toong — the eight location pages under https://toong.asia/location/ (nguyen-binh-khiem, pham-ngoc-thach-2, thi-sach, nguyen-thi-minh-khai, vo-thi-sau, vo-van-tan, the-global-city, oxygen)
- BeBee — https://bebeespace.com/meeting-room
- Tini — https://tinicoworking.com/ plus the Inspire Hub venue guide (18 Nov 2026)
- Deutsches Haus — Cvent listing for Regus at Deutsches Haus, 33 Le Duan
- Dreamplex — https://dreamplex.co/en/workspace/meeting-rooms/ and https://dreamplex.co/en/locations/ho-chi-minh-city/district-1/tran-quang-khai/
- Sherwood — https://www.sherwoodresidence.com/meetings-events
- Novotel — https://www.novotel-saigon-centre.com/meetings/conference-meetings
- GEM Center — https://gemcenter.com.vn/home/capacities plus https://nextlevel.vn/top-6-event-venues-in-ho-chi-minh-city-with-a-scale-of-500-guests
- Thiskyhall — https://www.thiskyhall.vn/sala/en plus the same Next Level article
- White Palace — https://whitepalace.com.vn/ plus the same Next Level article
- The Adora Center — https://theadora.vn/ plus the Inspire Hub guide
- Riverside Palace — https://riversidepalace.vn/sanh-tiec-su-kien.html and the Nile Hall page https://riversidepalace.vn/nile-sstsk10.html
- W Business Center — https://woffice.vn/services/event-venue/
- Inspire Hub — https://inspirehub.com.vn/event-space-for-rent
- Saigon Outcast — https://www.saigonoutcast.com/
- The Factory — https://vietnamnet.vn/en/the-factory-hcm-citys-cutting-edge-arts-venue-E186638.html
- Events — https://ieee-smc2027.org/; https://airevolutionsummit.com/vietnam; https://innolab.asia/vietnam-innovation-summit; https://expo.vietbest.vn/event/smart-tech-vietnam-2027; https://hcmcmarathon.com/
- Communities — https://gdg.community.dev/gdg-ho-chi-minh-city/; https://www.meetup.com/ho-chi-minh-city-data-meetup-group/; https://www.meetup.com/ho-chi-minh-city-dbt-meetup/; https://ho-chi-minh-city.aitinkerers.org/; https://saigonaihub.com/; https://luma.com/l9ctv395; https://ticketstage.vn/startup-grind-sg; https://www.meetup.com/global-ai-ho-chi-minh/; https://luma.com/cmsn0xon; https://luma.com/cxvuo5rc
- Holidays and school — plan-event registry `references/school_holidays.json` (VN and VN:hcmc rows), whose captures are in the skill's `references/vn-captures/`; the HCMC school decision is https://tphcm.chinhphu.vn/hoc-sinh-tphcm-tuu-truong-som-tu-ngay-17-8-101260812191447006.htm
- FX — https://portal.vietcombank.com.vn/Usercontrols/TVPortal.TyGia/pXML.aspx (2026-12-02) and https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml (2026-12-01; VND absent)
- Coordinates — https://nominatim.openstreetmap.org/search and https://photon.komoot.io/api/ (per-address responses in `captures/geo/`)
