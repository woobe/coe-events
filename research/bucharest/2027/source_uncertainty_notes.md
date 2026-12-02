# Source uncertainty notes — Bucharest 2027

Access date: 2026-12-02.

## What the captures are

- `.html` files are the response body saved at access; `.txt` files are a local tag-stripped extraction of the same bytes. No text was edited after extraction.
- Several pages are client-rendered shells: miragather.com, luma.com, mindspace.me, spacesworks.com, halelecarol.ro. Where a number or room appears only in a script, it was treated as absent, not read from the script.
- Failed bodies are kept as evidence of the lane: HTTP 403 (Crowne Plaza, Radisson Blu, Goethe-Institut, CCIR), HTTP 404 (Sheraton, Pullman, Phoenicia, CARO hall index, V7 locations) and a 212-byte shell (Spaces Barbu Văcărescu).

## Directories and brokers

Several Bucharest room directories print capacities and rates (sali-conferinte, easyhotelrfp, brandevents, hirespace, spacefly, cvent). Those pages were used to find venues only. A capacity or price enters a record only from the operator's own page, with one exception: the ARCUB day-rate band is cited from the mayoralty-approved tariff annex (HCGMB 189/2022) on a public council portal, because the operator page prints the rooms and the rental process but not the band.

## Prices

- Romanian pages print prices without VAT as a rule. AMBIANCE explicitly prints that its figures exclude 11% VAT; no rate in this bundle is adjusted for VAT, service charge or deposit, and every record carries a final_quote question naming the printed figure.
- ARCUB prints a day-rate band, not a single price: 500–5,000 lei/day for Sala Mare and 350–3,500 lei/day for Sala Studio and Sala Atelier. The records store the printed minimum and state that the estimate is a floor.
- Commons Unirii prints "From 120 EUR/hour + VAT" at location level for events. Both room records use that location rate and say so; the individual room pages print capacity and operating hours, not a separate rate.
- Education Point prices the whole interval rather than the hours used: 750 lei for the weekday 09:00–17:30 interval at Sala E and Sala F, 490 lei for 18:00–21:30 and 1,010 lei at weekends. The record uses the weekday interval.
- AMBIANCE prints 15 lei/person half day and 30 lei/person full day with minimum rental fees of 100 EUR and 200 EUR. The record stores 50 × 30 = 1,500 lei before 11% VAT and states the derivation; the printed per-person figure remains in the observed facts.
- No figure is grossed up or discounted.

## Capacity

- Capacities are the operator's printed maximum for a stated layout. Where a page prints theatre and classroom separately, both are quoted in the observed facts and the theatre or venue-claim number is used for `capacity_comfortable`.
- Four records print no headcount at all: ARCUB Sala Atelier, Grand Hotel Continental Sala Grigorescu (only "more than 50 guests"), Hotel Caro (only a 10–700 range for the complex) and Spaces Barbu Văcărescu (shell). Their `capacity_comfortable` is stored as 0 with basis `unknown` and they are leads; 0 means "no printed headcount", not "zero seats".
- Urban Hub's operator page prints 40 for the attic, while a captured press article prints 50–70. The operator figure is stored and the discrepancy is a verification question, which keeps the record a lead.

## Windows

- No page in the set prints a 09:00–21:00 interval. `event_window_status` is `unknown` on 19 records and every record asks for the 12-hour option and its rate.
- Two pages print a daytime interval: Education Point prints 09:00–17:30 (weekday) and AMBIANCE prints a 09:00–18:00 full-day bundle. Across those two pages three records carry a window claim — both Education Point rooms are marked `allows_to_5` and AMBIANCE is marked `allows_to_6`, each with the quoted claim in `event_window_evidence`; neither page supports 21:00.
- Commons Unirii's "24/7 access" and Commons Romana's weekday 19.00–07.30 are member or operating-hours statements, not event-hire windows, so neither is treated as a window claim.

## Geocoding

- Each address was queried once against Nominatim with `countrycodes=ro`; the raw JSON is in `captures/geo/`.
- Ten records have street-level pins because the response names a street and no house-number node: ARCUB (three rooms), Commons Unirii (two rooms), Education Point (two rooms), Urban Hub, Courtyard and Spaces Barbu Văcărescu.
- Four records have address-level pins whose first hit is a neighbouring POI at the same street number: Nod (two rooms, a parcel locker), Timpuri Noi (Softvision at 165) and Complex Herăstrău (a restaurant at 7–9). Commons Romana's free-text hit was a kindergarten at 5, so the structured re-query point is used and the record is a building-level pin.
- No pin was substituted from a neighbouring street.

## Photos

- Every image is an operator-published file hotlinked from the operator page; nothing was copied into the repository and no licence beyond the operator's own publication is claimed.
- `view_kind` classifies the filename or caption, never the pixels.
- 18 rooms have no identifying image and are listed rather than filled with a logo or a third-party photo.

## Communities and events

- Member counts are the numbers printed on the group page at access; they move.
- An `active` status requires a dated in-person edition in the observed facts; four groups meet that test. The year for each Meetup date comes from the saved HTML timestamp (for example `2026-11-12`), not from an inference about which year was meant.
- Three 2027 events are organiser-dated and each prints a venue. Crypto Expo Europe and DevTalks pages show 2026 dates only, so no 2027 record is built. Bucharest Summit 2027 is organiser-dated but is an adult-affiliate business event outside the audience brief and is excluded.

## Holidays

- Public and school dates come from the installed plan-event registry (RO and RO:bucuresti), not from a fresh ministry fetch. The registry's school coverage ends 2027-09-05; nothing later is asserted.
- No date is recommended. The holiday interaction is context for a reader, not a scheduling decision.
