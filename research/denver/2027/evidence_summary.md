# Evidence summary - Denver 2027, Run A (deep, from scratch)

Access date for every source: **2026-12-02**. Work root `/home/joe/repo_dev/coe-events`, research only - no store, no page, no render, no publish, no commit, no registry edit, no memory-bank edit. Currency USD, sources read in English.

## 1. What was produced

- `venues.raw.json` - **25 venue records from 8 operator organisations** (Denver Parks & Recreation, History Colorado, McNichols/Denver Arts & Venues, Denver Public Library, The Alliance Center, RedLine Contemporary Art Center, Thrive Workplace, Mile High Station), schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`), **24 of 25 with a numeric coordinate** traceable to a saved US Census Geocoder response under `captures/geo/` (all address-range interpolation tier).
- `venues.shortlist.json` - scorer output: **0 eligible / 21 shortlist_ready / 4 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date).
- `venues.closed.json` - **0 records**. No Denver venue in the capture set is closed.
- `communities.raw.json` - **10 records**: 5 active, 5 intermittent; **10 of 10 carry a stored public contact route**; Denver AI and Denver Data Dialogues are the two records with `cohost_open: true`.
- `calendar_conflicts.json` - **2 organiser-dated 2027 rows**: ETHDenver (`related`) and FAN EXPO Denver (`major_other`).
- `photos.raw.json` - inventory for all 25 rooms: **8 verified operator images across 8 rooms**, 17 rooms with no image that identifies the room, each with a recorded reason.
- `city_input.json`, `reviewed-inputs.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`, `price_evidence_usd.md`.
- `captures/` - saved HTML pages and their text extractions, 4 PDFs with text extractions, 14 Census geocoder responses plus three Mile High Station retry responses (all in `captures/geo/`), and the failed-lane bodies. `captures/INDEX.md` lists every source.

Cluster spread: **LoDo / Union Station 4** (three Alliance Center rooms, Mile High Station), **CBD / 16th Street 10** (four History Colorado rooms, two McNichols rooms, four Central Library rooms), **RiNo 3** (three RedLine rooms), **LoHi / Highland 1** (Highland Recreation Center Ballroom), **Cherry Creek 1** (Thrive Think Tank), **other walkable / neighbourhood 6** (Glenarm, La Alma, Carla Madison, Platt Park, Scheitler, Barnum recreation centres).

## 2. Real yield, and why it looks like this

Denver is a **municipal-and-nonprofit room market with a thin layer of priced commercial venues**, and its prices are unusually low.

- **Price is mostly public, and very low.** 17 of 25 rooms print a rate. The priced set runs from **USD 432.00** (five Denver Parks recreation-centre rooms at USD 54/hour × 8 hours for the 09:00-17:00 fallback) to **USD 3,500.00** (RedLine Main Exhibition Space, per event). **No record is over the USD 5,000 soft budget** - the budget is not the constraint in Denver. Nine rooms cost USD 650 or less for an eight-hour block: five Denver Parks rooms at USD 432, History Colorado's Ballantine Classroom at USD 550 weekday full day and 3rd Floor Boardroom at USD 600 weekday full day, and Platt Park and Barnum at USD 648. Denver Parks prices rooms by the hour (USD 54-81/hour) and History Colorado prices half-day and full-day blocks by day type.
- **The 09:00 start is the real filter, and so is the 17:00 finish.** 6 rooms print a window that covers 09:00-17:00: History Colorado's Ballantine Classroom, 3rd Floor Boardroom and Martin Foundation Room (daytime hire 'event to conclude by 5:00 PM'), Glenarm Recreation Center (Mon-Thu 6:00 a.m.-8:00 p.m.), Carla Madison Recreation Center (Mon-Fri 5:30 a.m.-8:00 p.m.) and Scheitler Recreation Center (Mon-Thu 6:00 a.m.-8:30 p.m.). 8 rooms cannot reach 17:00 on their printed hours: Cafe Rendezvous sells an evening block only, the three Central Library rooms that print Saturday-Sunday 11am-5pm, Highland and Platt Park close at 16:00 and are shut at weekends, and La Alma and Barnum open at 10:00. **11 rooms publish no clock interval at all** (three Alliance Center rooms, Mile High Station, two McNichols rooms, Central Library Park View, three RedLine rooms, Thrive). **No room publishes the brief's 09:00-21:00 window.**
- **Capacity is rarely the problem, but small rooms are common.** 18 rooms sit between 50 and 100. Three priced rooms are below 40 and are leads: McNichols Map Conference Room (25 conference), RedLine Reception Area (30 seated) and Thrive Think Tank (32). Two sit above the comfortable 50-125 band: RedLine Main Exhibition Space (140 lecture, 90 at tables) and Mile High Station (1,200 venue claim); the History Colorado Martin Foundation Room sits at the top of the band (120 banquet / 130 theatre).
- **Alcohol is a licensing question and a prohibition line.** Denver Parks prints 'Alcoholic beverages, smoking, and the use of smoking devices are prohibited' for every recreation-centre room, which is the only explicit rule in the capture set; The Alliance Center allows alcohol 'brought in for some private events only'; the other 15 records publish nothing. No venue page publishes an alcohol permission for a rented room, and no record is an explicit yes.
- **Transit is thin.** Three records, all in one building, name a stop on their own page: the three Alliance Center rooms print 'less than a block from Union Station'. RedLine's Main Exhibition Space prints 'close to the light rail and many bus stops' without naming one, which is recorded as unnamed rather than as a stop. The other 21 records carry an explicit per-record unknown in `evidence.transit` ('the nearest stop is unknown, not inferred'); no stop is inferred from an address.
- **Technical readiness is thin.** Screen is confirmed on 7 rooms (three History Colorado daytime rooms, three Central Library rooms and Thrive), explicitly absent in Cafe Rendezvous, and Wi-Fi is confirmed on 1 (Thrive only). Recording is nowhere confirmed. **Access is unprinted on 24 of 25 records**: no captured page states step-free entry, lift or an accessible WC, and Park View's inclusive-restroom and accessible-stall line is a restroom-level partial only.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 21
lead: 4
top selectable: Carla Madison Recreation Center - Multi-Purpose Room (score 0.7827, tier shortlist_ready)
```

