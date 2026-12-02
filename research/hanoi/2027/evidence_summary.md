# Evidence summary — Hanoi 2027, Run A

Access date for every source: **2026-12-02**. Work root `~/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no registry edit, no memory-bank edit. Currency VND, converted at a dated Vietcombank rate to USD.

## 1. What was produced

- `venues.raw.json` — **24 live venue records across 12 operator groups** (Toong, Vplace, Pan Pacific Hanoi, InterContinental Westlake, Melia Hanoi, Lotte Hotel Hanoi, Hotel de l'Opera, Novotel Suites Hanoi, Grand K Hotel Suites, Grand Plaza Hanoi, Hanoi Hotel, UPGen Luong Yen), schema 2.4, validated (`PASS: venues.raw.json is valid [venue]`), **24 of 24 with a numeric coordinate that equals a coordinate in the saved Nominatim or Photon response for that address** (16 building matches, 5 street-level pins, 3 area/road pins).
- `venues.shortlist.json` — scorer output: **0 eligible / 21 shortlist_ready / 3 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **0 records**, with a declared gap: no operator page in the set states a closure.
- `communities.raw.json` — **6 records**: 2 active, 2 intermittent, 2 dormant; **6 of 6 carry a public contact route**; no record claims co-host openness.
- `calendar_conflicts.json` — **2 organiser-dated 2027 rows**: one `related` (AAMAS 2027) and one `major_other` logistics row (VIETNAM EXPO 2027). Validated as one array.
- `photos.raw.json` — **10 verified operator images across 10 rooms**; 14 rooms have no identifying image and are listed in `rooms_without_image`.
- `city_input.json`, `reviewed-inputs.json`, `fx_evidence_2026-12-02.md`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.
- `captures/` — 122 files: 52 saved pages with 52 matching text extracts, 2 FX files, 15 geocoder responses and `INDEX.md` mapping file to URL and closing the refused lanes.

Cluster spread: **Hoan Kiem 6** (Toong Phan Boi Chau, Melia Function Room 1+2, Melia Function Room 3, Melia Ballroom Section 1, Hotel de l'Opera Salon Opera, Salon Rameau), **Ba Dinh 6** (Pan Pacific Pacific 1, Hoi An, Haiphong, West Lake; Lotte Charlotte Room; Hanoi Hotel conference room), **Cau Giay 7** (Toong IPH, Toong Hoang Dao Thuy, Novotel Suites meeting space, Grand K Ballroom, Vplace 60-seat, Vplace 80-seat, Grand Plaza Crystal Room), **Tay Ho 4** (InterContinental Grand Ballroom, Ballroom 1, Westlake Meeting 1&2, Toong Embassy), **Hai Ba Trung 1** (UPGen Luong Yen).

## 2. Real yield, and why it looks like this

Hanoi is a **coworking-and-hall hourly market with an enquiry-only hotel layer**. Coworking and hall operators print a floor rate; hotels print capacity and route price to an enquiry.

- **Price is thin.** **4 of 24** records carry a printable rate: the four Hanoi Toong event venues at a printed floor of **VND 1,200,000/hour**, scored as VND 9,600,000 for eight hours (**USD 369.37**). The other **20** print no usable price and carry a `cost_unknown` question (a soft check; none is demoted for it alone).
- **The priced set is far under budget.** USD 46.17 per hour and USD 369.37 for eight hours; no printed price approaches the USD 5,000 soft budget.
- **Vplace prints capacity-banded reference figures without a unit** — VND 2,400,000 at 60 seats and VND 2,900,000 at 80 seats — so both are stored as unpriced references with a unit question rather than converted.
- **Capacity is skewed above the brief.** **4** records sit at 40-60 comfortable capacity, **11** at 61-125, **8** above 125 and **1** prints no capacity. The near-50 stock is thin: Pan Pacific Haiphong at 60, Melia Function Room 3 at 60, Vplace 60-seat at 60 and Hotel de l'Opera Salon Rameau at 48.
- **The 09:00 start is never printed.** No record prints an event-venue hire window: 22 records print nothing window-like at all, and the two Vplace halls print only a 2026 evening-discount promotion (18:00-22:00, expiring 31/12/2026) plus consultation hours, so all 24 carry `event_window` unknown. No venue prints a 09:00-21:00 interval, so the 12-hour preferred window is unconfirmed everywhere.
- **Alcohol is a licensing question and every page stays silent.** All 24 records are `unknown`; no hotel bar is read as a yes.
- **Food delivery is a blind spot.** All 24 are `unknown`; catering is answered on **16** (all `in_house_available`) and unknown on **8**.
- **Technical readiness is better than in the HCMC bundle.** Screen is confirmed on **14** and wifi on **15**; recording is confirmed nowhere and judged `likely_good` nowhere.
- **Transit is never printed with a stop.** All **24** carry an explicit unknown. Vplace says its halls are near a metro line and a bus station but names neither; no Toong page mentions transit at all, so no station or stop is inferred from an address.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 21
lead: 3
top selectable: Toong Embassy — event venue (score 0.7652, tier shortlist_ready)
```

