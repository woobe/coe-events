# Source uncertainty and conflicts — Boston 2027

Access date 2026-12-01. These are the limits a reader should carry into any booking decision.

## 1. Pricing is published, estimated or absent — and sometimes old

- **Published day rates:** the NonProfit Center prints full-day prices for each room ($600 East, $800 West, $700 Wayne Glynn). The Multicultural Arts Center prints a $2,200 non-profit 8-hour day and $6,900 commercial Friday/Saturday day. MIT Samberg prints a $725 external day for Conference I plus a $600 half-day / $1,000 full-day food-and-beverage minimum; those lines are reproduced in `captures/mit_samberg_fees.txt`.
- **Estimated from an hourly rate:** The Foundry ($300/hour small private event), Workbar ($250/hour starting rate) and District Hall ($115/hour per bay, $350/hour Full Assembly and Lounge) are recorded as 8 × the printed rate. Those are multiplications, not Saturday quotes, and all say so in `rate_estimate_note`.
- **Old guide:** the Boston Public Library's room prices come from a pricing guide dated **January 2020**. They are published rates but not current; every BPL record carries a `final_quote` question.
- **No price at all:** 13 rooms publish nothing, including all three CIC Cambridge event spaces and CIC Boston. Their cost is unknown, never zero.

## 2. Transit is the largest single gap

Only 12 of 28 rooms name a station on one of their own captured pages: CIC Cambridge (Kendall, Red Line), CCAE (Harvard Square), the NonProfit Center (South Station), the Armory (Davis Square, Red Line; Magoun Square, Green Line), The Foundry (Kendall/MIT 0.4 miles, Red Line; Lechmere 0.5 miles, Green Line) and Workbar Back Bay (Arlington, Green Line, 0.2 miles). The other 16 records carry `location` as a material question and are graded leads because of it. No station was inferred from an address or a map. The Foundry remains a lead on its alcohol question, not on transit.

## 3. Coordinates are geocoder products, not doors

The US Census Bureau geocoder returned a street-address match for 25 of 28 rooms, recorded as building tier. Photon (used by the Los Angeles bundle) was unreachable from this host at access. CIC Cambridge's three rooms are at One Broadway, Kendall; the Census geocoder resolves "1 Broadway, Cambridge" to **1 Broadway Court, Cambridge 02138**, a different building near Harvard. Those three records therefore carry null coordinates and the `map_location_unknown` flag rather than a wrong pin. The rejected queries are saved in `captures/geo/ciccam.json` and `ciccam2.json`. The `captures/geo/` directory holds 20 files: 16 distinct usable Census address responses, one duplicate (`census_test.json` repeats 700 Boylston), the two rejected CIC queries and one unparsable nominatim response.

## 4. Capacity conflicts and unprinted capacities

- **MIT Samberg Conference I** — the fee schedule prints 1,830 NSF and the room rates but no seat count. 125 is carried as a venue claim with a capacity question; it is not read from the PDF.
- **Microsoft NERD** — the City of Cambridge inventory prints "Conference center has 4 rooms, whole thing 430 ppl (with no furniture)". No per-room capacity is printed anywhere, so a 50-person room cannot be confirmed without an assignment.
- **Artists for Humanity EpiCenter** and **Somerville Public Library Auditorium** print no capacity at all; both are leads with capacity questions.
- **Multicultural Arts Center Gallery** prints "40-50 people seated"; 45 is recorded as the mid-point and flagged `capacity_40_49`.

## 5. Hire windows and the 09:00–21:00 brief