Top of the shortlist by score (from `venues.shortlist.json`):

```
0.7827  Carla Madison Recreation Center - Multi-Purpose Room  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.7827  Glenarm Recreation Center - Multi-Purpose Room  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.7827  Scheitler Recreation Center - Ballroom  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required
0.7327  Highland Recreation Center - Ballroom  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_window_not_supported
0.7327  La Alma Recreation Center - Multi-Purpose Room  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_window_not_supported
0.7241  Barnum Recreation Center - Ballroom  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_window_not_supported
0.7241  Platt Park Recreation Center - Ballroom  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_window_not_supported
0.7000  Denver Public Library - Central Library Park View  cost_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
0.6750  Denver Public Library - Central Library 7th Floor Training Room  cost_unknown,wifi_unknown,availability_unconfirmed,duration_window_not_supported
0.6750  Denver Public Library - Central Library Gates Meeting Room  cost_unknown,wifi_unknown,availability_unconfirmed,duration_window_not_supported
0.6750  The Alliance Center - Continental Divide Room  cost_unknown,screen_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
0.6750  The Alliance Center - Hub Cafe  cost_unknown,screen_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
0.6750  The Alliance Center - Sustainability Center  cost_unknown,screen_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
0.6530  History Colorado Center - Ballantine Classroom  wifi_unknown,availability_unconfirmed,final_quote_required
0.6500  Denver Public Library - Central Library Vida Ellison Gallery  cost_unknown,screen_unknown,wifi_unknown,duration_window_not_supported
0.6470  History Colorado Center - Martin Foundation Room  wifi_unknown,availability_unconfirmed,final_quote_required
0.5910  History Colorado Center - 3rd Floor Boardroom  capacity_40_49,wifi_unknown,availability_unconfirmed
0.5680  History Colorado Center - Cafe Rendezvous  screen_unavailable,wifi_unknown,availability_unconfirmed,final_quote_required,duration_window_not_supported
0.5530  RedLine Contemporary Art Center - Project Space  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.5450  McNichols Building - Community Gallery  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
0.4050  RedLine Contemporary Art Center - Main Exhibition Space  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
```