Top ten by score (from `venues.shortlist.json`):

```
0.7652  Toong Embassy — event venue                          availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7652  Toong Hoang Dao Thuy — event venue                   availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7652  Toong IPH — event venue                              availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7652  Toong Phan Boi Chau — event venue                    availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6800  Pan Pacific Hanoi — Haiphong                         cost_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6800  Vplace — 60-seat hall                                cost_unknown,availability_unconfirmed,duration_unconfirmed
0.6800  Vplace — 80-seat hall                                cost_unknown,availability_unconfirmed,duration_unconfirmed
0.6550  InterContinental Hanoi Westlake — Westlake Meeting 1 & 2 cost_unknown,screen_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6300  Melia Hanoi — Function Room 1+2                      cost_unknown,screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6300  Melia Hanoi — Function Room 3                        cost_unknown,screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
```

The three leads are **material-gap records**: **Hanoi Hotel** (a single printed "up to 100 guests" with no room name) and **Hotel de l'Opera Salon Rameau** (printed theatre capacity 48, below the 50-person brief) for a capacity question, and **UPGen Luong Yen** (no printed capacity and no room location). Each stays visible with `score: null` and is never selectable.

No `eligible` tier is claimed: eligible needs confirmed screen **and** wifi **and** a sourced cost **and** no open questions. No record has all four, and every record carries an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 24
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 24/24 (16 building, 5 street, 3 area; every pin equals a coordinate in the saved geometry response)
records with a printed price or rate: 4    unpriced: 20
records naming a transit stop on their own page: 0    explicit unknown: 24
event-window status sourced: 0    unknown: 24 (the two Vplace halls carry only an unconfirmed 2026 evening-promotion signal)
screen confirmed: 14    wifi confirmed: 15    recording confirmed_good: 0    likely_good: 0
alcohol unknown: 24    food-delivery unknown: 24
catering: in_house_available 16 / unknown 8
decision_checks present (catering, food_delivery, alcohol): 24/24
over soft budget: 0
capacity basis: venue_claim 23 / unknown 1
communities: 6 (2 active, 2 intermittent, 2 dormant) with 6 stored contact routes
calendar rows: 2 (1 related, 1 major_other)
closed venues: 0
```

Photos (`photos.raw.json`):

```
rooms inventoried: 24
unique operator images kept: 10 (10 rooms)
rooms with >=1 verified image: 10
rooms with 0: 14
view_kind: 7 interior / 3 venue
```

`view_kind` is asserted only where the operator's filename or alt text identifies the venue or room type; nothing is labelled from a visual inspection.

## 5. Calendar yield

Two organiser-dated 2027 rows, each read from the organiser's own page:

- **AAMAS 2027** — 2027-05-03..07, JW Marriott Hotel Hanoi. The organiser prints `The 26th International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2027) will be held 3–7 May 2027 in Hanoi, Vietnam`, `Date: 3–7 May 2027` and `Venue: JW Marriott Hotel, Hanoi, Vietnam`.
- **VIETNAM EXPO 2027** — 2027-05-13..15, Vietnam Exhibition Center (VEC), Dong Anh. The organiser prints `13 – 15 May 2027`, `over 10,000 m2, 500 booths by more than 420 exhibitors`, `open to visitors from 9:00 AM to 5:00 PM, from 13 – 15 May 2027` and `over 20,000 visitors`, while also calling it `the four days of the exhibition`.

The shape, recorded without ranking any week: **both dated events fall in May 2027**, one academic AI conference at a Ba Dinh-edge hotel and one trade fair in Dong Anh. **No date is proposed here.**

Not recorded, and why: **GITEX AI Vietnam 2027** is described as 1-2 October 2026 by one source, "Nov 2027" by a directory and "2026/12" by another, and no organiser page reached here prints a 2027 date. The **Hanoi marathon 2027** is printed as 3 October 2027 by a running directory but a Hanoi guide of 14 November 2026 says the 2027 dates are not announced. Neither is asserted.

**Tết's effect on the event calendar:** the statutory block is 4-10 February 2027 and the brief's practical closure is 5-13 February 2027 (see §7). No recorded 2027 event falls in that window, and the window is treated as effectively closed for events.

## 6. Community yield

Two active. **GDG Ha Noi** (12,876 members) has 2026 events on 11 April, 15 August and 21 November, including DevFest Hanoi 2026. **GDG Cloud Hanoi** (8,888 members) last shows a captured edition on 31 October 2026.

Two intermittent. **AI Tinkerers Hanoi** prints a hands-on builder-demo format and an organiser contact route but no dated Hanoi event. **Startup Grind Hanoi** (3,841 members) prints a monthly fireside cadence since 2016 but no dated 2026 event.

Two dormant. **Web3 X Investment Fund** ran The Graph Hanoi Meetup on 29 November 2025 and Scroll Hanoi on 18 October 2025; both pages mark the events past and are more than 12 months before access.

The honest shape: **the Google developer layer is live and large (21,764 printed members across two chapters); the AI-builder and start-up layers are real organisations without a dated event in the capture; the Web3 layer is two 2025 editions by one fund; and no city-specific data-science group page could be captured at all.** The co-host route is unproven — no captured group publishes venue-partnership language, so no co-host badge is claimed.

## 7. Holiday interaction

The registry carries the approved **VN** public layer and **VN:hanoi** school layer. Public holidays that fall on candidate weekdays in 2027:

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
2027-07-27  Ngày Tổ quốc tri ân / War Invalids Day  Tuesday  (flagged for confirmation)
2027-09-02  Quốc khánh, day 1                       Thursday
2027-09-03  Quốc khánh, day 2                       Friday
2027-11-24  Ngày Văn hóa Việt Nam                   Wednesday
```

