# Prague 2027 — venue, community and calendar research

Access date: **2026-12-02**. Research-only package. No venue is selected, no date is proposed and nothing here is a booking or a quote.

- **Brief:** 50 people, 09:00–21:00 preferred, 09:00–17:00 acceptable if the room is strong, soft budget USD 5,000, 2027 only.
- **Scored window:** 8 hours (09:00–17:00). The 12-hour window is recorded as a question on every record and never scored.
- **Currency:** CZK as printed, converted at 22.400 CZK per USD (Czech National Bank, 02 Dec 2026). Derivation in `fx_evidence_2026-12-02.md`.

## Headline

- **21 live rooms** across the five practical clusters, plus **1 closed venue** kept separately in `venues.closed.json`.
- Tiers from `score_venues.py` at the 8-hour window: **0 eligible, 16 shortlist_ready, 5 lead**.
- By cluster: Prague 1 five, Prague 2 four, Karlín / Prague 8 four, Prague 7 five, Prague 4 (Pankrác) three.
- **15 of 21 records print a CZK price or rate.** The cheapest printed 2027 weekday hourly rate is Broomlovka at 1,390 CZK/hour before VAT (USD 62.05); the same page also prints 990 CZK/hour for weekends and holidays. The dearest is 8,000 CZK/hour before VAT (USD 357.14) at two Scott.Weber rooms. The highest eight-hour total is 64,000 CZK (USD 2,857.12), inside the USD 5,000 soft budget.
- **16 of 21 coordinates** come from a saved Nominatim response; **5 are marked unsourced** rather than guessed.
- **8 verified operator images across 7 rooms.** 14 rooms have no identifying image.
- **8 community records**, each with a public contact route: 4 active and 4 intermittent on the evidence captured.
- **3 organiser-dated 2027 events**; two print their 2027 venue on the captured organiser page and one (ETHPrague) does not.

## Rooms by cluster

### Prague 1 — Old Town and Nové Město

- **Presscentrum ČTK** — Opletalova 5; 50 seated (100 standing, 42 at tables); 4,200 CZK/hour excl. VAT = USD 187.50/hour, USD 1,500.00 for eight hours; screen confirmed, wifi unknown; shortlist_ready.
- **WorkLounge Václavské náměstí** — Václavské náměstí 3; 50 only as the whole event space; the printed 2,850 CZK/hour belongs to the 25-person meeting room = USD 127.23/hour, USD 1,017.84 for eight hours as a floor; screen confirmed, wifi unknown; shortlist_ready.
- **EBCentre** — Bolzanova 1679/3; 50 in the conference hall; 2,400 CZK/hour excl. VAT = USD 107.14/hour, USD 857.12 for eight hours; barrier-free entrance printed; shortlist_ready.
- **Scott.Weber — Flow Lounge** — The Flow Building; 60; 8,000 CZK/hour excl. VAT = USD 357.14/hour, USD 2,857.12 for eight hours; screen and wifi confirmed; shortlist_ready; **pin unsourced**.
- **Opero — Otakar** — Salvátorská 8; 30 in the largest single room (atrium 130 for receptions); 3,000 CZK/hour = USD 133.93/hour; **lead** on capacity.

### Prague 2 — Vinohrady and Nové Město

- **Hotel Marianeum — Aula I** — Máchova 7; 80; 1,500 CZK/hour excl. VAT = USD 66.96/hour, USD 535.68 for eight hours; wifi confirmed; lowest printed hourly rate among the Prague 1 and Prague 2 rooms; shortlist_ready.
- **Český rozhlas — Studio 2** — Vinohradská 12; 60; 2,500 CZK/hour without studio direction = USD 111.61/hour, USD 892.88 for eight hours, or 12,000 CZK per four-hour block with direction; shortlist_ready; capacity and rates printed on page 7 of the captured offer PDF.
- **Scott.Weber — Event space Churchill** — Churchill, Vinohrady; 70; 7,500 CZK/hour excl. VAT = USD 334.82/hour, USD 2,678.56 for eight hours; screen and wifi confirmed; shortlist_ready.
- **Locus Workspace** — Slezská 45; capacity and price unknown (the meeting-rooms page returned HTTP 502 at access); **lead**.

### Karlín and Prague 8