The four leads, and why each is a lead rather than a shortlist option:

```
McNichols Building - Map Conference Room  screen_unknown,wifi_unknown,availability_unconfirmed,final_quote_required,duration_unconfirmed
Mile High Station  oversized_capacity,cost_unknown,screen_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed,map_location_unknown
RedLine Contemporary Art Center - Reception Area  screen_unknown,wifi_unknown,availability_unconfirmed,duration_unconfirmed
Thrive Workplace Cherry Creek - Think Tank  availability_unconfirmed,final_quote_required,duration_unconfirmed
```

McNichols Map Conference Room (25 conference / 50 reception), RedLine Reception Area (30 seated / 50 standing) and Thrive Think Tank (32) are below the brief's 50 seated. Mile High Station carries a material capacity question (a 1,200-person venue claim with no room-level capacity), no price, no hire window and an unsourced pin.

No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions. Not one record has all four, and every record carries at least an availability question because no 2027 availability is published anywhere.

## 4. Verification output

```
venue records: 25
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 24/25 (all address_range_interpolation, US Census Geocoder)
geo responses saved: 14 address queries + summary.json (+3 Mile High Station retries, all failed)
records with a printed price or rate: 17   unpriced: 8   priced range: USD 432-3,500
records naming a transit stop on their own page: 3 (one building)   unnamed rail/bus reference: 1   explicit unknown: 21
access recorded per record: 25 (1 partial restroom-level, 24 unknown)
event-window status sourced: 14 (6 allows_to_5, 8 cannot_to_5)   unknown: 11
screen confirmed: 7   Wi-Fi confirmed: 1   recording confirmed_good: 0   likely_good: 0
alcohol no: 7/25   alcohol route_only: 3/25   alcohol unknown: 15/25   alcohol yes: 0/25
food-delivery unknown: 25/25
catering: outside_allowed 14 / unknown 11
decision_checks present (catering, food_delivery, alcohol): 25/25
over soft budget: 0
capacity basis: venue_claim 25
communities: 10 (5 active, 5 intermittent) with 10 stored contact routes
calendar rows: 2
```

Photos (`photos.raw.json`):

```
rooms inventoried: 25
verified operator images kept: 8
rooms with >=1 verified image: 8
rooms with 0: 17
```

`view_kind` is asserted only where the operator's own alt text or filename names the room or the building; nothing is labelled from a visual inspection. Two interiors are kept for the Alliance Center (Continental Divide Room, Sustainability Center), one for the Hub Cafe by filename, plus Mile High Station, the RedLine Project Space, Thrive's Think Tank, Carla Madison's multipurpose room and Scheitler's multipurpose room. The McNichols Building image is withheld because its alt names the building, not the room or floor; no History Colorado or Denver Public Library image is kept because neither operator exposes a room-level image URL.

## 5. Calendar yield

Two organiser-dated 2027 rows, each read from the organiser's own page:

- **ETHDenver 2027** - 2027-03-24..25, Denver (venue not named on the page). The organiser's site prints 'March 24 & 25, 2027 - Denver' and 'The original blockchain festival. 10th edition.' Logistics record: `related`, severity `high`.
- **FAN EXPO Denver 2027** - 2027-07-02..05, Colorado Convention Center. The organiser page prints 'FAN EXPO Denver Returns July 2-5, 2027' and the venue. Logistics record: `major_other`, severity `none`.

