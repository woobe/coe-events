# Venue discovery log — San Diego 2027

Access date **2026-12-02**. Research only: no store, no page, no render, no publish, no git, no registry edit, no memory-bank edit.

## Lanes opened and closed

1. **Platform lane (30 percent budget).** `venue_platform_instructions.py` returned `unknown city 'san-diego'` because the installed `cities.json` has no San Diego stub, and registry edits are out of scope. The registry's US platforms were probed directly anyway: Tagvenue's San Diego paths return HTTP 404 on every form tried (`/us/hire/meeting-rooms/san-diego`, `/us/rooms/san-diego/`, `/san-diego/`); Peerspace returns HTTP 403; Giggster returns HTTP 404 on the tried path; Splacer fails to connect. Disposition: **no platform coverage; standard web discovery used**, per the skill's fallback note.
2. **City of San Diego facilities.** `sandiego.gov` serves the Parks and Recreation fee schedule (PDF, 31 pages, effective 1 March 2026, updated 1 July 2026) and the Balboa Park building pages. Those give the only printed hire windows in the set (8 a.m. to 10 p.m.) and printed commercial hourly rates. Kept: Casa del Prado Majorca Room, Balboa Park Club Ballroom and Santa Fe Room, Recital Hall. `balboapark.org/balboa-park-private-events` supplied the printed addresses and capacities.
3. **San Diego Public Library special event spaces.** The library policy PDF prints a four-column 4-hour and 1-hour fee table with capacities for the Neil Morgan Auditorium, Mary Hollis Clark Conference Center, Shiley Special Events Suite, Price Reading Room and Qualcomm Dome Terrace. Kept: the three rooms that are bookable on their own. Price Reading Room and Qualcomm Dome Terrace are add-ons to the Shiley suite and outside library open hours, so they are not separate records.
4. **Eventective San Diego meeting-venue directory.** Six paginated directory pages yielded 254 listed meeting venues. 55 venue links were harvested; 30 detail pages were fetched and parsed for address, capacity, price range and amenity list. Kept 22 as records; the rest were rejected for cluster (Coronado, La Mesa, Del Mar, Vista, Escondido, Rancho Bernardo, Miramar, Mission Beach), for capacity under 40, or because they are restaurants rather than rooms.
5. **Direct operator pages.** Marriott La Jolla's event page printed a capacity chart, LCD projector and wireless internet, so it is the one non-Eventective hotel record. Hilton La Jolla Torrey Pines returns 403, Estancia La Jolla and the Conrad Prebys Performing Arts Center return 404, and the UCSD University Centers rate page renders its table only via script (the captured text has no prices), so no UCSD room is recorded.
6. **Venue directories checked and not used as evidence.** The San Diego Natural History Museum rentals page renders no rental content to the client (2,132 characters of navigation), and the City recreation-centre pages list rooms without capacities or rates. Neither produced a record.

## What was kept, by cluster

**Balboa Park (4).** Casa del Prado Majorca Room; Balboa Park Club Santa Fe Room; Balboa Park Club Ballroom; Recital Hall. All four print an 8 a.m.-10 p.m. window, a bring-your-own-caterer rule and a commercial hourly rate. The War Memorial Building was researched and **not recorded**: its printed address (3325 Zoo Drive) geocodes to the park's north edge rather than the Pan American Plaza building, and a pin on the wrong building is worse than an omitted record.

**Downtown/Gaslamp (8).** Central Library Neil Morgan Auditorium, Mary Hollis Clark Conference Center and Shiley Special Events Suite (printed 4-hour and hourly rates, exclusive caterer rule); Andaz Gallery; Hotel Indigo Restaurant/Lounge; IQ SmartCenter; University Club San Diego; Downtown Works.

**Little Italy/Waterfront (6).** Porto Vista Ballroom; Courtyard Downtown/Little Italy; InterContinental Ballroom; Manchester Grand Hyatt meeting room; Horton Grand event space; Hampton Inn Downtown meeting room (the only record whose page prints "WiFi's on us" and a named trolley stop other than Santa Fe Depot).

**North Park/Hillcrest (4).** Queen Bee's; 619 Spirits; Mission Hills Venue; FruitCraft.

**La Jolla/UTC (3).** Embassy Suites La Jolla; La Valencia Hotel; San Diego Marriott La Jolla. La Jolla is the thinnest cluster because its stock is hotel conference space priced by enquiry and its operator pages either 403 or 404.

**Kearny Mesa/Mission Valley (5).** Myst Hall @ Encore; Dance Headquarters; The Loft @ Spark; Handlery Hotel; Riverwalk Golf Club.

## Dropped and why

- **The Quin** (Gaslamp, 900 capacity) — no printed price and a nightclub room mix; kept out to keep the cluster's price coverage honest.
- **Flora The Venue** (150) — no printed price or amenity list in the capture.
- **Observatory North Park** (1,400) — a music hall far above the brief.
- **San Diego Museum of Art auditorium** (400) — museum rental priced by enquiry, no hours.
- **San Diego Central Library meeting rooms (non-event spaces)** — a 4-hour monthly cap, not a 09:00-17:00 product.
- **UCSD Price Center / The Loft** — the rate table did not render into the capture.
- **Coronado, La Mesa, Del Mar, Vista, Escondido, Rancho Bernardo, Miramar** listings — outside the five requested clusters.

## Count check

Thirty records, 27 named venue entries (the four Balboa Park rooms sit under three city facility pages and the three library rooms under one policy), 27 unique venue `source_url` values plus the fee schedule, permit site and library policy as rate and capacity sources. Cluster spread: Balboa Park 4, Downtown/Gaslamp 8, Little Italy/Waterfront 6, North Park/Hillcrest 4, La Jolla/UTC 3, Kearny Mesa/Mission Valley 5.
