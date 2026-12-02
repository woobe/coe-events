# Venue discovery log - Denver 2027

Access date 2026-12-02. Research only: no store, no page, no render, no publish, no git, no registry edit.

## Platform-first step

`venue_platform_instructions.py --city denver-co-us` refused the slug: `unknown city 'denver-co-us'; the city must be an existing cities.json slug or alias`. Denver is not in the plan-event city registry, so no bookable-marketplace lane was opened. **No active platform coverage in registry; standard web discovery used.**

## Search order and what it yielded

1. **Denver Parks & Recreation.** The Recreation Center Room Inventory PDF (dated 1.29.26) prices 40+ rooms by the hour with maximum capacities, and the rentals page prints the catering, alcohol, equipment and booking rules. This is the single richest price source in the city: 7 rooms recorded.
2. **History Colorado Center.** The daytime/evening rate sheet prints per-room capacity, square footage and weekday/weekend/half-day/full-day fees, with basic A/V included. 4 rooms recorded.
3. **McNichols Civic Center Building (Denver Arts & Venues).** The capacity-and-rates page prints 2024 rates (last revision 4/5/24) and a room capacity table. 2 rooms recorded.
4. **Denver Public Library Central Library.** The 2026 Event Rental Guide prints room capacities, hours, AV and furniture, but every room says 'Rental Fee: Fill out inquiry form'. 4 rooms recorded with cost unknown.
5. **The Alliance Center (LoDo).** Four event spaces with printed capacities, AV and staff included, outside food allowed — and no price. 3 rooms recorded.
6. **RedLine Contemporary Art Center (RiNo).** Three spaces with printed fees and capacities. 3 rooms recorded.
7. **Thrive Workplace Cherry Creek.** Hourly meeting-room prices printed, but the only priced room holds 32 people. 1 room recorded.
8. **Mile High Station (LoDo).** A 1,200-person venue claim, no room-level capacity, no price, no hire window, and no geocoder match. 1 record, lead.

## Assessed but not recorded

- **Posner Center for International Development (RiNo).** The policies-and-pricing PDF prints alcohol rules ('The sale of alcohol is strictly prohibited') and building-entry rules, and points to the website for hourly rates; the website prints no room rates and the room pages render capacities client-side. No capacity or price could be captured, so no record was written.
- **INDUSTRY RiNo Station.** The page names conference rooms, event space and RTD Bus Route 12 at 38th & Marion, but prints no room capacity or rate. Not recorded.
- **The Bindery (LoHi).** The events page is a menu with no capacity, price or hire terms in the extraction. Not recorded.
- **The Curtis Hotel.** Meeting-space page prints square footage and ballroom capacities (250-500) but no rate and no 50-person room capacity. Not recorded.
- **Denver Press Club.** Prints hours 'Tues-Fri: 4 p.m.-10 p.m.' and a rental page, but no capacity or rate in the captured page. Not recorded.
- **Denver Art Museum.** The event-rental page describes in-house catering and an insurance fee, but the fee tables did not render in the captured text. Not recorded.
- **Green Spaces, Office Evolution DTC, WeWork Denver, Industrious Denver, The Crawford Hotel, Union Station, The Source Hotel, Dairy Block, Clayton Members Club, Denver Central Market.** All failed at the fetch layer (000/403/404/504); see `captures/INDEX.md`.

## Dropped rooms inside a kept operator

- Denver Parks rooms under 40 capacity (Highland Classroom B and D at 25, Ashland, Scheitler Peterson, College View, Montbello Classroom) were not written: they cannot host a 50-person brief and would only pad the count.
- Denver Parks rooms at or above 148 capacity (Cook Park Multi-Purpose + Classroom C at 150, Southwest A+B at 148, Montbello A + Fitness Studio at 150, Green Valley Ranch A+B at 175) were not written: the brief is 50 people and the scorer penalises 160+.
- History Colorado's Anschutz Hamilton Hall (350 banquet / 500 theatre) and the Colorado Room (250 banquet / 380 theatre), and McNichols' second and third floors (500 banquet), were not written: far oversized for 50.
- RedLine's Main Exhibition Space was kept despite 140-lecture capacity because its seated-at-tables figure is 90 and it is the only printed-rate RiNo room that can hold 50.

## Result

25 rooms from 8 operators: 21 shortlist_ready, 4 lead, 0 eligible. 17 publish a printed price or rate (USD 432-3,500), 8 do not. Cluster spread: CBD/16th Street 10, Other neighbourhoods 6, LoDo/Union Station 4, RiNo 3, LoHi/Highland 1, Cherry Creek 1.

Window grades: 6 allows_to_5, 8 cannot_to_5, 11 unknown.
