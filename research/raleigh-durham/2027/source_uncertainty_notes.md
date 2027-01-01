# Source uncertainty notes — Raleigh–Durham 2027, Run A

Access date: **2026-12-14**. Every claim below names its capture; claims without a capture are written as unknown.

## Event exclusions (captured organiser-dated events not in calendar_conflicts.json)

- **February 2027 Triangle Startup Collective Event with Jon Klinger** — 2027-02-08, 6:00 PM EST, Raleigh Founded, 509 W North St Suite 224 (capture `meetup_triangle_startup_collective.txt`). Excluded: the printed name and description ("the Triangle's monthly meetup for startups") carry no AI/ML/Web3 topic, and the `related`-kind relevance enum has no startup value; it is not a logistics record either. Declared here rather than forced into a row.
- **The Early-Stage Mindset: Fireside Chat with Chris Heivly** — 2026-12-14 (same capture). Excluded: 2026 date, calendar is 2027 only.
- **Deep Learning RTP sessions** — 2026-12-16 (capture `meetup_deep_learning_rtp.txt`). Excluded: 2026 dates.
- **All Things AI Holiday Social with All Things Open** — 2026-12-15, Carolina Theatre (capture `meetup_all_things_ai_live.txt`). Excluded: 2026 date.
- **AI Tinkerers Raleigh** — capture `aitinkerers_raleigh_try.html` prints past 2026 events and "Raleigh Next: Thu" with no calendar date. Excluded: no dated 2027 event on the captured page.
- **Red Hat Amphitheater replacement** — capture `redhat_wral.txt` prints "on track to open in June 2027" (month only). Excluded: no exact date; recorded as a declared gap, not a row.
- **Raleigh-Durham Startup Week (RDSW)** — capture `rdu_startup_co.txt` prints "flagship event each April" with no 2027 date. Excluded: no dated 2027 event printed.
- **miragather.com / ?tab=side / /ai** — 91 dated 2027 rows in `__NEXT_DATA__`, none mentioning the Triangle. Excluded: no local event.
- **luma.com/decentralized_ai_events?period=past** — 8 past events (2025–2026), `upcoming_event_count` 0, no 2027 date. Excluded: no local dated 2027 event.

## Blocked, shell and fallback pages

- `aitinkerers.org/all_cities` — Cloudflare challenge shell ("Just a moment...", 5,352 bytes). Recorded as a challenge shell; the chapter page was captured instead.
- `raleighnc.gov` Tucker House and Museum rentals pages — HTTP 403 to curl (both UAs tried). Museum page recovered via `r.jina.ai` (`raleigh_museum_rentals.jina.txt`, 5,003 bytes). Tucker House recovered via a Wayback snapshot of 2026-10-27 (`tucker_house_wayback.txt`, 132,693 bytes); the r.jina.ai reader for Tucker House returned a CAPTCHA shell (`tucker_house.jina.txt`, 488 bytes). The live-page 403s are kept as evidence files.
- `carync.gov` rental-information page and Room Rental Guide PDF — HTTP 403 to curl; recovered via `r.jina.ai` (`cary_arts_rental_info.jina.txt` 72,734 bytes; `cary_arts_rates_pdf.jina.txt` 8,505 bytes, guide updated 8.3.26).
- `recitynetwork.org/event-space` — the live curl capture carries JSON-LD only (6,087 bytes); the rate figures ($450/hr, $99/hr) and amenity bullets come from the `r.jina.ai` reader capture (`recity_jina.txt`, 3,470 bytes). The Wayback lookup returned 404 (`recity_wayback.txt`). The page-embedded geo pair (35.9940/-78.8986) diverges from the saved Census response (36.000468/-78.896385) for the same street address; the Census pair is recorded and the divergence is declared here.
- `partyslate.com/event-spaces/19667` — the live curl capture is a JS shell (10,297 bytes, CSS only); the Rye Bar capacity, pricing and amenity evidence come from the `r.jina.ai` reader capture (`partyslate_rye_bar.jina.txt`, 25,311 bytes). PartySlate is a third-party directory; the Marriott operator events page carries no Rye Bar room-level page, so the directory is the citation and is labelled as such in the record.
- `meetup.com/web3triangle` (en-AU URL) and its r.jina.ai reader — client shells with no readable group content; every unreadable field (member count, cadence, typical venue) is null with a verification question. The Discord mention exists only in the search snippet, not in any capture, and is not used as evidence.
- `meetup.com/al-things-ai-live/events/past/` — HTTP 200 but a client shell (22,920 bytes, no dated event list).
- `google.com/maps` Cambridge House place page — HTTP 200 client shell (205,964 bytes); the "Permanently closed" status appears only in the search result, so the lead is declared here rather than kept as a closed venue record. A saved Census response for 407 N Person St exists at `captures/geo/cambridge_house-census.json` and backs no scored room.
- `nestraleigh.com/conference-rooms` — HTTP 404 (571,165-byte Squarespace 404 shell); the event-package evidence comes from the homepage capture.

## Data and coverage gaps

- **Cameron Village:** no room-level lead surfaced; search 7 returned only directory indexes. The Raleigh cluster rows are all Downtown. Declared gap.
- **Transit:** 0 of 28 captured venue pages name a rail or bus stop; 28 explicit unknowns with questions. No stop is inferred from an address. Declared gap.
- **Insurance:** no captured venue page prints an insurance requirement for a 2027 hire; carried as open questions through final_quote/booking_terms where applicable. Declared gap.
- **Provisional school span:** WCPSS-COV-02 (summer break 2027-06-10..2027-08-22) is a `derived_complement` flagged `needs_human_verify` in the registry; the unprinted interior (12–15 August and 21–22 August 2027) is carried by that derived row. Recorded as a provisional span, never as a printed date. Declared gap.
- **Member-count divergence (All Things AI):** 5,178 on the Meetup group page capture, 5,025 on the allthingsai.org capture; both recorded with their sources.
- **Chamber boardroom capacity divergence:** the captured page prints "up to 28 people" in the introduction and "up to 24 people" in the section; the event-space figure of 60 guests is recorded and the boardroom divergence is a verification question.
- **Marriott `maximumAttendeeCapacity` semantics:** the JSON-LD figure is the largest capacity across setups (e.g., University A 75, Edison A 80); theater-style capacities are not printed per room, so a capacity question is attached on both records.
- **No dedicated data-science group** surfaced beyond the AI/ML groups recorded; the data lane is covered by Deep Learning RTP and the Raleigh AI/ML group. Declared gap.
- **Trophy Brewing and Top Box pins:** Census lookups failed (recorded inside the saved responses); saved Nominatim responses back the pins at locality-area precision. The Trophy address has no printed street number on the captured page; the Top Box address is printed on the Fullsteam footer ("Fullsteam at Boxyard RTP 900 Park Offices Dr. Durham, NC 27709").
- **City of Raleigh Museum address:** the raleighnc.gov capture does not print a street address; "220 Fayetteville Street, Raleigh, NC 27601" comes from the Eventective listing capture (third-party directory).
- **Stockroom address:** the page prints the venue name "The Stockroom at 230" and "nestled on Fayetteville Street in the center of downtown Raleigh" but no full street address line; the recorded address combines the printed number and street, and the Census response for "230 Fayetteville St, Raleigh, NC, 27601" backs the pin.
- **No 2027 availability is printed anywhere** in the venue set: every record carries an availability question, and no `eligible` tier is claimed.
- **No date is selected, ranked or recommended** in this run; the scorer's `--event-date` is the research access date because no 2027 date exists to pin.