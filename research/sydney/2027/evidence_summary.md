# Evidence summary — Sydney 2027, Run A (deep, from scratch)

Access date for every source: **2026-12-02**. Work root `~/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no registry edit, no memory-bank edit. Currency AUD, with a dated ECB cross-rate to USD.

## 1. What was produced

- `venues.raw.json` — **26 live venue records across six operator organisations** (City of Sydney, North Sydney Council, North Sydney Community Centre, Crows Nest Centre, Kirribilli Neighbourhood Centre and Stone & Chalk; the closed-hub record is kept separately), schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **26 of 26 with a numeric coordinate** traceable to a saved OpenStreetMap Nominatim response under `captures/geo/` (21 building/amenity tier, 5 street tier).
- `venues.shortlist.json` — scorer output: **0 eligible / 23 shortlist_ready / 3 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` — **3 records**: the Mary McDonald Centre (closed for maintenance), the 119 Redfern Street performance space (under repair) and the six Stone & Chalk rooms at the closed Sydney Startup Hub, 11 York Street. None is scored.
- `communities.raw.json` — **11 records**: 7 active, 2 intermittent, 2 dormant; **11 of 11 carry a public contact route**; no record claims co-host openness.
- `calendar_conflicts.json` — **5 organiser-dated 2027 rows**: three `related` (CryptoCon Sydney, Enterprise Tech/Cloud & AI Expo, DataEngBytes Sydney) and two `major_other` logistics rows (Vivid Sydney, TCS Sydney Marathon).
- `photos.raw.json` — inventory for all 26 rooms: **5 unique operator images across 4 rooms** (4 interiors, 1 verandah/exterior); 22 rooms are listed in `rooms_without_image` as having no image that identifies the room (the file records the list, not a per-room reason).
- `city_input.json`, `reviewed-inputs.json`, `fx_evidence_2026-12-02.md`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`.
- `captures/` — every cited page plus 29 Nominatim JSON responses covering 21 unique addresses (eight `_v2` retries) and the 202/403/404 bodies that close the refused lanes, with `INDEX.md` mapping file to URL.

Cluster spread: **CBD 7** (180 George Street, Customs House meeting room and Barnet Long Room, Treasury Room and Southern Function Room at Sydney Town Hall, Marconi Room at Town Hall House, Juanita Nielsen community hall), **Surry Hills / Redfern / Darlinghurst 7** (Redfern Oval Community Room, 119 Redfern multipurpose space, Redfern Town Hall small hall, Ron Williams room, Redfern Community Centre basement, Darlinghurst Community Space, Reginald Murphy room), **Ultimo / Chippendale / Haymarket 5** (Jack Byrne Hall and Littlebridge Hall at Ultimo, Booler Community Centre in Camperdown, Darlington Activity Centre, Stone & Chalk Tech Central), **North Sydney 7** (North Sydney Community Centre's Wattle and Moreton & Bay rooms, Stanton Library conference room, Crows Nest Centre's Fuller Hall, Pilone/Chadwick Room and Johnson Hall, Kirribilli Neighbourhood Centre's Gallery Room).

## 2. Real yield, and why it looks like this

Sydney is a **council-rate market with a thin commercial layer**. The City of Sydney prints a hire rate on every room page it lists, and most also print a hire window — but not all: the four function rooms at Sydney Town Hall and Customs House (Treasury, Southern Function, Marconi and Barnet) print a rate only, and only 20 of the 87 indexed room pages were fetched, so coverage of the remaining 67 is unverified. North Sydney's council, community centre and Crows Nest rate cards print prices too. Private event venues (hotels, museums, the State Library, commercial conference centres) mostly publish capacity and atmosphere and route price to an enquiry.

- **Price is mostly printed.** 25 of 26 rooms carry a price or a printed rate: 14 publish a day or event rate and 11 are eight-hour estimates from a printed hourly rate. The priced set runs from **AUD 300** (Stanton Library conference room, day rate) to **AUD 3,448** (Marconi Room, eight hours) — **USD 199.47 to USD 2,292.58**. Only Stone & Chalk Tech Central publishes none. **Nothing in the set exceeds the USD 5,000 soft budget**, and the most expensive room is under half of it.
- **Capacity clusters just above the brief.** Eleven rooms sit between 45 and 60 comfortable capacity. The rest are 70–200 and carry `oversized_capacity` where they are otherwise selected. The smallest is the Darlington Activity Centre at 40.
- **The 09:00 start is the real constraint, not the budget.** Six rooms can host the full printed 09:00–21:00 day and a seventh, Stanton Library, reaches 20:00; nine support a 17:00 finish only; 119 Redfern Street closes at 16:00; nine print no window or a window that cannot host an eight-hour day. The Ultimo halls never open before 10:00, and Ron Williams and Reginald Murphy open at 17:00 on weekdays.
- **Alcohol is a licensing question and the pages know it.** Six records carry a caterer or licence route: three City of Sydney Town Hall and Town Hall House function rooms name Doltone House as their exclusive caterer (Treasury, Southern Function, Marconi), and three City rooms print `Gold licence caterers required for alcohol service` on an unlicensed venue (Redfern Oval, Small Hall, Booler). Three more permit BYO alcohol with no licence route named (Wattle, Moreton & Bay, Kirribilli). Five print an outright ban (`Alcohol is not permitted`, `non-alcoholic and non-smoking venue`), one (Darlington) permits responsible consumption inside the venue, and eleven print nothing. No operator page states that it holds its own on-premises licence for a hired room.
- **Food delivery is a blind spot.** All 26 records are `unknown`: no captured page prints a delivery rule. Catering is answered on six (three `outside_allowed`, three `in_house_only`).
- **Technical readiness is thin and it is the main selection risk.** Screen is confirmed on four rooms (Barnet Long Room, Stanton Library, Redfern Community Centre basement, Stone & Chalk) and wifi on six. Recording is confirmed nowhere; it is judged `likely_good` on two.
- **Transit is named on half the set.** 13 of 26 records name a station on the operator's own page; the other 13 carry an explicit unknown and no stop is inferred from an address. The City's Town Hall rooms are 200 m from Town Hall station but do not print it, so they stay unknown.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 23
lead: 3
top selectable: North Sydney Community Centre — Wattle Room (score 0.7473, tier shortlist_ready)
```