**Tết's effect.** The statutory block is **4-10 February 2027** (five statutory days 4-8 February plus compensatory 9-10 February). The brief's practical closure of **5-13 February 2027** is wider and is recorded as planning guidance; either way the first half of February is effectively closed for events.

The **VN:hanoi school layer** (Quyết định 4286/QĐ-UBND, 14/8/2026) prints: semester I ends before **18 January 2027**; the school year ends before **31 May 2027**; **khai giảng 5 September**; 35 teaching weeks; the national upper-secondary examination provisionally **11-12 June 2027**; and the earliest permitted returns as one week before khai giảng (two weeks for grades 1, 9 and 12), i.e. **22 August 2027** for grades 1/9/12 and **29 August 2027** for the others. **Hanoi publishes no separate pupil Tết break**: the framework defers holidays to the Labour Code, and the registry brackets **15 January-28 February 2027** as pending, so no dated school Tết break is asserted.

What that means for candidate weekdays, stated without proposing any: **Tết removes the first half of February**, **30 April-3 May is a four-day block**, **2-3 September is a two-day National Day block**, **15 January-28 February is the bracketed (pending, not printed) school Tết span**, **1 March-30 May is term time** (so a weekday event competes with the school run rather than a holiday), **11-12 June is the provisional national exam window**, the **summer break registers as 31 May-28 August 2027** (the registry row ends the day before the later 29 August earliest return), and **27 July and 24 November are single midweek holidays**. Vplace additionally prints that public holidays and Tết are charged at **150% of the printed price** and compensatory days carry a **VND 500,000 per session** surcharge — the only venue in the set that prints a holiday pricing rule.

