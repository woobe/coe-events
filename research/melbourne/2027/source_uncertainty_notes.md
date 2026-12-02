# Source uncertainty notes - Melbourne 2027

Access date: **2026-12-02**. These notes record where a source is thin, contradictory or silent. They do not upgrade an unknown into a fact.

## Source-level limits

- **City of Melbourne (melbourne.vic.gov.au).** The site is behind an AWS WAF challenge. A plain request returns a 202-percent HTML page; the captured pages are headless-Chromium renders of the same URLs. The rendered text is complete and the prices match the site's own summary page, but the images are not retrievable: every image URL returns the same 202 challenge with an empty body. All City of Melbourne room photographs are therefore withheld, not asserted.
- **Yarra City Council (yarracity.vic.gov.au).** Pages and room images are served normally. The council's fees page says rates are "effective to 30 June 2027, as per Yarra City Council's budget cycle", so a booking after 30 June 2027 could carry a different rate card. Every Yarra record is priced at the current printed rate with a final-quote question.
- **Meetup.** Member counts and event dates are rendered client-side but are present in the page's JSON-LD or visible text. Where Meetup hides dates behind membership (Ethereum Melbourne) or renders no event list (Melbourne MLOps, PyData Melbourne), the record says so. No event date is inferred from a group's usual cadence.
- **melb.dev** is an aggregator and is cited only in the discovery log, never as final evidence for a community record.
- **Business Victoria.** The 2027 public-holidays page was last updated 2 December 2025 and still prints "Subject to AFL schedule" for the Friday before the Grand Final. The registry's AU-VIC row carries the AFL fixture statement of 29 October 2026 as its second source, and the City of Melbourne What's On page prints Friday 1 October 2027. The dated fact is therefore supported by two sources even though Business Victoria remains stale.
- **VRC (Melbourne Cup Carnival).** The captured VRC page does not print the 2027 carnival dates. Melbourne Cup Day is recorded as a public holiday from the registry and Business Victoria (Tuesday 2 November 2027), but no Melbourne Cup Carnival event row is asserted.

## Record-level conflicts and silences

- **Multicultural Hub Orange Room.** The page heading prints "Up to 50 people, or 120 when combined with the Red Room" while the capacity field prints "Capacity 70". The record uses 50 and keeps the conflict as a booking-terms question.
- **Loughnan Hall.** The opening-hours section prints Friday-Saturday functions finishing at 11pm; the venue-conditions section on the same page prints 1am. The record uses the earlier 10pm/11pm bound and asks which applies.
- **Richmond Senior Citizens Centre / Loughnan Hall / Jack Dyer / Richmond Theatrette.** These pages print a latest finish or no hours at all, but not an earliest access time. Their event-window status is unknown where no interval exists, and the 09:00 fit is a question rather than a claim.
- **East Melbourne Library.** The page prints a 7am-10pm "outside library hours" window but also says hirer access is only available after 6pm and setup cannot start earlier. The second sentence is the binding one; the record is `cannot_to_5`.
- **City Library Majorca Room.** Monday-Wednesday hire starts at 9.30am and Thursday-Sunday follows library hours, so a 09:00 start is not available as printed.
- **Kathleen Syme Multipurpose Room 2.** The page prints 30 seated and 50 standing. The record uses 30 seated, which makes it a lead for a 50-person seated programme.
- **Djerring Centre.** Hire is "outside business hours only" and the room has 55 chairs for a printed 100 capacity. The record is `cannot_to_5` and does not claim a 09:00 start.
- **Connie Benn Centre Community Room.** No dollar figure is printed; the page says commercial and concession rates apply. The cost is unknown, not zero.
- **Wifi.** Four venues print that there is no wifi (Fitzroy Town Hall, Collingwood Town Hall, Richmond Town Hall, Jack Dyer). The other 16 unknowns print nothing; no wifi is assumed from a library or coworking setting.
- **Transit.** Eleven records print no station or tram stop. No stop is inferred from an address, even where the address is obviously near a station.

## Evidence-boundary notes

- No page states that a hired room holds its own on-premises liquor licence. The nine `route_only` alcohol records name the temporary limited licence route and the Partysafe form, not a venue licence.
- No page prints a food-delivery rule; all 26 records are `unknown` for delivery.
- Prices are not GST-adjusted; no page states whether GST is included.
- The printed hourly rates are not quotes. The records multiply by eight for comparability and attach a final-quote question.
