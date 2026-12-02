# Source uncertainty notes — Sydney 2027

Access date 2026-12-02. Everything below is a recorded problem with the evidence, not a judgement about the venue.

## Conflicts found inside the evidence

1. **Stanton Library conference room has two council prices.** The room's directory record prints `Weekdays until 5pm $65 per hour, $300 daily rate`, `Weekdays after 5pm $75 per hour` and `Saturday and Sunday $75 per hour, $250 daily rate`. The council's library fees-and-charges page, for the same room, prints `$62 per hour, $290 daily rate`, `Weekdays after 5pm $72` and `Saturday and Sunday $72 per hour, $220 daily rate`. The record stores the directory-record figures and carries a question naming both. Neither page says which supersedes the other, and neither carries an effective date.

2. **Stone & Chalk's published Sydney Startup Hub guide is out of date.** The 15-page event guide still being served from Stone & Chalk's asset host prices six rooms at `Level 4/11 York Street`, including `The Gallery $2,000-$3,850` and `The Loft $1,300-$2,850`. The hub closed in August 2025 and Stone & Chalk's own site now names `Level 1/477 Pitt St, Haymarket`. Those six rooms are therefore **not scored**; they are recorded in `venues.closed.json`. The still-live Tech Central venue prints no room name, capacity or price at all, so its single record is a `cost_unknown` lead-adjacent shortlist entry with a room-assignment question.

3. **A room's printed "capacity" is not always a seated capacity.** Customs House meeting room prints `50 people – or 24 people seated at tables`; Reginald Murphy prints `60 people – seated 30, cocktail style 60`; the Barnet Long Room prints `200 people` with no layout breakdown; Stanton prints `30 seated at tables or 50 lecture-theatre style`. The record stores the headline figure as `capacity_comfortable` with `capacity_basis: venue_claim` and attaches a layout question where the seated number is materially lower.

4. **Price and size do not move together in the Town Hall group.** The Southern Function Room (100 theatre) prints `$1,992` for 8 hours while the larger Barnet Long Room (200) prints `$2,272` and the Marconi Room (150) prints `$3,448`. Both are printed figures, not typos detected; the rooms have different inclusions (Barnet includes projector, screen, microphones, speakers and staging) and the Marconi is in Town Hall House rather than the Town Hall. No reconciliation is asserted.

5. **The Juanita Nielsen closure has no year.** The page prints `Our hireable spaces are unavailable at times during the upgrade works` and `the dates each space is unavailable from early September to early November`. It does not print the year, so the record carries a question rather than a closure assertion; the room stays in the live set with an availability flag.

6. **DataEngBytes prints a meetup time that cannot be local.** Its Sydney page prints `Next meetup: Thursday 17 December 2026 · 5:30 pm UTC`, which is 04:30 on 18 December in Sydney. The local start time is unconfirmed and is carried as an uncertainty note on the community record.

7. **CryptoCon's 2027 dates sit on a page still written for 2026.** The page prints `13-14 November 2027` and `CryptoCon Sydney 2026 | Australia's Crypto & Web3 Conference` in the same document, with a 2026 countdown. The 2027 dates are recorded as organiser-printed and carry a verification question asking whether they are the current edition.

## Blocked lanes (no record asserted)

8. **State Library of NSW** — the 2027 venue hire information kit PDF and the venue pages returned HTTP 202 with a 2 KB interstitial on every direct attempt, and the r.jina.ai reader returned 403 for the same URLs. A search snippet shows the kit prints `prices quoted in this document include GST` and a `$3400` figure, but no page body was captured, so no SLNSW room is recorded from a snippet.
9. **Gartner** — the Sydney security summit page returned 403. No Gartner row in the calendar.
10. **InnovationAus** — the Sydney Startup Hub relocation article returned 403; the Luma farewell page and SmartCompany were captured instead.
11. **Fair Work Ombudsman** — the 2027 public holidays page timed out on two attempts (60 s and 150 s). The NSW Government page was captured and is the only holiday source cited.
12. **UTS and Tank Stream Labs** — the UTS venue-hire URL 404s and Tank Stream Labs' event-space URL 404s. No record is asserted for either; Tank Stream's home page shows a Barangaroo address, which was not developed further.

## Inferences that are flagged, not asserted

13. **Sydney Startup Hub farewell date.** The Luma page prints `Date: Thursday, 7 August` with no year. 7 August 2025 was a Thursday, and SmartCompany's 2025-09-29 report describes the hub's end, so the closure is recorded as August 2025; the record states that the year is inferred from the weekday and the corroborating report.
14. **Crows Nest is treated as North Sydney.** The centre is at 2 Ernest Place, Crows Nest, inside the North Sydney LGA but about 2.5 km from North Sydney station. It is carried under the North Sydney cluster and the record prints the Crows Nest metro walk (six minutes) rather than implying a North Sydney station walk.
15. **SXSW Sydney's absence is sourced from trade press.** Skift (2026-01-15) reports that SXSW Sydney `will not return in 2026 or beyond` after the NSW Government withdrew funding. No organiser page was captured. That is enough to justify *not* recording a 2027 row, and it is not used to claim anything else.

## Precision and completeness

16. **Coordinates.** All 26 live records carry a numeric latitude/longitude and the Nominatim query string that produced it. 21 matched a building or amenity polygon (`geo_tier: building`); 5 matched only the street (`geo_tier: street`: Redfern Oval Community Room, Darlinghurst Community Space, Booler Community Centre, Darlington Activity Centre, Ron Williams Community Centre room). No door pin is claimed at any tier.
17. **Photos.** Five operator images across four rooms; 22 rooms have no image that names the room. The City of Sydney room galleries carry descriptive alt text (`A large room with groups of people sitting at tables`) that does not identify the room, so those images are withheld rather than labelled from a visual guess.
18. **Holiday registry.** The installed registry edition has 67 jurisdiction ids and **none starting with `AU`**. The AU, AU-NSW and AU-NSW:doe layers are being built in parallel; this bundle asserts no registry-derived holiday date and no school break, and the NSW dates it does state come from the NSW Government's public-holidays page.
19. **No 2027 availability exists anywhere in the package.** Every record carries an availability question. No price is a written quote; 11 are rate estimates and 14 are published rates.
