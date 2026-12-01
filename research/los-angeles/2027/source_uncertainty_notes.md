# Source uncertainty notes — Los Angeles 2027

Access date 2026-12-01. These notes describe evidence limits; they do not upgrade any limit into a fact.

## Currency and tax

- Every recorded amount is already in USD, so no exchange-rate file is used in this bundle. The Vancouver and Rome bundles carry an FX artefact because their venues price in CAD and EUR; Los Angeles does not need one.
- US venue pages print prices with tax and service treatment unstated. The California statewide sales-tax rate is 7.25% with local district taxes on top, but no captured venue page prints a tax line, so no tax is added or assumed. Every priced record carries a final-quote question.

## Coordinates

- Photon (Komoot) was the geocoder; 17 responses are saved under `captures/geo/` with `summary.json`.
- 14 coordinates are building tier: the housenumber and street in the Photon response match the operator's printed address.
- 6 coordinates are **park areas**, not buildings: the City of Santa Monica meeting-room page prints room names and maximum occupancies but no street address, so Joslyn, Marine, Reed and Memorial parks resolve to the park polygon. Their addresses are recorded as the park name only.
- 1 coordinate is **street tier**: Lamanda Park Branch Library resolves to "South Altadena Drive" with no house number.
- SmogShoppe is a special case: the operator prints "2651 S La Cienega Blvd", while Photon places the venue polygon at "2651 Cullen Street" (the rear frontage of the same block). The reported coordinate is the Photon venue match, not the printed street line.

## Capacity

- Ten records carry `capacity_basis: venue_claim` because the operator prints a maximum guest count without a layout (e.g. Maxwell House "Up to 80 guests", FUMC "Church Lounge ... 50 people max", Santa Monica "60 max").
- La Pintoresca is recorded at 48 seated because the branch's own page prints "up to 48 people"; the library's Facilities List PDF prints "Maximum Seating: 53" for the same room. The conflict is carried in the record's verification question and in the gap list; 48 is used because it is the lower and more current figure.
- JANM, the Miles Memorial Playhouse, both Culver Hotel rooms and the Maxwell House first floor print no usable capacity and carry `0`/`unknown` (five records, all leads). No capacity is inflated to 50.
- The FUMC Fellowship Hall is not one of those five: its page prints "Fellowship Hall (175/300 people max)" and the record carries 175 as a venue claim.
- La Kretz Board Room 136 is recorded at 25 seated from the rental-list PDF, while the operator's own event-space page prints "Capacity: 18" for the same 512 sq ft room. The 18-vs-25 conflict is carried in the record rather than resolved; either figure keeps it a lead, because both are below the 40-seat core threshold.

## Hours and event windows

- Six Santa Monica park rooms print a bookable window of 08:00-23:00, so both the preferred 09:00-21:00 and the fallback 09:00-17:00 are supported there.
- La Kretz prints a weekday 08:30-17:30 window with after-hours and cleaning fees outside it; the fallback window is supported, the preferred 12-hour window is only available by paying the after-hours fee.
- The Maxwell House prints 09:00-17:00 Monday to Thursday with "Friday's and some weekends may be available"; the fallback window is supported on weekdays, and Saturday is a question.
- The two Pasadena library rooms open at 10:00, so a 09:00 start is not possible; they are recorded as `cannot_to_5` with the constraint named as the opening time rather than the closing time.
- Nine records publish no hire window at all (JANM, SmogShoppe, both Culver Hotel rooms, Miles, both FUMC rooms, the Maxwell House first floor and La Kretz Board Room); their `event_window_status` is `unknown` with a question.

## Alcohol and food

- No venue page publishes an alcohol permission for a rented room. The only explicit rules are prohibitions: Santa Monica parks ("Alcohol is not permitted in Santa Monica parks, indoor or outdoor") and FUMC Pasadena ("We do not allow smoking or alcohol on the premises").
- The Maxwell House prints "Professional Bartending Services from Maxwell House preferred vendors" for special events — that is a vendor requirement, not a licence held by the venue, and it is recorded as a booking-terms question.
- No venue page prints an outside-food or delivery rule. The Maxwell House prints "Catering services - BYO"; the Culver Hotel prints that all food and beverage for meetings is provided in-house; Santa Monica prints that kitchens and appliances are not available for public use.
- The Los Angeles County Environmental Health food pages returned HTTP 404 at access, so no county temporary-food-facility rule is cited; that is a declared gap, not a silent assumption.

## Transit

- No operator page in this set names a metro or bus stop. Every nearest station is an explicit unknown, not a stop inferred from the address. This is the weakest field in the bundle and is declared as gap 3.

## Photos

- Ten operator images across seven rooms were kept; each was checked for an HTTP 200/206 image response on 2026-12-01.
- `view_kind` is a keyword classification from the filename or alt text, never a visual inspection. Several kept images have no alt text at all, so their view kind rests on the room number in the filename (e.g. `LKIC-Space-127.jpg`).
- 14 rooms have no kept image: five of the six Santa Monica park rooms (Marine Park Auditorium has a kept operator image), the Miles Memorial Playhouse, the Maxwell House rooms (Squarespace CDN filenames carry no room name), the FUMC rooms (stock photography), SmogShoppe, the Culver Hotel Crystal Dining Room and the Pasadena Lamanda Park room.
- One kept image is weaker than the rest: JANM's `janm-barracks-gallery-rendering.png` has "rendering" in its filename and no alt text, so it may be an architectural rendering rather than a photograph of the space; its `interior` view kind rests on that filename keyword and the image should be re-checked before any page build uses it.
