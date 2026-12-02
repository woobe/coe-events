# Venue discovery log — Austin 2027

Access date: **2026-12-02**. The actions below are the discovery lane, not a claim source: every retained record cites the operator page or operator rate sheet saved in `captures/`.

1. Web search: `Austin Central Library special event center rental rates per hour`
2. Web search: `City of Austin facility rental fees meeting room Carver Museum Asian American Resource Center`
3. Web search: `Austin venue rental rates capacity 50 "per hour" 2026`
4. Web search: `Capital Factory Austin event space rental rates Voltron`
5. Web search: `Speakeasy Austin 412 Congress event venue rental pricing`
6. Web search: `800 Congress Austin event venue rental rates`
7. Web search: `Distribution Hall Austin venue rental rates capacity`
8. Web search: `Bullock Texas State History Museum event rental fees room capacity`
9. Web search: `Long Center Austin room rental rates Rollins Studio Theatre capacity`
10. Web search: `The Cathedral Austin event venue rental rates capacity`
11. Web search: `Native Hostel Austin event space rental rates capacity`
12. Web search: `Thinkery Austin private event rental rates capacity`
13. Web search: `UT Austin AT&T Executive Education and Conference Center meeting room rental rates`
14. Web search: `South Congress Hotel Austin meeting event space capacity`
15. Web search: `Alamo Drafthouse South Lamar private screening rental price`
16. Web search: `WeWork Domain Austin event space booking hourly rate`
17. Web search: `"Domain" Austin event venue rental hourly rate capacity 50`
18. Direct sweep: Austin Public Library Central Library event-space pages and fee schedule
19. Direct sweep: City of Austin cultural-centre pages (MACC, Carver, AARC)
20. Direct sweep: Dwell Coworking event spaces, 800 Congress specs, Bullock venue-rental and rate PDF
21. Direct sweep: Distribution Hall, The Cathedral, Springdale Station, Alamo Drafthouse venue rental (Playwright render)
22. Direct sweep: Long Center Rollins page and 2026 tech-spec PDF, Archer Hotel venues, Aloft Domain events, The Commune, Thinkery rental details, Vuka closure letter, Austin Convention Center closure page

## What each surface yielded

- **Austin Public Library** — the strongest printed-price source in the set. Three rooms print block prices and a 6 AM-midnight reservation window; the Special Event Center prints projection, microphones and 350 theatre seats.
- **City of Austin cultural centres** — MACC prints hourly rates and capacities for four rooms with built-in A/V; Carver prints capacity but no rate; AARC prints capacity and a house AV system but its fee schedule was not captured.
- **Private event venues and hotels** — Dwell Waller House prints a full-day price for 50; 800 Congress prints a ten-hour block and outside-catering rule but no rate; the Bullock rate sheet prints day prices; Archer, Aloft, The Commune and Thinkery print capacity and sometimes a rate, but most withhold price.
- **Theatre and cinema** — the Long Center tech specs print 138 standard seats and projection; Alamo prints nine screens from 46 to 198 seats but no rate.
- **Blocked** — Speakeasy returned HTTP 503 on both urllib and Playwright attempts; South Congress Hotel had a TLS certificate mismatch and then HTTP 404 on the operator host; The Austin Winery returned no content on both browser and headless attempts; Native Hostel returned no content; WeWork returned 403. No room from those operators is asserted.

## Counts after the sweep

- 22 room records from 15 operator organisations.
- 11 priced, 11 unpriced.
- 19 shortlist_ready, 3 lead, 0 eligible.
- 3 closed records kept separately: Vuka Bouldin Creek, Vuka North Loop, Austin Convention Center.
- 21 saved Census responses: 15 distinct responses back the 22 rooms (the three library rooms share one, the two Bullock rooms share one, the four MACC rooms share one and the two AARC rooms share one); the other 6 back no scored room — convention_500, vuka_bouldin_411 and vuka_north_5540 for closed venues retained without pins, and soc_1603, speakeasy_412 and springdale_979 for refused or dropped lanes.