- The brief prefers 09:00–21:00 and accepts 09:00–17:00 for a strong venue. Almost nothing in Boston publishes a 12-hour window.
- **NonProfit Center** prints a Saturday window of 08:00–16:00 and states that building and technical assistance are unavailable at weekends; the three NPC records are `cannot_to_5` with `duration_window_not_supported`.
- **District Hall Lounge** is free public workspace on weekday days and bookable only in the evening or at weekends: `cannot_to_5`.
- **Multicultural Arts Center Gallery** is offered on weekday evenings only: `cannot_to_5`.
- **MIT Samberg** day fee covers 08:00–17:00: `allows_to_5`.
- **Microsoft NERD** city inventory hours are M-F 08:00–21:00 and Sat 08:00–18:00: `allows_to_6`.
- No other room publishes a hire window, so its `event_window_status` is `unknown` with a soft question.

## 6. Food, delivery and alcohol

- **Food delivery is unknown on 28 of 28 records.** No operator page prints a delivery rule.
- **Catering** is outside-allowed at The Foundry ("no restrictions on who you work with") and the Armory (professional food only, nothing homemade); in-house only at MIT Samberg (printed F&B minimums), District Hall (exclusive Briar Events partnership) and Hampshire House; in-house catering available at the BPL's McKim B and Orientation Room (The Catered Affair); unknown on the other 17 records.
- **Alcohol** is a venue route on 7 records: the Armory holds a beer-and-wine licence and forbids outside alcohol; Hampshire House and District Hall operate their own bars. The other 21 are unknown. The Massachusetts one-day special permit (local licensing authority, $75 or $150 per day, apply at least three weeks ahead, all-alcohol only for non-profits) is recorded in `reviewed-inputs.json`; who files it per room is unknown.

## 7. Pages that blocked capture

- **bpl.org** returned an AWS WAF challenge (HTTP 202, 1,994 bytes) to curl on every attempt, and the local headless Chromium crashed with a trace/breakpoint trap. The BPL pages used here were read through the r.jina.ai reader and are marked `_jina` in the capture index; the January 2020 pricing PDF was fetched directly from the library's CDN.
- **mass.gov** returned HTTP 403 to curl; the ABCC page was read through r.jina.ai.
- **animeboston.com** and **bostonbookfest.org** returned HTTP 403 to curl; Anime Boston was read through r.jina.ai, and the Book Festival was not recorded.
- **Greentown Labs** (Cloudflare), **WeWork/Spaces** (generic pages) and **Harvard i-lab** (no public rental URL found) are not recorded.

## 8. Organiser pages that disagree with themselves

- **PAX East 2027** — site navigation prints "Apr 21, 2027"; the show block prints "Apr 22 - 25, 2027" with daily hours. The calendar record uses 22–25 April and carries the conflict as a question.
- **Anime Boston 2027** — the page title prints "May 27-29, 2027"; the body prints "May 28-30, 2027". The calendar record uses 28–30 May and carries the conflict as a question.
- **Startup Boston Week** — prints "September 14 - 18" and "SBW2026"; the year comes from the label, not from a printed year beside the dates, and the community record says so.

## 9. Holiday registry limits

- The **US-MA public** coverage attests 2027-01-01..2028-01-07 in one row; no Massachusetts public-holiday gap exists in 2027.
- **Evacuation Day (17 March 2027)** and **Bunker Hill Day (17 June 2027)** are Suffolk County days only; the registry labels them "(Suffolk County)" and this bundle repeats that label rather than presenting them as statewide.
- The **US-MA:bps school** coverage attests 2027-01-01..2027-06-30 from the SY26-27 calendar. Its second coverage row (2027-07-01..2028-06-30) is `pending` because the district has not posted a 2027-28 calendar, so the **summer recess and every SY27-28 break are unknown**. The BPS page was checked on 2026-12-01 and lists only SY26-27 and earlier editions.
- There is no City of Boston municipal holiday row in the registry, so no city-only holiday is asserted.

## 10. What is inference, not evidence

Where a record's `evidence.inference` says a room is "a strong fit" or "the open items are price and the alcohol rule", that sentence is the researcher's reading of the captured facts, not a claim from the source. It is displayable uncertainty only; it never upgrades a tier.
