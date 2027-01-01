# Venue discovery log — Dallas–Fort Worth 2027

Access date: **2026-12-13**. The actions below are the discovery lane, not a claim source: every retained record cites the operator page, city listing or marketplace listing saved in `captures/`. The preserved audit trail is `captures/fetchlog_batch1.txt` (venue and community fetches) and `captures/geo/fetchlog_geo.txt` (geocoder queries); web-search queries were not preserved as captures, so this log records the fetch lane rather than inventing search strings.

## Direct fetch lane (from `captures/fetchlog_batch1.txt`)

- **Dallas Downtown hotels** — Omni Dallas Hotel meetings (403 live and via reader; Wayback 2026-08-14 carried the capacity chart), Hyatt Regency Dallas meetings (403 live and via reader; Wayback 2023-11-30), Visit Dallas Hyatt directory page (200, the room table), Sheraton Dallas Hotel events (200, Marriott), The Joule spaces (403 live and via reader; Wayback 2026-08-17).
- **Dallas museums and library** — Perot Museum host-an-event (200) and museum-levels page (200) and the Special Event Rentals packet PDF (200), Nasher corporate-events (200) and event-spaces (200), Meadows Museum facility-rentals (200), J. Erik Jonsson Central Library meeting-rooms (200).
- **Dallas Design District** — Jam Box Events Dallas (200, retried 200), Mata Hari House (200), COSIGN Studios Tagvenue listing (200), Perimeter Zen booking page (200), Ninety Seven Pictures book-event-venue (200).
- **Dallas Oak Cliff** — The Texas Theatre booking-your-event (200), catering (200), hours-directions-parking (404 then batch4 200), accessibility (404 then batch4 200), technical-information (200), ticketing (404 then batch4 200), and the dh22 subdomain booking page (200).
- **Fort Worth Cultural District** — Modern Art Museum events-modern (200), Fort Worth Museum of Science and History event-rentals (200), Amon Carter Museum event-inquiry-form (200), Fort Worth Community Arts Center rental-fees (403 live and via reader; Wayback 2026-11-04) and the Wedding Spot listing (200).
- **Arlington/Grapevine** — Gaylord Texan events (200, Marriott), Hotel Vin meetings-events (200), The Vine gograpevine listing (403 live and on retry; Wayback 2026-09-17), UT Arlington meeting-rooms (200), UT Arlington College Park Center private-event-spaces (404 twice; index page 200), LOOK Dine-in Cinemas Arlington Tagvenue listing (200).
- **Dallas Museum of Art host-an-event** — 200 live (2.4 KB shell) and Wayback (4.3 KB shell); no room data, no record asserted.

## Geocoder lane (from `captures/geo/fetchlog_geo.txt`)

25 US Census Geocoder Public_AR_Current oneline-address queries, one per venue address string (the Hyatt, Sheraton, Dallas Library, Modern and Vine addresses are each queried once and shared by their rooms; Jam Box was queried twice). 21 responses returned an address match; 4 returned no match (book97, fwcc, and the two jambox queries). Every pinned record's coordinate equals its saved response; the three no-match records are marked `unsourced`.

## What each surface yielded

- **Hotel chains (Marriott, Hyatt, Omni)** — the strongest printed-capacity source in the set. The Sheraton events page prints a MeetingRoom JSON-LD chart (City View Rooms 1-3 at 70 theater); the Visit Dallas directory prints the McMillan/Cockrell/Aerial Queen room table; the Omni Wayback snapshot prints the Arts District 3 row. None prints a room-level rate, so price is an RFP question.
- **Museums** — mixed. The Perot packet prints facility-rental minimums (USD 2,400) and approved caterers; the Nasher corporate page prints Boardroom/Nasher Hall daytime fees; the Modern events page prints Cafe Modern and Grand Lobby rates; the Fort Worth Museum and Amon Carter print capacity or windows without a room rate; the Meadows page prints a standing capacity and catering/alcohol rules.
- **Private event venues and marketplaces** — Jam Box, COSIGN, Perimeter Zen, Ninety Seven and LOOK print hourly or session rates on their own pages or Tagvenue listings; The Vine prints resident/non-resident hourly rates and an alcohol rule on the city listing.
- **Public institutions** — the Dallas Central Library prints a tiered fee table (1-2hrs/2-4hrs/4+hrs increments; nonprofit USD 50/60/70, profit/individual USD 175/200/250 — USD 70 is the nonprofit 4+ hour tier); the Fort Worth Community Arts Center prints a 400-guest capacity and a USD 1,786 starting figure via Wedding Spot.
- **University** — UT Arlington prints individual-section and whole-room capacities for the Nueces room and a 72-seat Club Suite at College Park Center, with in-house catering.
- **Blocked or shell** — the Omni, Hyatt, Joule and Fort Worth CC live pages returned 403 (Wayback used); the UT College Park private-event-spaces page returned 404 (index used); the Dallas Museum of Art, Texas Blockchain Council and Luma pages are client-rendered shells; dallas-ai.org and the Dallas Innovates guide returned 000.

## Counts after the sweep

- 30 room records from 23 operator organisations.
- 15 priced, 15 unpriced.
- 0 eligible, 0 shortlist_ready, 30 lead (every record carries a material accessibility question).
- 0 closed records (no closed-venue lane captured).
- 25 saved Census responses: 21 distinct matched responses back the 27 pinned rooms (the Hyatt trio, Sheraton pair, Dallas Library pair, Modern pair and Vine pair each share one); 4 no-match responses back the 3 unsourced pins (Jam Box queried twice).