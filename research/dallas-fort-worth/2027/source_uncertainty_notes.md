# Source uncertainty notes — Dallas–Fort Worth 2027

Access date: **2026-12-13**. This file records what could not be established, so a reader does not mistake silence for a negative fact.

## Per-record uncertainties

- **All 30 venue records** — no 2027 availability is published by any operator; every record carries an availability question. A price is a published rate, not a quote or a hold.
- **All 30 venue records** — an accessibility question is carried, because no operator prints a room-level accessibility statement except the Texas Theatre (accessibility page) and the three Hyatt Regency Dallas rooms (a venue-level "ADA/Wheel Chair accesible" bullet on the Visit Dallas directory page). The scorer treats accessibility as a material question, so every record grades as lead.
- **27 of 30 records** — transit is an explicit unknown. Only the three Hyatt Regency Dallas records name a stop (Union Station, DART Light Rail, from the directory line "connected by underground concourse to historic Union Station with direct access to DART Light Rail"). No stop is inferred from an address for the other 27.
- **Three unsourced pins** — Jam Box Events (921 N Riverfront Blvd), Ninety Seven Pictures (Dallas Design District, no street number printed) and Fort Worth Community Arts Center (1300 Gendy Street) returned no Census address match on both the first and (for Jam Box) the retry query. Their `latitude`/`longitude` are null and `geo_tier` is `unsourced`; the saved no-match responses are kept as evidence (`captures/geo/jambox_921_riverfront.json`, `jambox_921_riverfront_retry.json`, `book97_design_district.json`, `fwcc_1300_gendy.json`).
- **Block- and session-priced rooms** — the Dallas Central Library amounts (USD 70) are the nonprofit 4+ hour tier of a fee table printed with 1-2hrs/2-4hrs/4+hrs increments (the 1-2 hour nonprofit rate is USD 50; the profit/individual row is USD 175/200/250); the Modern Grand Lobby (USD 5,000) and Cafe Modern (USD 2,500) are printed day prices; the Perot Lower Level (USD 2,400) is a printed facility-rental minimum; the Fort Worth Community Arts Center (USD 1,786) is a Wedding Spot "starting at" figure for 50 guests; LOOK (USD 299) is a per-session hire fee. The additional-hour or per-guest terms are in the questions, and no block price is silently multiplied into an eight-hour total.
- **Hourly-rate estimates** — Jam Box (USD 100/hr), COSIGN (USD 150/hr Mon–Thu), Perimeter Zen (USD 125/hr Mon–Thu), Vine Vintage Hall (USD 250/hr non-resident) and Vine Vintage Room (USD 125/hr non-resident) are stored as `estimated_from_rate` at the printed rate x 8 hours for the 09:00-17:00 fallback; the multiplication is stated in each `rate_estimate_note`, and the printed minimum-duration or weekend-package terms are quoted there too.
- **COSIGN Studios** — the Tagvenue listing prints contradictory catering lines ("Venue offers catering" alongside "No in-house catering available / No external catering allowed / Approved caterers only"); the record stores catering `unknown` and records the contradiction rather than resolving it.
- **The Joule** — the operator's spaces page returned HTTP 403 and the Wayback snapshot carries no room-level capacity chart in the captured text, so the record stores three unnamed meeting spaces with `capacity_comfortable` 0 and a capacity question.
- **Amon Carter Museum** — the inquiry form prints no per-room capacity, so the record stores `capacity_comfortable` 0 with a capacity question and the printed window ("cannot begin prior to 10 a.m. and must end by 10 p.m.", closed Mondays).
- **Fort Worth Community Arts Center** — the room type is not printed on either the Wedding Spot listing or the city's Wayback fee page; the record stores the printed 400-guest capacity and the USD 1,786 starting figure with a capacity and room-assignment question.
- **Nasher Sculpture Center** — the Boardroom prints a 40-person seated capacity (one below the brief) with a USD 2,000 daytime fee; the after-hours Boardroom+Terrace+Garden option prints a 50-person standing capacity at USD 6,000. The record stores the printed daytime figure and carries a capacity question.
- **Meadows Museum** — the Founder's Room prints a 50-person standing capacity with no rate; catering and alcohol routes are printed (museum-approved caterer; SMU Catering beer/champagne/white wine only).
- **Hotel Vin Grapevine** — the Tuscany B row prints a theater capacity of 80 from the capacity chart ("Tuscany B | 930 | 65 | 55 | 80 | 34 | 18 | 15"); no rate or hire window is printed. A new 6,000 sq ft ballroom is announced as "Opening Fall of 2027" with no exact date.
- **UT Arlington** — the Nueces room prints individual-section and whole-room capacities (theater 66 individual / 144 whole); the Census match returns ZIP 76013 against the printed address ZIP 76019, recorded not resolved. The College Park Center Club Suite prints 72 club seats with in-house catering; the private-event-spaces page returned HTTP 404 and the index page was captured instead.
- **Gaylord Texan** — the Pecos 4 Conference Room prints a capacity of 59 and Wi-Fi; no room rate or hire window is printed.
- **The Texas Theatre** — the Downstairs Auditorium seats 670 (printed on the technical page) with a printed accessibility statement; the catering page rendered as navigation only, so catering is unknown. The bar-open fee is "reduced or waived at the theatre's discretion".