Top ten by score (from `venues.shortlist.json`):

```
0.7473  North Sydney Community Centre — Wattle Room          screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.7333  North Sydney Community Centre — Moreton & Bay Room   screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6670  North Sydney Council — Stanton Library conference rm  wifi_unknown,availability_unconfirmed,final_quote_required
0.6642  City of Sydney — 180 George Street community space    screen_unknown,availability_unconfirmed,final_quote_required
0.6633  City of Sydney — Basement, Redfern Community Centre   availability_unconfirmed,final_quote_required,duration_unconfirmed
0.6597  City of Sydney — Customs House meeting room           screen_unknown,availability_unconfirmed,final_quote_required
0.6414  City of Sydney — Booler Community Centre              screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.6414  City of Sydney — Darlinghurst Community Space         screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.6414  City of Sydney — Redfern Oval Community Room          screen_unavailable,wifi_unknown,availability_unconfirmed
0.6408  City of Sydney — Small hall, Redfern Town Hall        screen_unknown,wifi_unknown,availability_unconfirmed
```

The three leads are **material-gap** records, not price records: the **Darlington Activity Centre** (printed capacity 40), the **Reginald Murphy room** (60 cocktail but only 30 seated) and the **Kirribilli Gallery Room** (60 standing, 40 seated). Each stays visible with `score: null` and is never selectable.

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 26
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 26/26 (21 building/amenity, 5 street, OpenStreetMap Nominatim)
geo responses saved: 29 JSON responses for 21 unique addresses (8 `_v2` retries)
records with a printed price or rate: 25   unpriced: 1
records naming a transit stop on their own page: 13   explicit unknown: 13
event-window status sourced: 17 (9 allows_to_5, 7 allows_to_6, 1 cannot_to_5)   unknown: 9
screen confirmed: 4   Wi-Fi confirmed: 6   recording confirmed_good: 0   likely_good: 2
alcohol route_only: 9   alcohol no: 5   alcohol yes: 1   alcohol unknown: 11
food-delivery delivery_allowed: 0/26   delivery unknown: 26/26
catering: outside_allowed 3 / in_house_only 3 / unknown 20
decision_checks present (catering, food_delivery, alcohol): 26/26
over soft budget: 0
capacity basis: venue_claim 26
communities: 11 (7 active, 2 intermittent, 2 dormant) with 11 stored contact routes
calendar rows: 5 (3 related, 2 major_other)
closed venues: 3
```

Photos (`photos.raw.json`):

```
rooms inventoried: 26
unique operator images kept: 5 (4 rooms)
rooms with >=1 verified image: 4
rooms with 0: 22
view_kind: 4 interior / 1 exterior
```

`view_kind` is asserted only where the operator's own alt text names the room and the room type; nothing is labelled from a visual inspection.

## 5. Calendar yield

Five organiser-dated 2027 rows, each read from the organiser's own page:

- **CryptoCon Sydney 2027** — 2027-11-13..14. The organiser page prints `13-14 November 2027`; it still carries 2026 copy and prints no 2027 venue.
- **Enterprise Tech, Cloud & AI Expo (Sydney Tech Expo)** — 2027-11-09..10, ICC Sydney. The organiser prints `Tuesday 9 & Wednesday 10 November 2027`, `09:30 - 17:00` both days, free entry.
- **DataEngBytes 2027 — Sydney** — 2027-10-15. The organiser prints `DataEngBytes 2027 - Sydney 15 October 2027`; no venue yet.
- **Vivid Sydney 2027** — 2027-05-28..06-19, citywide. Destination NSW prints `returns from 28 May to 19 June 2027`.
- **TCS Sydney Marathon 2027** — 2027-08-29, Miller Street North Sydney start, Opera House finish. The organiser prints `Sunday, 29 August 2027`.

The shape, recorded without ranking any week: **November is the densest month** — two AI/web3 events on 9-10 and 13-14 November at or near Darling Harbour — with the data conference on 15 October, the marathon on 29 August and Vivid across late May and June. **No date is recommended here.**

Not recorded, and why:

- **SXSW Sydney** — trade press (Skift, 2026-01-15) reports the festival `will not return in 2026 or beyond` after NSW withdrew funding. No 2027 row exists to record.
- **AI Engineer Sydney, AWS Summit Sydney, Sydney Build Expo, AGNTSummit Sydney 2027** — either no 2027 date on the organiser page or no organiser page reached (aggregators only). AGNTSummit's 16-17 June 2027 date appears only on third-party directories, so it is not asserted.
- **NeurIPS 2026** is in Sydney on 6-12 December 2026 but falls outside the 2027 calendar.

## 6. Community yield

Seven active groups. **Sydney AI + Data** (formerly Data Science Sydney) is the largest by listed membership (7,632) and meets monthly with the UTS Business School's BIDA centre as host and sponsor, next on 3 December 2026. **Blockchain Sydney** (5,057 members, founded 2018) meets monthly with a printed sponsorship route and a 15 December 2026 end-of-year event. **GDG Sydney** (2,495 members) has a 9 December 2026 event and ran DevFest on 9 October 2026. **DataEngBytes Sydney** has a 17 December 2026 meetup and the only 2027 conference date published by a community in this set. **Claude Community Australia** runs free Sydney meetups, including one at Stone & Chalk Tech Central on 15 December 2026 and one at AWS Sydney on 17 December. **Vibe Thursday** is a free weekly Thursday-morning AI meetup at The Avenue in Chatswood. **Sydney AI Meetup** is a university-linked monthly seminar series (next listed 30 October 2026, symposium 25 November 2026 at UNSW).

Two intermittent. **AI Tinkerers Sydney** lists two events, both on 11 December 2025, and nothing in 2026. **Startup Grind Sydney** (5,824 members) lists virtual events only.

Two dormant. **ETHSydney** (631 members) last met on 25 March 2025. **Web3 Sydney** (2,875 members) has no event dated after 2019. Both are kept so their names are not mistaken for live chapters.

The honest shape: **the AI layer is organised around developer tooling and two university series, the Web3 layer is one large active monthly plus two dormant names, and the co-host route is unproven** — no captured group publishes venue-partnership language, so no co-host badge is claimed.

## 7. Holiday interaction

**The registry does not carry Australia.** The installed plan-event holiday registry edition lists 67 jurisdiction ids and none beginning `AU`; the AU, AU-NSW and AU-NSW:doe layers are being built in parallel. **No registry-derived holiday or school date is asserted in this bundle**, and no school break is claimed.

The NSW dates below are read from the NSW Government's public-holidays page (captured 2026-12-02), which is the state's own authority for them:

```
2027-01-01  New Year's Day                     Friday
2027-01-26  Australia Day                      Tuesday
2027-03-26  Good Friday                        Friday
2027-03-27  Easter Saturday                    Saturday
2027-03-28  Easter Sunday                      Sunday
2027-03-29  Easter Monday                      Monday
2027-04-25  Anzac Day                          Sunday
2027-04-26  Anzac Day additional public holiday Monday
2027-06-14  King's Birthday                    Monday
2027-10-04  Labour Day                         Monday
2027-12-25  Christmas Day                      Saturday
2027-12-26  Boxing Day                         Sunday
2027-12-27  Christmas Day additional holiday   Monday
2027-12-28  Boxing Day additional holiday      Tuesday
```

The same page prints a **restricted Bank Holiday on Monday 2 August 2027** and says explicitly that it is `not a declared public holiday`; it is recorded as a note, not a holiday.

What that means for candidate weekdays, stated without recommending any: **Australia Day falls on a Tuesday**, so the Australia Day long weekend is 23-26 January and the day itself is a weekday. **Easter is a four-day weekend from Friday 26 to Monday 29 March.** **Anzac Day falls on a Sunday** and its additional holiday is Monday 26 April. **The Christmas/New Year shutdown is the sharpest constraint**: Christmas Day 2027 is a Saturday and Boxing Day a Sunday, so NSW takes Monday 27 and Tuesday 28 December as additional public holidays, and the 24 December - 3 January block is a period when council venues, offices and caterers typically close. January 2027 itself opens immediately after the 2026-27 shutdown, so the first working week of the year follows a two-week closure.

## 8. Declared gaps for a reader

1. **No 2027 availability, hold or quote exists anywhere in this package.** Every record carries an availability question; nothing is a booking.
2. **The registry has no Australian layer.** No holiday date in this bundle comes from the registry, and no school break is asserted for Sydney at all. The NSW public-holiday list comes from the state government page and will need re-reading against the AU/AU-NSW layers when they land.
3. **One room publishes no price** (Stone & Chalk Tech Central) and 11 of the 25 priced records are eight-hour estimates from a printed hourly or stepped rate rather than a day rate.
4. **The twelve-hour preferred window is mostly unavailable.** Only six rooms can host the full printed 09:00–21:00 day (a seventh, Stanton Library, reaches 20:00); the City of Sydney rooms that close at 18:00 and the Crows Nest day rate that runs to 18:00 cannot host a 12-hour day as printed.
5. **The 09:00 start fails outright in three rooms and partly in three more** — Jack Byrne Hall, Littlebridge Hall and 119 Redfern Street open at 10:00 on every day; Ron Williams, Reginald Murphy and the Redfern Community Centre basement open at 17:00, 17:00 and 18:15 on weekdays (the first two are usable from 07:00 and 09:00 at weekends).
6. **Alcohol is unanswered on 11 records and banned on five.** No operator page in the set states that it holds its own on-premises licence for a hired room. The NSW route is recorded in `reviewed-inputs.json`: a limited licence – special event (or the single-function variant for a private function), lodged at least 28 days ahead, or a licensed caterer, or a hotel licensee's Function On Other Premises Authorisation.
7. **Food delivery is unanswered on all 26 records** and catering on 20.
8. **Screen is unknown on 20 records and wifi on 20.** Only four rooms confirm a screen and six confirm wifi.
9. **Thirteen records have an explicit transit unknown**, including every Sydney Town Hall room and both North Sydney Community Centre rooms; no stop is inferred from an address.
10. **Five coordinates are street-level, not building pins** (Redfern Oval, Darlinghurst, Booler, Darlington, Ron Williams); the other 21 are building or amenity matches.
11. **Photos are thin but real**: five operator images across four rooms, 22 rooms with none.
12. **The State Library of NSW, Gartner, InnovationAus, UTS and Tank Stream Labs lanes are blocked or dead** and contributed no record; the attempts are captured and listed in `captures/INDEX.md`.
13. **The Stone & Chalk guide still in print describes a closed address**, so six priced rooms are in `venues.closed.json` rather than the scored set; the live Tech Central venue publishes no room-level capacity or price.
14. **Stanton Library's two council pages disagree on its rate** ($65/hour and $300/day versus $62/hour and $290/day); the record cites both and asks which applies.
15. **SXSW Sydney is not recorded because it has ended**, on trade-press evidence, not an organiser page.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- City of Sydney — https://www.cityofsydney.nsw.gov.au/hireable-indoor-spaces and the 18 room pages under it (`180-george-street-community-space`, `meeting-room-customs-house`, `barnet-long-room-customs-house`, `treasury-room-sydney-town-hall`, `southern-function-room-town-hall`, `marconi-room-town-hall-house`, `community-hall-juanita-nielsen-community-centre`, `community-room-redfern-oval`, `multipurpose-space-119-redfern-street`, `small-hall-redfern-town-hall`, `room-ron-williams-community-centre`, `basement-redfern-community-centre`, `darlinghurst-community-space`, `room-reginald-murphy-community-centre`, `jack-byrne-hall-ultimo-community-centre`, `littlebridge-hall-ultimo-community-centre`, `booler-community-centre`, `darlington-activity-centre`), plus `performance-space-119-redfern-street` and `mary-mcdonald-centre` for the closed records
- North Sydney Council — https://www.northsydney.nsw.gov.au/directory-record/1557/library-conference-room, .../homepage/143/library-fees-and-charges, .../directory-record/1584/geddes-meeting-room
- North Sydney Community Centre — https://www.northsydneycentre.com.au/partyvenues/, .../product-category/venues/wattle-room/, .../product-category/venues/moreton-room/
- Crows Nest Centre — https://crowsnestcentre.org.au/venue-hire/room-hire-rates/, https://crowsnestcentre.org.au/contact-us/transport-and-parking/
- Kirribilli Neighbourhood Centre — https://www.kirribillineighbourhoodcentre.org/our-services/room-hire/packages/
- Stone & Chalk — https://www.stoneandchalk.com.au/sydney-tech-central, https://www.stoneandchalk.com.au/host-an-event; closed hub: https://stonechalk-assets.s3.ap-southeast-2.amazonaws.com/Sydney_Startup_Hub_Event_Spare_Hire_Guide_8dcce64130.pdf, https://luma.com/yi0agh3i, https://www.smartcompany.com.au/startupsmart/tech-central-stone-chalk-fishburners-sydney-startup-hub-closure/
- Communities — https://sydney.aitinkerers.org/; https://sydneyaimeetup.org/; https://www.meetup.com/data-science-sydney/; https://dataengbytes.com/sydney; https://gdg.community.dev/gdg-sydney/; https://claudecommunity.com.au/events; https://vibethursday.com/; https://www.meetup.com/blockchain-sydney/; https://ethsydney.github.io/; https://www.meetup.com/ethsydney/; https://www.meetup.com/web3sydney/; https://www.startupgrind.com/sydney/
- Calendar — https://auscryptocon.com/; https://www.sydneytechexpo.com/enterprise-tech-cloud-ai-expo; https://dataengbytes.com/sydney; https://www.vividsydney.com/; https://www.tcssydneymarathon.com/marathon; SXSW absence: https://meetings.skift.com/2026/01/15/sxsw-sydney-ends-after-three-year-run/
- Holidays — https://www.nsw.gov.au/about-nsw/public-holidays (registry has no AU layer; see §7)
- Liquor route — https://www.nsw.gov.au/business-and-economy/liquor-and-gaming/liquor-licensing/licence-types/limited; https://www.service.nsw.gov.au/transaction/apply-for-a-limited-liquor-licence-special-event
- FX — https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml (reference date 2026-12-01)
- Coordinates — https://nominatim.openstreetmap.org/search (per-address queries in `captures/geo/`)
