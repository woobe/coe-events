# Source uncertainty notes — Austin 2027

Access date: **2026-12-02**. This file records what could not be established, so a reader does not mistake silence for a negative fact.

## Per-record uncertainties

- **All 22 venue records** — no 2027 availability is published by any operator; every record carries an availability question. A price is a published rate, not a quote or a hold.
- **All 22 venue records** — transit is unknown. No captured operator page names a rail or bus stop; the field is an explicit unknown, not a claim that no stop exists.
- **All 22 venue records** — accessibility is unknown except where quoted: the Bullock Museum ("fully ADA accessible"), the MACC Auditorium (four wheelchair spots), the Carver Boyd Vance Theatre (four ADA seats), the Long Center (wheelchair and ADA access in all configurations) and the Central Library Demonstration Area (four wheelchair seats).
- **Block-priced rooms** — the Central Library Special Event Center (USD 2,600 per four-hour block, USD 650 per additional hour), Art Gallery (USD 1,200 per four-hour block, USD 300 per additional hour), Demonstration Area (USD 400 per two-hour block, USD 200 per additional hour) and the Bullock Austin Room (USD 2,000 day rate, four-hour minimum, additional cost beyond four hours) are stored at the printed block amount. An eight-hour hire would cost more; the additional-hour rate is in the question, not silently multiplied into the record.
- **Dwell Waller House** — the printed full-day price is for "8+ Hours"; the page does not say the day band extends to 12 hours, so a 09:00-21:00 hire is unconfirmed.
- **800 Congress** — the page says rates include a ten-hour block but prints no amount; the record is unpriced and carries a cost question.
- **Bullock Austin Room** — the room is available for daytime and evening rentals, but the pricing sheet's four-hour event blocks run 5:30 p.m. to 12 a.m.; the daytime hours are not printed. The record is graded `allows_to_5` on the printed daytime availability and carries an event-window question.
- **MACC rooms** — the facility window is 10:00-22:00 Monday-Saturday, so the 09:00 hour is not covered. The hourly estimates are the printed rate x 8 hours for the 09:00-17:00 fallback, not a quoted eight-hour price.
- **AARC** — the fee schedule (`AARC-FY-26-Rental-Fees.pdf`) is behind a Widen document viewer and was not captured; the page prints capacities and windows but no rate. The printed window is Monday-Thursday 14:00-24:00 and Friday-Sunday 07:00-24:00, so the day of week changes whether a 09:00 start is possible; the record stores `closing_time` null and `event_window_status` unknown rather than parsing a midnight close.
- **Thinkery** — private rentals start no earlier than 18:00, so the 09:00-17:00 fallback is not supported; the page prints no rate.
- **Alamo Drafthouse** — the operator prints nine screens from 46 to 198 seats and no room-level price or hire hours. The record uses the printed minimum (46) as the smallest-screen capacity and carries a capacity question; a larger screen may suit 50, but that is not printed.
- **Long Center** — the tech specs print 138 standard seats and 229 maximum, and list a projector and 16x21 screen. The venue page prints no rental rate or hire hours.
- **Archer, Aloft, The Commune, 800 Congress, Distribution Hall, The Cathedral, Carver, AARC Ballroom** — capacity is a venue claim; no independent measurement was made.

## Refused or unreadable lanes

- **Speakeasy (412 Congress)** — HTTP 503 on both urllib and Playwright attempts on 2026-12-02. The room table and pricing in search results are not a saved capture, so no Speakeasy room is asserted. This is why the Downtown/Congress cluster has 7, not 9, rooms.
- **South Congress Hotel** — the operator host presented a TLS certificate that did not match the hostname; a later `-k` fetch returned HTTP 404 for `/event-spaces`, and `/event-space`, `/events`, `/meetings-events` and `/gatherings` also returned 404. No South Congress Hotel room is asserted.
- **The Austin Winery** — `theaustinwinery.com/pages/rentals` and `/pages/private-events` returned no content on urllib and a Playwright render was blocked; the capacity printed in search results is not a saved capture.
- **Native Hostel** — `nativehostel.com` and `www.nativehostel.com` returned no content; no operator page was captured.
- **WeWork (The Domain and Austin meeting rooms)** — HTTP 403. No WeWork room is asserted.
- **Austin Marathon** — `austinmarathon.com` returned no content; no 2027 date is recorded.
- **ACC Highland / UT AT&T Conference Center** — captured pages print capacity and booking process but no room rate; neither was retained because a rate-less, process-only record would add no decision value beyond the existing North Austin set.
- **Capital Factory** — the event-space URL returned 404 and the home page prints no public room rate; it is retained as a community hub page, not a venue.
- **ACL Fest and Fantastic Fest** — the operator pages (`captures/ev_acl.html`, `captures/ev_fantastic.html`, both HTTP 200 on 2026-12-02) still print the 2026 editions and no 2027 date, so no 2027 date is asserted.
- **Mira** — `mira_home.html` and `mira_side.html` carry an embedded event payload with two Austin rows: FTT Fintech Festival (2026-12-08..09) and SXSW Austin (2027-03-15..21, linking to sxsw.com). Only the SXSW row is a 2027 entry, and it is already sourced from the organiser. `mira_ai.html` carries the SXSW row too. The text extracts are navigation-only, so the text layer shows no events.
- **Luma (Joe's Decentralized AI Days calendar)** — `luma_deai.html` is a client-rendered date-picker shell (121 KB) and `luma_deai.txt` is a month grid with no event rows, so no Austin 2027 row could be checked. This is a capture limit, not a checked absence.

## What a reader should not conclude

- A missing price is **not** free and **not** a rejection; it is an unpriced room with a cost question.
- A missing transit line is **not** a statement that the venue is unreachable; it is an unprinted fact.
- An `outside_allowed` catering policy is **not** an alcohol permission; alcohol is a separate TABC question.
- A `cannot_to_5` Thinkery record is **not** a rejected venue; it is an evening-only Mueller option with a printed start constraint.
- The 2027 rows are organiser-dated facts, **not** a shortlist of dates.