- **Truhlárna** — Šaldova 5; 50 theatre; 20,000 CZK excl. VAT for four hours and 30,000 CZK excl. VAT for eight hours = USD 1,339.29 for eight hours; outside caterer allowed; metro B Křižíkova printed; shortlist_ready.
- **I Love Meeting — Karlín 515** — Karlín, street not printed; 50 theatre, 100 m²; 3,000 CZK/hour excl. VAT = USD 133.93/hour, USD 1,071.44 for eight hours; step-free, wifi and dataprojector printed; shortlist_ready; district-level pin.
- **Scott.Weber — Sprint Lounge** — Praga Office & Garden; 50; 4,000 CZK/hour excl. VAT = USD 178.57/hour, USD 1,428.56 for eight hours; screen and wifi confirmed; shortlist_ready; **pin unsourced**.
- **Scott.Weber — Praga Charon** — Praga Office & Garden; 80; 5,000 CZK/hour excl. VAT = USD 223.21/hour, USD 1,785.68 for eight hours; shortlist_ready; **pin unsourced**.
- **Kasárna Karlín** — Prvního pluku 2; **closed since 2024 and the ban upheld in March 2026**; kept in `venues.closed.json`, never scored.

### Prague 7 — Holešovice

- **DOX — Vzducholoď Gulliver** — Poupětova 1; 60; no price printed anywhere on the DOX rental pages; AV and lighting equipment printed; screen confirmed; shortlist_ready with cost unknown.
- **La Fabrika — Studio 1** — Komunardů 30; capacity and price not captured (the rental page returned HTTP 404); **lead**.
- **Jatka78 — main hall** — Jateční 1530; capacity and price not printed on the captured page; **lead**.
- **Vnitroblock — stage v blocku** — Tusarova 31; 140; no price printed for any hall; shortlist_ready with cost unknown and an oversized capacity.
- **Scott.Weber — Santa Cruz** — Port7; 115; 8,000 CZK/hour excl. VAT = USD 357.14/hour, USD 2,857.12 for eight hours; screen and wifi confirmed; shortlist_ready.

### Prague 4 — Pankrác

- **Broomlovka** — Vyskočilova 1326/5a; 70 theatre, 50 classroom; 990 CZK/hour at weekends and holidays, 1,390 CZK/hour on 2027 weekdays, both before VAT = USD 62.05 per hour at the printed low rate and USD 496.40 for eight hours at the weekday rate; metro Budějovická printed; shortlist_ready; **pin unsourced**.
- **Scott.Weber — Gallery Lounge** — City Element; 80; 5,000 CZK/hour excl. VAT = USD 223.21/hour, USD 1,785.68 for eight hours; shortlist_ready; **pin unsourced**.
- **Kongresové centrum Praha** — 5. května 65; no room capacity or price captured; a national congress centre sized far above 50; **lead**.

## Pricing and FX

- All printed figures are CZK before VAT unless the page says otherwise; no figure is grossed up or discounted.
- Hourly prices are multiplied by eight for the scored estimate and flagged `estimated_from_rate` with the multiplication stated per record. Packages are stored as printed.
- Range of eight-hour estimates where a price exists: USD 496.40 (Broomlovka, 2027 weekday rate) to USD 2,857.12 (Flow Lounge and Santa Cruz).
- Six records have no usable price and carry a `cost_unknown` question: Locus, DOX, La Fabrika, Jatka78, Vnitroblock and Kongresové centrum Praha.

## Decision checks — catering, delivery and alcohol

- **Catering** is answered on 14 records: 13 `in_house_available` and Truhlárna `outside_allowed` (it prints that an outside caterer is permitted and provides a kitchenette). 7 records print no catering rule.
- **Food delivery** is **unknown on all 21** records: no captured page prints a delivery rule.
- **Alcohol** is **unknown on all 21** records. No captured page states that a hired room may serve or sell alcohol; a hotel or café bar licence is not evidence for a function room. Every record asks who holds the licence and whether an event-specific permit is needed.

## Technical and access

- **Screen** confirmed on 14 records (CTK, WorkLounge, EBCentre, Opero, all six Scott.Weber rooms, Truhlárna, I Love Meeting, DOX, Broomlovka); unknown on 7.
- **Wifi** confirmed on 8 records (Marianeum, I Love Meeting and five Scott.Weber rooms — Flow, Churchill, Sprint, Charon, Santa Cruz — plus Gallery Lounge); unknown on 13.
- **Recording** is unknown on all 21 records; no record is judged recording-good.
- **Step-free access** is printed only at EBCentre (barrier-free entrance with a small lift) and I Love Meeting Karlín (`bez bariér`); the other 19 are unknown.

## Transit

