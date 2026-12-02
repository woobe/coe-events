# Source uncertainty notes — Prague 2027

Access date: 2026-12-02.

## What the captures are

- `.html` files are the response body saved at access; `.txt` files are a local tag-stripped extraction of the same bytes. No text was edited after extraction.
- The Czech Radio offer is the one PDF in the set: `captures/rozhlas_offer.pdf` is saved byte-for-byte (15 pages, 2,730,469 bytes) and `captures/rozhlas_offer.txt` is a text extraction of it. The Studio 2 capacity and rates quoted in the record come from page 7 of that file (offer dated 29.12.2025).
- Some pages are JavaScript shells (Node5, the AI-ML Summit site). Machine Learning Prague's "Where it happens" block is not one of them: the saved text prints the O2 Universum address at `captures/ev_mlprague.txt` lines 227–234.

## Directories and brokers

Several Prague room directories print capacities and rates (dejsiprostor, prostormat, meatspace, ilovemeeting's index, konferencniprostory). Those pages were used to find venues only. A capacity or price enters a record only from the operator's own page, with one exception: the I Love Meeting Karlín 515 record cites I Love Meeting's own room page, which is the operator's listing for the room it rents.

## Prices

- Czech pages print `bez DPH` (excluding VAT) as a rule. No rate in this bundle is adjusted for VAT, service charge or deposit; every record carries a final_quote question naming the printed figure.
- WorkLounge's 2,850 CZK/hour is printed against the 25-person meeting room, not the 50-person event space. The eight-hour estimate for that record is therefore a floor and is labelled as such.
- Broomlovka prints 990 CZK/hour in one place and a 2027 line with 1,390 CZK on weekdays and evenings and 990 CZK at weekends and holidays. The record keeps both figures and estimates at 1,390 CZK for a weekday event.
- Truhlárna's 30,000 CZK is a printed eight-hour package, not an hourly rate, and is stored as `published_rate`.
- Scott.Weber prices are for the room alone; the page lists catering and technical services separately without prices.

## Capacity

- Capacities are the operator's printed maximum for a stated layout. Where the page prints theatre and classroom separately, both are quoted in the observed facts and the theatre number is used for `capacity_comfortable`.
- Dox's Gulliver is printed as "až 60 osob"; the same site's auditorium is 100–300 and its multifunctional hall prints no headcount, so the 60-person room is the only DOX record.
- Opero's largest single room seats 30; the 130-person atrium is a reception space, not a seated 50-person room, so the record is a lead.

## Windows

- No page in the set prints a hire interval covering 09:00–21:00. `event_window_status` is `unknown` on all 21 records and every record asks for the 12-hour option and its rate; no window was inferred from "open late" or from a hotel's 24-hour front desk.
- Two pages do print clock hours, recorded in `opening_hours`: Vnitroblock prints `OTEVÍRACÍ DOBA / PO – NE 9:00 – 22:00` with a kitchen `9:00 – 21:00`, and WorkLounge prints `9:00 – 17:00 v pracovní dny` with evening, weekend and public-holiday events possible "by prior arrangement" at a CZK 350/hour excl. VAT staffing surcharge. Opening hours are not a priced hire interval, so the schema keeps `event_window_status: unknown` with null `event_window_evidence` and a window question on every record.
- Four pages print a day or package frame (Marianeum's day rate, Truhlárna's eight-hour package, I Love Meeting's day rate, Broomlovka's four-hour minimum), but none prints an opening and closing clock time that supports a stated 09:00–21:00 hire.

## Geocoding

- Each address was queried once against Nominatim with `countrycodes=cz`; the raw JSON is in `captures/geo/`.
- Five records are unsourced by design: Flow Lounge's name query returns only an unnamed house record at 2132/47 Václavské náměstí that no saved response ties to the room (the operator page prints only "The Flow Building, Praha 1"), Sprint Lounge, Praga Charon and Gallery Lounge return no room-level match, and Broomlovka's address returned nothing. No pin was substituted from a neighbouring street.
- Locus's pin is street-level (the response names Slezská without a house number); I Love Meeting's is district-level (Karlín); Kongresové centrum's is address-level but the top hit is a named shop at the same number.

## Photos

- Every image is an operator-published file hotlinked from the operator page; nothing was copied into the repository and no licence beyond the operator's own publication is claimed.
- `view_kind` classifies the filename or caption, never the pixels. Scott.Weber's gallery filenames name the building, not the room, and each record says so.
- 14 rooms have no identifying image and are listed rather than filled with a logo or a third-party photo.

## Communities and events

- Member counts are the numbers printed on the group page at access; they move.
- An `active` status requires a dated in-person edition in the observed facts; four groups meet that test. MLMU, AI Professionals, ETHPrague and Startup Grind are recorded as `intermittent` because their captured pages do not print a dated Prague in-person edition inside the 12 months before access — that is a limit of the capture, not proof of dormancy.
- Three 2027 events are organiser-dated. ML Prague prints O2 Universum (Českomoravská 2345/17a, 190 00 Praha 9) at `captures/ev_mlprague.txt` lines 227–234 and WebExpo prints Palace Lucerna (Vodičkova 704/36, Prague 1) at `captures/ev_webexpo.txt` line 222; ETHPrague's 2027 venue is not printed, so only that record carries a venue question and no venue claim.

## Holidays

- Public and school dates come from the installed plan-event registry (CZ and CZ:prague), not from a fresh ministry fetch. The registry's Prague spring break is split by district (Praha 1–5 and Praha 6–10); the two rows are kept separate.
- No date is recommended. The holiday interaction is context for a reader, not a scheduling decision.