## 8. Declared gaps for a reader

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **20 of 24 records print no usable price** and carry a `cost_unknown` question; 4 carry a printed VND rate (the four Toong event venues at VND 1,200,000/hour, scored at eight hours).
3. **Vplace's reference figures have no unit.** VND 2,400,000 at 60 seats and VND 2,900,000 at 80 seats are recorded as unpriced references, not converted.
4. **The twelve-hour preferred window is unconfirmed on all 24 records.** The two Vplace halls print only a 2026 evening-discount promotion (18:00-22:00, expiring 31/12/2026) plus consultation hours, not a room-hire interval; no venue prints a 09:00 start.
5. **Alcohol is unanswered on all 24 records.** No captured venue page states an alcohol permission or licence route for a hired room.
6. **Food delivery is unanswered on all 24 records**; catering is answered on 16 and unknown on 8.
7. **Screen is unknown on 10 records and wifi on 9; recording is unknown on all 24** and no record is judged recording-good.
8. **Transit is explicitly unknown on all 24 records.** Two pages mention a metro line or bus station without naming a stop; no stop is inferred from an address.
9. **All 24 coordinates equal a coordinate in a saved geocoder response**, but 5 are street-level pins and 3 are area/road pins rather than building matches. No pin is hardcoded or taken from a directory.
10. **Photos are real but thin**: 10 operator images across 10 rooms, 14 rooms with none.
11. **Hai Ba Trung is thin**: one room (UPGen Luong Yen) and it prints no capacity, because the second Hai Ba Trung operator page (Toong 126 Minh Khai) returns HTTP 404. The cluster is a declared gap, not filled with a directory listing.
12. **Tết:** the statutory block is 4-10 February 2027 and the brief's practical closure is 5-13 February 2027; the bundle keeps both and does not merge them.
13. **The VN:hanoi pupil Tết break is pending** (bracketed 15 January-28 February 2027); no dated school break is asserted.
14. **No closed venue is recorded.** No operator page states a closure, so `venues.closed.json` is empty rather than populated from an unverified directory status.
15. **The Web3 community layer is thin**: two 2025 editions by one fund, both dormant.
16. **No Hanoi-specific data-science group page could be captured**; candidate Meetup URLs return "Group not found". The data layer rests on GDG Cloud Hanoi.
17. **Northstar (403 for Melia and Lotte) and Hanoi Club (connection failure) lanes were blocked** and contributed no record; their attempts are in `captures/INDEX.md`.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- Toong — the four Hanoi location pages under https://toong.asia/location/ (toong-phan-boi-chau, toong-embassy, toong-iph, toong-hoang-dao-thuy) and the station index https://toong.asia/locations/
- Vplace — https://vplace.vn/thue-hoi-truong-ha-noi/bang-gia and https://vplace.vn/
- Pan Pacific Hanoi — https://www.panpacific.com/en/hotels-and-resorts/pp-hanoi/meetings/meet-venues/ (pacific-1, hoi-an, haiphong, west-lake)
- InterContinental Hanoi Westlake — https://www.ihg.com/intercontinental/hotels/us/en/hanoi/hanhb/hoteldetail/meetings-events plus the Cvent listing https://www.cvent.com/venues/hanoi/luxury-hotel/intercontinental-hanoi-westlake/venue-cc5e8343-f139-402c-a564-4ff07a67e608
- Melia Hanoi — https://www.cvent.com/venues/hanoi/hotel/melia-hanoi/venue-098a9a77-e7fa-48d0-8e42-899d420fd3ec and https://www.melia.com/en/hotels/vietnam/hanoi/melia-hanoi
- Lotte Hotel Hanoi — https://www.lottehotel.com/prerendered/hanoi-hotel/en/wedding-convention/convention/overview/index.html and https://www.cvent.com/venues/hanoi/hotel/lotte-hotel-hanoi/venue-b52a1392-368a-4961-be15-770d8ad954c2
- Hotel de l'Opera Hanoi — https://mgallery.accor.com/en/hotels/7832/meetings.html
- Novotel Suites Hanoi — https://www.novotelsuiteshanoi.com/meeting-events/meeting/
- Grand K Hotel Suites Hanoi — https://grandkhanoi.com/meetings/
- Grand Plaza Hanoi — https://grandplazahanoi.com/facility-category/wedding-conference/conferences/
- Hanoi Hotel — https://hanoihotel.com.vn/meetings-events/
- UPGen Luong Yen — https://naivietnam.com/product/upgen-luong-yen/
- Events — https://warwick.ac.uk/fac/sci/dcs/aamas2027/; https://vietnamexpo.com.vn/en/overview/
- Communities — https://gdg.community.dev/gdg-ha-noi/; https://gdg.community.dev/gdg-cloud-hanoi/; https://hanoi.aitinkerers.org/; https://www.startupgrind.com/Hanoi/; https://luma.com/4unypuk7; https://luma.com/oan3o8up
- Holidays and school — plan-event registry `references/school_holidays.json` (VN and VN:hanoi rows), whose captures are in the skill's `references/vn-captures/`; the Hanoi school framework is https://hanoi.edu.vn/thong-bao/quyet-dinh-ve-viec-ban-hanh-khung-ke-hoach-thoi-gian-nam-hoc-doi-voi-giao-duc-m/ctmb/621/17085
- FX — https://portal.vietcombank.com.vn/Usercontrols/TVPortal.TyGia/pXML.aspx (2026-12-02) and https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml (2026-12-02; VND absent)
- Coordinates — https://nominatim.openstreetmap.org/search and https://photon.komoot.io/api/ (per-address responses in `captures/geo/`)