- Two records name a stop: **Truhlárna** prints "3 minuty chůze od stanice metra B – Křižíkova (nebo tramvaje Křižíkova)"; **Broomlovka** prints "3 minuty od metra Budějovická".
- The other 19 records are explicitly **unknown**; no station is inferred from an address, even where the address sits next to a known metro line.

## Coordinates and photos

- 16 of 21 records carry a coordinate that equals a point in the saved Nominatim response for the printed address: 13 building-level, 1 street-level (Locus), 1 district-level (I Love Meeting Karlín), 1 address-level (Kongresové centrum Praha).
- 5 records carry **no pin**: Scott.Weber Flow Lounge, Sprint Lounge, Praga Charon and Gallery Lounge (the building names return no room-level match) and Broomlovka (the address does not geocode). They are marked unsourced rather than given a nearby point. For Flow Lounge the name query returns only an unnamed house record at 2132/47 Václavské náměstí that no saved response ties to the room (the operator page prints only "The Flow Building, Praha 1"), so no pin is claimed.
- Photos: 8 operator images across 7 rooms (Presscentrum ČTK 2, Opero 1, five Scott.Weber rooms 1 each). Each carries its view kind, the basis for that kind, HTTP 200 verification and the rights route. 14 rooms have no identifying image and are listed in `photos.raw.json`.

## Communities

Four are active on dated in-person evidence and four are intermittent:

- **Agentic Science Europe** — 1,877 members; monthly, usually the fourth Tuesday at 18:00 at ČVUT; active (2026-07-21 edition, 57 attendees).
- **Machine Learning Meetup Prague (MLMU)** — 3,764 members; 286 past events; intermittent here because the captured page prints no dated in-person edition.
- **Prague Gen AI** — 1,701 members; builder-focused; active (2026-02-17 edition, 72 attendees).
- **PyData Prague** — 2,477 members; active (2026-11-26 edition, 49 attendees at The Flow Building).
- **Databricks User Group Prague** — 157 members; active (2026-11-24 edition, 28 attendees).
- **AI Professionals Prague** — 2,468 members; recent editions are online, so intermittent.
- **ETHPrague** — community-driven Ethereum hackathon run by Duct Tape Events since 2022; intermittent as a community listing, but its 2027 edition is dated.
- **Startup Grind Prague** — 1,726 members; local cadence not evidenced in the capture, so intermittent.

Every record carries a public page contact route. No page prints a sponsorship or venue-partner statement, so no record is marked open to co-hosting.

## 2027 events (organiser-dated only)

- **Machine Learning Prague 2027** — 3–5 May 2027 (three weekday days); organiser `mlprague.com`; venue printed as **O2 Universum, Českomoravská 2345/17a, 190 00 Praha 9** (conference and workshops), `captures/ev_mlprague.txt` lines 227–234.
- **WebExpo 2027** — 26–28 May 2027 (conference 26–27, workshops 28); organiser `webexpo.net`; venue printed as **Palace Lucerna, Vodičkova 704/36, Prague 1**, `captures/ev_webexpo.txt` line 222.
- **ETHPrague Hackathon 2027** — 28–30 May 2027; organiser `ethprague.com`; venue not printed on the captured page, recorded as unknown.

The three dates fall in two separate May blocks — ML Prague 3–5 May, then WebExpo 26–28 May and ETHPrague 28–30 May, which share 28 May. They are recorded as awareness flags, not as eliminations, and no date is recommended.

## Holiday interaction

Czech public holidays in 2027 fall on 1 January (Fri), Good Friday 26 March, Easter Monday 29 March, 1 May (Sat), 8 May (Sat), 5 July, 6 July, 28 September, 28 October, 17 November and 24–26 December. A weekday event in May, June, September (before the 28th) or early October avoids all of them; the May events above bracket 1 May and 8 May, both Saturday holidays in 2027, so neither closes a weekday venue but both change staffing and travel.

Prague's school year, from the approved `CZ:prague` registry layer:

- Christmas 23 December 2026 – 3 January 2027.
- Half-year break Friday 29 January 2027.
- **Spring break is district-specific:** Praha 1 to 5 on 22–28 February 2027; Praha 6 to 10 on 1–7 March 2027. Prague 1, 2 and 4 fall in the first group; Prague 7 and 8 fall in the second. Both rows are kept separate and never merged.
- Easter holidays Thursday 25 March 2027.
- Summer 1 July – 31 August 2027.
- Autumn 27–29 October 2027.
- Christmas 23 December 2027 – 2 January 2028.