No other row is recorded, and that is an honest result rather than an oversight. **FinAi Banking Summit** (2027-03-01..02) appears on miragather.com but `finai.events/banking` returned HTTP 403, so it cannot be organiser-verified and is not recorded. **Colorado Startup Week** prints only 'Sept. 14-18, 2026'. **Great American Beer Festival**, **Denver March Powwow** and **Denver Film Festival** either did not respond or printed no 2027 date. **An AI Tinkerers Denver chapter could not be confirmed** - denver.aitinkerers.org redirects to the global site, the captured global page shows no Denver city entry, and aitinkerers.org/all_cities returned HTTP 403, so the city list behind it is only partly visible; the Luma Decentralized AI Days past calendar contains no occurrence of 'Denver'.

The shape, recorded without ranking any week: late March carries ETHDenver; the first weekend of July carries a four-day convention at the Colorado Convention Center across the Independence Day weekend. **No date is recommended here.**

## 6. Community yield

Five active in-person groups. **Denver Data Dudes and Dudettes** (2,147 members) runs a monthly low-key data/AI happy hour on the second or third Tuesday, last recorded at The Crypt on 29 October 2026. **Denver AI and Machine Learning Group** (723 members) runs monthly talks plus a weekend study group at Trimble in Westminster, last recorded 8 November 2026. **Denver Data Dialogues** (1,257 members, hosted by Datalere) meets the second Tuesday at the Washington Street Community Center and prints a food-sponsorship and speaking route. **AAIF Community Denver** (Agentic AI Foundation, under the Linux Foundation) met at Code Talent on 16 November 2026. **Denver Python Users Group** (883 members) runs a monthly meetup and weekend study sessions, with 2027 dates already posted.

Five intermittent. **Denver AI** (2,723 members) is the largest AI list and prints a monthly fourth-Wednesday cadence plus a 10 December 2026 session at the Denver Press Club, but that listing is in the future relative to the access date, so it is graded intermittent rather than active; it is also the only group printing a sponsorship ask ('seeking beer and pizza sponsors') and therefore one of two `cohost_open` records. **PyData Denver** (1,681 members) lists only the online PyData Global 2026. **AIDEN (A.I. Denver)** prints 'every third Wednesday' but no dated session, and meets in Lakewood. **Rocky Mountain AI Interest Group** reports 11 subgroups across Denver, Boulder, Fort Collins and Colorado Springs with the University of Denver and Code Talent as hosts, but its events widget failed to load. **The Space** is Denver's Bitcoin venue on Franklin Street, with a quarterly Women in Bitcoin meetup on its calendar but no printed date.

The honest shape: **the data audience is large and meets monthly; the AI builder audience meets monthly in several separate rooms; Web3 is one venue calendar plus ETHDenver; the startup layer is a September week rather than a group.**

## 7. Holiday interaction (from the registry, not invented)

Source: the plan-event holiday registry edition **9be2c344** - the **US**, **US-CO** and **US-CO:dps** rows, read-only; the US-CO and US-CO:dps rows are identical in edition 3778bbbb, the edition installed at build time, and both carry 12 US-CO and 16 US-CO:dps rows. Edition e37cb4cc carries no US-CO or US-CO:dps rows and is not the source for this section.

Federal (US) holidays in 2027, as held in the registry:

- 2027-01-01 New Year's Day - Friday
- 2027-01-18 Birthday of Martin Luther King, Jr. - Monday
- 2027-02-15 Washington's Birthday - Monday
- 2027-05-31 Memorial Day - Monday
- 2027-06-18 Juneteenth National Independence Day - Friday
- 2027-07-05 Independence Day - Monday
- 2027-09-06 Labor Day - Monday
- 2027-10-11 Columbus Day - Monday
- 2027-11-11 Veterans Day - Thursday
- 2027-11-25 Thanksgiving Day - Thursday
- 2027-12-24 Christmas Day - Friday
- 2027-12-31 New Year's Day - Friday

Colorado (US-CO) rows. **Colorado's October holiday is not Columbus Day**: the state observes Frances Xavier Cabrini Day on the first Monday, 2027-10-04, while the federal Columbus Day row falls on 2027-10-11.

