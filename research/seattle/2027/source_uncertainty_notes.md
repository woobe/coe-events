# Source uncertainty notes — Seattle 2027

Access date 2026-12-01. These are the places where a reader could reasonably misread this bundle, and what the evidence actually supports.

## 1. Capacity conflicts inside one operator

Seattle Public Library publishes two capacity pages that disagree:

- Auditorium — rates page "capacity: 275"; capacity page "Maximum capacity: 362".
- Level 4 Meeting Room 1 — rates page "maximum capacity: 200"; capacity page "Maximum capacity: 160" with layout rows "Theater Style 160 / Hollow Square 52 / Classroom Style 70".
- Level 4 Meeting Room 2 — rates page "maximum capacity: 75"; capacity page "Maximum capacity: 60".

The bundle records the **lower** figure in every case and keeps the pair as a verification question. It does not average them or pick the friendlier number.

## 2. Seattle Parks hours are session hours, not rental hours

The community-centre pages print building hours (for example Queen Anne "Sat: 9:00am-5:00pm"). The fee schedule prices rooms by the hour and says "Meeting room and gymnasium space is available only during times Department and Advisory Council programs are not scheduled." A printed building window therefore does **not** prove the room is free on a given Saturday. Every community-centre record carries an availability question for that reason.

The fee schedule also prints "Events with alcohol cannot be held during regular facility operating hours", which means an alcohol-serving evening is a Class C after-hours booking, not a daytime one.

## 3. Parks special-building rates exclude the real staff cost

The indoor brochure's headline rate ($280/hr Golden Gardens, $125/hr Alki, $80/hr Dakota) excludes a staff fee ($39/hr per staff; Golden Gardens requires two staff, $78/hr), a $39 booking fee, a $150 maintenance fee, a $250-$500 refundable deposit and a $75 alcohol fee. The recorded estimate is the room rate x 8 hours only; the note says what is excluded. A reader who treats $2,240 as the all-in Saturday cost will be short by several hundred dollars.

## 4. Hedged Wi-Fi and AV wording

- Golden Gardens: "includes two Televisions for AV needs and wifi, but are subject to functionality and recommend visiting".
- Dakota Place: "may have access to AV and Wifi, recommend visiting".
- Alki: no AV or Wi-Fi statement at all.

Golden Gardens is recorded `wifi_status: confirmed` because the operator prints that Wi-Fi is included; the hedge is quoted in the evidence and carried as a verification question. Alki stays unknown.

## 5. Rates that are not published

Seven rooms print no rate: Town Hall's Mehdi Reading Room ("By-the-hour rentals", no figure), Block 41 (no price on any space), MOHAI ("Please contact our Private Events team to request current rental rates"), both Fremont Abbey rooms ("Pricing varies by date and other factors, please submit a quote") and both Meydenbauer rooms. Their cost is unknown, not zero, and each carries a `cost_unknown` question.

Town Hall's rental FAQ mentions "the contracted six hours", which is the only hint at a minimum block; it is not a published rate.

## 6. Theatre Off Jackson's pause

The page prints both a rate table and "We are currently putting a pause on our rentals program." The record keeps the rate and the pause, and the first verification question is whether the programme is open at all. This is a paused programme, not a closed venue.

## 7. Geocoding method and tier

Photon (Komoot) refused connections from this host on every attempt (`curl: (7) Failed to connect to photon.komoot.io`) and Nominatim returned HTTP 403. Coordinates therefore come from the **US Census Geocoder** (`Public_AR_Current`), which interpolates a point along the printed street's address range. Every pin is `address_range_interpolation` tier — a street-level point, not a door. The matched address string for each query is stored in `captures/geo/summary.json`.

## 8. Holiday layers

- US and US-WA coverage each attest 2027-01-01..2028-01-07 in a single row.
- The SPS coverage row for the summer (2027-06-24..2027-08-25) is flagged `needs_human_verify` because neither SPS calendar prints a summer recess row; the span is the complement of the printed 23 June make-up day and 26 August TRI day.
- SPS single-day closures named in the coverage evidence (1 January, 18 January, 28 January, 31 May, 18 June) are not holiday rows in the registry, so they are not counted as school breaks here.
- Washington's list omits Columbus Day (the federal US row carries it on 11 October 2027) and adds Native American Heritage Day on 26 November 2027.
- **Conflict:** the registry records Juneteenth on **Friday 18 June 2027** (the federal substitute), while Seattle Public Library's own banner says "All locations ... will be closed on Juneteenth, Saturday, June 19." 19 June 2027 is a Saturday. The registry is used for the holiday layer and the library banner is recorded as a venue-closure conflict, not overwritten.

## 9. Community counts that are not local

- AI Tinkerers cites "281 cities, 148,000+ members" globally and prints 41 Seattle events in 12 months; the Seattle member count is not published.
- New Tech prints "60,000+ member community" for the whole Northwest network; the November 2026 Seattle edition shows 78 went.
- Startup Grind Seattle has 4,731 members but no event after 10 October 2024 → dormant, not fresh.

## 10. Calendar thinness

Four organiser-dated 2027 rows, all `major_other` logistics flags. No AI or Web3 2027 date is asserted: none of the eight captured groups publishes a 2027 event date yet, and Seattle Tech Week 2027 prints "Dates for Seattle Tech Week 2027 are TBD". The Seafair site prints "Seafair Weekend Festival JUL-AUG" without a 2027 date, so no Seafair row is recorded.