A February or early-March weekday in Prague therefore lands in a school break for part of the city; July and August are full summer holidays; the autumn break is three days in late October.

## Declared gaps for a reader

1. No 2027 availability, hold or quote exists anywhere in this package. Every record carries an availability question; nothing is a booking.
2. 6 of 21 records print no usable price and carry a cost_unknown question; 15 carry a printed CZK price or rate.
3. No venue prints a hire interval covering 09:00–21:00, so the 12-hour preferred window is unconfirmed everywhere. Two records do print clock hours in `opening_hours`: Vnitroblock prints `OTEVÍRACÍ DOBA / PO – NE 9:00 – 22:00` and WorkLounge prints `9:00 – 17:00 v pracovní dny` with evening and weekend hire "by prior arrangement" plus a CZK 350/hour staffing surcharge. Those are building or room opening hours, not a priced 12-hour hire slot, so every record keeps `event_window_status: unknown` with a window question.
4. Alcohol is unanswered on all 21 records; the licence holder and route are unknown everywhere.
5. Food delivery is unanswered on all 21 records; catering is answered on 14 and unknown on 7.
6. Screen is unknown on 7 records and wifi on 13; recording is unknown on all 21.
7. Transit is unknown on 19 records; two name a station.
8. 5 of 21 coordinates are unsourced and carry no pin; the other 16 come from a saved geocoder response.
9. Photos: 8 verified operator images across 7 rooms; 14 rooms have no identifying image.
10. Prague's spring break is district-specific and split across two weeks (22–28 February and 1–7 March 2027); a venue's district decides which week applies.
11. Three 2027 events are organiser-dated; ML Prague (O2 Universum, Praha 9) and WebExpo (Palace Lucerna, Prague 1) print their venue, ETHPrague's 2027 venue is not printed and stays unknown.
12. La Fabrika's rental page and Jatka78's rental information were not captured (HTTP 404), so both stay leads with no capacity or price.
13. Locus Workspace's meeting-rooms page returned HTTP 502 at access, so its capacity and price are unknown.
14. Kasárna Karlín is closed: the Praha 8 building authority banned use in 2024 and the Municipal Court upheld the ban in March 2026.
15. No community page prints a sponsorship or venue-partner statement, so no community is marked open to co-hosting.

## Sources

1. https://ct24.ceskatelevize.cz/clanek/domaci/urad-zavrel-centrum-kasarna-karlin-lide-protestuji-petici-praha-chce-dal-jednat-349965
2. https://ebcentre.cz/rady-a-tipy/cena-pronajmu-zasedaci-mistnosti-praha
3. https://ethprague.com/
4. https://ethprague.com/about
5. https://informace.rozhlas.cz/sites/default/files/documents/3c4b1eb06c5e8a43b0428403c0d134bf.pdf
6. https://locusworkspace.com/
7. https://nominatim.openstreetmap.org/search
8. https://opero.cz/en/space
9. https://prazska.drbna.cz/kultura/19271-kasarna-karlin-zatim-kompletne-neotevre-soud-totiz-potvrdil-dosavadni-postup-uradu.html
10. https://scottweber.cz/en/event-spaces/
11. https://webexpo.net/
12. https://www.broomlovka.cz/konferencni-sal-praha
13. https://www.cnb.cz/en/financial-markets/foreign-exchange-market/central-bank-exchange-rate-fixing/central-bank-exchange-rate-fixing/daily.txt?date=02.12.2026
14. https://www.ctk.cz/sluzby/presscentrum/
15. https://www.dox.cz/pronajem-vzducholod-gulliver
16. https://www.eventroom.cz/
17. https://www.ilovemeeting.cz/sub/subpage.php?id=515
18. https://www.jatka78.cz/en
19. https://www.kcp.cz/
20. https://www.lafabrika.cz/cs/kontakt
21. https://www.marianeum.cz/skolici-stredisko/
22. https://www.meetup.com/ai-professionals-prague
23. https://www.meetup.com/databricks-user-group-prague
24. https://www.meetup.com/prague-ai-driven-software-meetup/
25. https://www.meetup.com/prague-gen-ai
26. https://www.meetup.com/prague-machine-learning
27. https://www.meetup.com/pydata-prague
28. https://www.mlprague.com/
29. https://www.startupgrind.com/prague/
30. https://www.vnitroblock.cz/pronajem/
31. https://www.worklounge.com/en/event-spaces
