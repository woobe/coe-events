# Venue discovery log - Melbourne 2027

Access date for every source: **2026-12-02**. 26 rooms retained from 26 operator room pages plus the City of Melbourne bookable-spaces summary and the Yarra fees-and-charges page.

## Lanes opened

- **City of Melbourne libraries and community hubs (CBD, Southbank, Docklands, Carlton, East Melbourne).** The bookable-spaces summary prints capacity, AV and commercial hourly cost for every library and hub room. Individual facility pages supplied the hire window, address and getting-there text. The site is behind an AWS WAF challenge: plain HTTP fetches return a 202-percent HTML challenge page, so the pages were rendered with headless Chromium and the rendered HTML is saved. 13 rooms were retained from this lane (Majorca Room, five Multicultural Hub rooms including four scored, narrm ngarrgu, Boyd Assembly Hall, Library at The Dock Activity Room and Performance Space, Community Hub at The Dock, Kathleen Syme MP1 and MP2, East Melbourne Library).
- **Yarra City Council (Fitzroy/Collingwood/Richmond).** The fees-and-charges page prints one rate card per room class (town halls, large community rooms, medium community rooms, library meeting rooms) effective to 30 June 2027. Each of the 13 venue pages prints its own capacity, facilities, conditions and fee table. 13 rooms were retained.
- **Commercial conference and coworking lanes.** Cliftons Melbourne (Level 1, 505 Little Collins Street) prints per-person pricing only ("Room Only (Full Day): From $68 ex GST per person"), so no room-level price can be recorded without a room capacity; it contributed no record. Christie Spaces (454 Collins Street) prints serviced-office and meeting-room copy but no event-room price in the captured page. ACMI, Carlton Neighbourhood Learning Centre and Collingwood Neighbourhood House were captured by an earlier pass but did not yield a room-level 2027 price and capacity pair that could be verified at the required standard; they are unused working files in `captures/`, not cited sources.
- **Closed lane.** York Butter Factory / YBF Ventures is kept separately in `venues.closed.json` after SmartCompany's November 2021 liquidation report and a "Now Closed" listing.

## Why 26 and not more

The brief asks for 20-30 rooms. The retained set covers all four named clusters plus a three-room CBD fringe: CBD 6, CBD fringe 3, Southbank/Docklands 4, Fitzroy/Collingwood 7, Cremorne/Richmond 6. Adding more City of Melbourne rooms would have meant more 8-16 person rooms (Blue Room, Drill Hall etc.) that do not fit 50 people; adding commercial rooms would have meant quoting per-person prices with no room capacity. The 26 retained records all print a capacity near the brief and a room-level rate or an explicit unpriced record.

## Capacity and price shape

- 21 rooms print a capacity of 50 or more; one prints 40-49; four print under 40 and are leads.
- 25 of 26 print a price or rate. Connie Benn Centre prints no figure.
- The eight-hour equivalent runs from AUD 329.60 to AUD 2,640; Richmond Theatrette is a printed day rate of AUD 913.
- No room exceeds the USD 5,000 soft budget.

## What failed or stayed unknown

- No operator page publishes 2027 availability, a hold or a quote.
- Food delivery is not printed anywhere.
- Wifi is unstated on 16 rooms and explicitly absent on four.
- The City of Melbourne's image files are WAF-blocked (HTTP 202 with an HTML challenge), so its 13 rooms have no verified photo; the 14th no-image room, Yarra's Connie Benn Centre Community Room, prints no room image at all.
- Transit is unstated on 11 records; no stop was inferred from an address.