- 2027-01-01 New Year's Day - Friday (actual)
- 2027-01-18 Martin Luther King, Jr. Day - Monday (actual)
- 2027-02-15 Washington-Lincoln Day (President's Day) - Monday (actual)
- 2027-05-31 Memorial Day - Monday (actual)
- 2027-06-18 Juneteenth - Friday (substitute)
- 2027-07-05 Independence Day - Monday (substitute)
- 2027-09-06 Labor Day - Monday (actual)
- 2027-10-04 Frances Xavier Cabrini Day (formerly Columbus Day) - Monday (actual)
- 2027-11-11 Veterans Day - Thursday (actual)
- 2027-11-25 Thanksgiving Day - Thursday (actual)
- 2027-12-24 Christmas Day - Friday (substitute)
- 2027-12-31 New Year's Day (2028) - Friday (substitute)

Denver Public Schools (US-CO:dps) breaks and no-class days touching 2027:

- 2026-12-21..2027-01-01 Winter Break - Monday
- 2027-01-04 Planning and Professional Learning Day (no classes) - Monday
- 2027-01-18 Martin Luther King, Jr. Day - Monday
- 2027-02-15 Presidents' Day - Monday
- 2027-02-26 Planning and Professional Learning Day (no classes) - Friday
- 2027-03-29..2027-04-02 Spring Break - Monday
- 2027-04-30 Planning and Professional Learning Day (no classes) - Friday
- 2027-05-31 Memorial Day - Monday
- 2027-06-05..2027-08-22 Summer Break - Saturday
- 2027-06-18 Juneteenth (observed) - Friday
- 2027-09-06 Labor Day - Monday
- 2027-10-11 Conference Day (no classes) - Monday
- 2027-10-12 No Classes (vacation or staff learning day) - Tuesday
- 2027-11-01 Vacation Day (no classes) - Monday
- 2027-11-22..2027-11-26 Thanksgiving Break - Monday
- 2027-12-20..2028-01-03 Winter Break - Monday

What that means for candidate weekdays, stated without recommending any:

- **State-office closures.** The US-CO rows are the days Colorado state offices close, and every one falls on a weekday in 2027 (Friday, Monday or Thursday): 1 January (Friday), 18 January (Monday), 15 February (Monday), 31 May (Monday), 18 June (Friday, the Juneteenth substitute), 5 July (Monday, the Independence Day substitute), 6 September (Monday), 4 October (Monday, Cabrini Day), 11 November (Thursday), 25 November (Thursday), 24 December (Friday, the Christmas substitute) and 31 December (Friday, the 2028 New Year substitute).
- **Named-only days.** The registry's US-CO layer carries no named-only row: every Colorado row is on the state's own office-closure schedule (the State of Colorado Holiday Schedule FY 2026-27 and the 2027 Judicial Department schedule). Names that sit outside this registry edition - Colorado Day on 1 August, Cesar Chavez Day on 31 March - are **not** asserted here because no captured authority page for them is in this package.
- **The federal and state layers diverge in October only.** Federal Columbus Day is 2027-10-11; Colorado's Cabrini Day is 2027-10-04. Both are Mondays in the same month.
- **No federal or Colorado holiday row falls on a Saturday in 2027.** Every stored row is a weekday. The two statutory dates that fall on a Saturday - Christmas Day 25 December 2027 and New Year's Day 1 January 2028 - are stored as their Friday substitutes, 24 and 31 December 2027. A Saturday event therefore never collides with a stored public-holiday row, but the Friday before and the Monday after several do.
- **DPS starts in late August, not early August.** The registry's 2027-28 calendar prints the first day of school K-12 as **23 August 2027**; the brief's phrase 'early August start' does not match the held row. The preceding summer break is recorded as 2027-06-05..2027-08-22 and is flagged `needs_human_verify` because both of its bounds are derived (last day 4 June 2027, first day 23 August 2027) rather than printed as a break.
- **The winter break is long.** DPS is out from 20 December 2027 to 3 January 2028, and the Thanksgiving break runs 22-26 November 2027. The early-October conference day (11 October) and the 12 October no-class day sit in the same week as the federal Columbus Day.
- **Registry coverage, honestly.** US and US-CO each attest 2027-01-01..2028-01-07. US-CO:dps coverage is three rows: 2027-01-01..2027-06-04, 2027-06-05..2027-08-22 (flagged) and 2027-08-23..2028-01-07. DPS single-day 'Holidays/No Classes' rows are stored as school_holiday rows and are listed above. There is no City and County of Denver municipal row in the registry, so no city holiday is asserted.

## 8. Every gap, stated

1. No 2027 availability, hold or quote exists anywhere in this package. Every record carries an availability question; nothing is a booking.
2. Eight of 25 rooms publish no price: the three Alliance Center rooms, Mile High Station and the four Denver Public Library rooms. Their cost is unknown, not zero.
3. Three records, all three rooms of one building (The Alliance Center), name a transit stop on their own captured page: they print 'less than a block from Union Station'. RedLine's Main Exhibition Space prints 'close to the light rail and many bus stops' without naming a stop, so it is recorded as unnamed. The other 21 records carry an explicit per-record unknown in evidence.transit; no stop is inferred from an address.
4. Coordinates are Census address-range interpolations, not doors. One of 25 pins is unsourced: the US Census Geocoder returned no match for Mile High Station's printed address, and its only near match resolved to 2027 E Colfax Ave (a different street), which is recorded as a failed lookup rather than used.
5. Accessibility is unanswered at venue level on 24 of 25 records. No captured Denver venue page prints an accessibility statement (step-free entry, lift, accessible WC); the DPL guide's only concrete line is Park View's 'dedicated, all-gender restrooms designed for comfort, privacy, and accessibility' and '2 accessible stalls', which is a restroom statement, not step-free entry, and is graded partial. Every record carries evidence.access and no access claim is made beyond the captured text.
6. The 09:00 start fails in 8 of 25 rooms and is unproven in 11: History Colorado's Cafe Rendezvous sells an evening block only; three Denver Public Library rooms print Saturday-Sunday 11am-5pm (Gates, 7th Floor Training Room, Vida Ellison), while Park View prints 'Flexible - available upon request' and sits in the unknown group; Highland and Platt Park close at 16:00 on weekdays and are shut at weekends; La Alma and Barnum open at 10:00. No room publishes a 09:00-21:00 window.
7. Eleven rooms publish no hire window at all (three Alliance Center, Mile High Station, two McNichols, Denver Public Library Park View, three RedLine, Thrive Cherry Creek), so a 12-hour day cannot be shown to fit there.
8. Alcohol is prohibited on 7 records (Denver Parks), a route on 3 (The Alliance Center) and unknown on 15. No venue page publishes an alcohol permission for a rented room. The Colorado Liquor Enforcement Division host did not resolve from this work host, so no state licence fee or filing window is cited.
9. Food delivery is unknown on 25 of 25 records. Catering is outside_allowed on 14 (7 Denver Parks, 3 Alliance Center, 4 Denver Public Library) and unknown on 11.
10. Wi-Fi is confirmed on 1 room (Thrive Cherry Creek) and screen on 7 (three History Colorado daytime rooms, three Denver Public Library rooms, Thrive Cherry Creek); History Colorado's Cafe Rendezvous states that basic A/V is not available, and 24 records publish no Wi-Fi statement.
11. Photo coverage is thin: 8 images across 8 rooms; 17 rooms have no image that identifies the room, each with a recorded reason.
12. RiNo is covered by one operator only (RedLine, three rooms). Posner Center, INDUSTRY RiNo Station, The Source and Green Spaces publish no room-level capacity or rate on a captured page, so they are declared gaps rather than records.
13. Cherry Creek is covered by one room with a printed price (Thrive Cherry Creek Think Tank, 32 people) and it is below the 50-person brief. The page says a Training Room for 13-80 exists but prints no price, so the cluster cannot be closed.
14. LoDo/Union Station is covered by one operator (The Alliance Center, three rooms) plus Mile High Station. No Union Station hotel meeting room rate was captured; The Crawford Hotel and Union Station pages returned 404.
15. Denver Tech Center has no record at all. Office Evolution's DTC page timed out or returned 504 on every attempt and no DTC venue with a printed room rate was captured.
16. The 2027 calendar has 2 organiser-dated rows. FinAi Banking Summit (2027-03-01..02) appears on miragather.com but its organiser page returned HTTP 403, so it is not recorded. Great American Beer Festival, Denver March Powwow and Denver Film Festival printed no 2027 date or did not respond; Colorado Startup Week's site prints only 'Sept. 14-18, 2026'.
17. No AI Tinkerers Denver chapter could be confirmed: denver.aitinkerers.org redirects to the global site, the captured global page shows no Denver city entry, and aitinkerers.org/all_cities returned HTTP 403 (the Cloudflare body is saved as aitinkerers_all.html), so the city list behind that page is only partly visible. This is 'not confirmed', not evidence that no Denver chapter exists.
18. The miragather.com pages are JavaScript-rendered; the two Denver 2027 rows were read from the saved page's embedded JSON, and an unknown number of further rows may sit behind pagination that the capture does not include.
19. No venue is closed in the capture set, so venues.closed.json is empty. This is a finding about the captured pages, not a claim that no Denver venue has closed.

## Sources

Every source is listed with its URL, access date and captured file in `captures/INDEX.md`. Primary pages cited by records:

- Denver Parks & Recreation - https://www.denvergov.org/files/assets/public/v/2/parks-and-recreation/documents/rentals-amp-permits/inventorylist_recreationcenterrooms.pdf ; https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Parks-Recreation/Recreation-Centers-Pools/Activities/Recreation-Center-Rentals/Recreation-Center-Room-Rentals ; the eight centre pages (Highland, Glenarm, La Alma, Carla Madison, Platt Park, Scheitler, Barnum)
- History Colorado Center - https://pricing-sheets.s3.amazonaws.com/concierge/19463-671a6b69-f7ec-4cb2-87be-7f973e030b87.pdf
- McNichols Civic Center Building - https://www.mcnicholsbuilding.com/private-events-rentals/capacity-and-rates
- Denver Public Library - https://www.denverlibrary.org/sites/dplorg/files/Accessible%20PDFs/Event%20Rental/Accessible_DPL_Event%20Rental%20Guide%202026.pdf ; https://www.denverlibrary.org/meeting-spaces
- The Alliance Center - https://www.thealliancecenter.org/event-spaces
- RedLine Contemporary Art Center - https://www.redlineart.org/event-rental
- Thrive Workplace Cherry Creek - https://thriveworkplace.com/locations/cherry-creek/
- Mile High Station - https://www.milehighstation.com/
- Communities - https://www.meetup.com/meetup-group-zpqvmxup/ ; https://www.meetup.com/denverml/ ; https://www.meetup.com/denver-data-dudes-dudettes/ ; https://www.meetup.com/data-science-dtc/ ; https://www.meetup.com/pydata-denver/ ; https://www.meetup.com/denverpython/ ; https://luma.com/ldfe9s74 ; https://luma.com/edj6zkr8 ; https://rmaiig.org/ ; https://luma.com/the-space-events
- Calendar - https://ethdenver.com/ ; https://fanexpohq.com/fanexpodenver/ ; https://miragather.com/ ; https://aitinkerers.org/ ; https://luma.com/decentralized_ai_events?period=past
- Coordinates - https://geocoding.geo.census.gov/geocoder/locations/onelineaddress (per-address queries in `captures/geo/summary.json`)
- Holidays - plan-event registry, edition 9be2c344 (read-only; US, US-CO and US-CO:dps rows only; CO/DPS rows identical in edition 3778bbbb)