## Refused or unreadable lanes

- **Omni Dallas Hotel meetings page** — HTTP 403 on the live fetch and via `r.jina.ai`; the Wayback snapshot (2026-08-14) carries the capacity chart and the "Arts District 3" row, and is the cited capture.
- **Hyatt Regency Dallas meetings page** — HTTP 403 live and via reader; the Wayback snapshot (2023-11-30) and the Visit Dallas directory page are the cited captures. The directory page prints the room table; the Wayback Hyatt page prints Marsalis/Cumberland hall images but no McMillan/Cockrell/Aerial Queen table.
- **The Joule spaces page** — HTTP 403 live and via reader; the Wayback snapshot (2026-08-17) carries generic event imagery but no room-level capacity chart in the captured text.
- **Fort Worth Community Arts Center rental-fee page** — HTTP 403 live and via reader; the Wayback snapshot (2026-11-04) carries the city fee-page shell without a room-level rate table, so the Wedding Spot listing is the cited price capture.
- **The Vine (gograpevine.com listing)** — HTTP 403 live and on retry; the Wayback snapshot (2026-09-17) carries the room descriptions, rates and alcohol rule, and is the cited capture.
- **UT Arlington College Park Center private-event-spaces page** — HTTP 404 on two attempts; the index page (`utacollegepark.com/events/corporate-and-private-events/index.php`) was captured and is the cited capture for the Club Suite.
- **aitinkerers.org/all_cities** — HTTP 403 live; the Wayback snapshot (2026-11-11) is a city directory listing "Dallas Fort Worth" among 285 chapters, with no event rows. Recorded as a directory shell, not an event source.
- **Dallas AI (dallas-ai.org)** — connection failure (HTTP 000) on two attempts; no record is asserted from it. The Dallas AI Meetup group page is the cited community capture.
- **Dallas Innovates guide (guide.dallasinnovates.com/meet-learn)** — connection failure (HTTP 000); no record is asserted from it.
- **Capital Factory Dallas** — HTTP 404; no start-up record is asserted.
- **Meetup /dfw-startup** — a group-not-found shell (title "Bending Spoons"); no start-up record is asserted.
- **Dallas Startup Week** — Cloudflare challenge shell (HTTP 403) on both the direct fetch and the `r.jina.ai` reader; no start-up record is asserted.
- **Texas Blockchain Council Dallas events page** — HTTP 200 but a client-rendered navigation shell with no dated event; the Dallas Blockchain Meetup page is the cited community capture.
- **Dallas Museum of Art host-an-event page** — HTTP 200 live (2.4 KB) and the Wayback snapshot (4.3 KB) are both shells with no room data; no DMA venue record is asserted.
- **Luma (Joe's Decentralized AI Days calendar)** — `luma_past.html` is a client-rendered date-picker shell and `luma_past.txt` is a month grid with no event rows, so no Dallas–Fort Worth 2027 row could be checked. This is a capture limit, not a checked absence.
- **Mira** — `mira_home.html`, `mira_side.html` and `mira_ai.html` were captured 2026-12-13. The embedded event payload holds three Dallas–Fort Worth 2027 rows (Dallas Family Office & High Net Worth Conference, Mining Disrupt, BitBlockBoom); each is corroborated on the organiser's own captured page. The `.txt` extracts are navigation-only, so the text layer shows no events.

## What a reader should not conclude

- A missing price is **not** free and **not** a rejection; it is an unpriced room with a cost question.
- A missing transit line is **not** a statement that the venue is unreachable; it is an unprinted fact.
- An `unknown` catering policy is **not** a no; the Texas Theatre's catering page rendered as navigation only, so its catering rule is unprinted, not forbidden.
- The three `unsourced` pins are **not** wrong addresses; the Census geocoder returned no match for the printed address string, and the pin is marked unsourced rather than fabricated.
- An all-lead shortlist is **not** a rejection of every room; it is the scorer's conservative result when every record carries a material accessibility question. The reader decides from the evidence.
- The 2027 rows are organiser-dated facts, **not** a shortlist of dates.