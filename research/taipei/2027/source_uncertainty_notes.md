# Source uncertainty notes — Taipei, 2027

Access date 2026-12-02. These are the limits behind the records; they do not upgrade anything to a fact.

## Price years and bases

- **TICC** prices come from the price list published on 115年9月4日 (4 September 2026, ROC year 115) and the room pages. They are current printed rates, not 2027 quotes. The capture prints no tax wording, so tax status is unknown (the record carries a VAT question); AV is chargeable and the notes say the projector is charged separately.
- **Nangang Exhibition Hall 2** rates come from the TAITRA fee basis implemented 2026-08-01, in TWD per hour, tax excluded, with a printed minimum of eight hours per day. A 09:00-21:00 hire crosses the day (08:00-18:00) and night (18:00-22:00) bands.
- **GIS NTU, TWTC, CHT** prices are the printed session/day rates on the pages captured; GIS adds a 10% cleaning fee, which is not included in the record cost.
- **SPACECO and 華岡** print hourly rates; the 華岡 weekday hourly rate is "from" NT$1,880 for the combined space and the 4-hour block is NT$6,900.
- **GTB 市府中心, Evergreen and W Taipei** differ on price: Evergreen and W Taipei print no price at all and carry `cost_basis: unknown` plus a `cost_unknown` question; GTB prints tax-inclusive weekday session rates (NT$10,500 half-day / NT$21,000 full day / NT$15,750 evening), so its record is priced from the full-day rate.

## Capacity

- Capacities are the operator's printed seating counts (`seated`) or a printed range (`venue_claim`). No capacity is measured or inferred.
- W Taipei prints an 800-guest ballroom and no smaller room capacity; the record is a scale reference, not a 50-person option.
- Songshan Cultural Park prints floor area (274 ping main hall) and no seated capacity, so its capacity is 0/unknown and the record is a lead.

## Coordinates

- Every non-null pair equals a coordinate in a saved geocoder response for that venue or building (`captures/geo/`: 12 Nominatim responses plus one Photon fallback). 20 records are building or named-venue matches; 3 are street-level road segments where Nominatim has no house number (SPACECO 松江南京, SPACECO 中山國小, CHT 大安).
- The Evergreen pin is the OSM object named 長榮海事博物館 at 中山南路11號, the same building as the convention centre; the venue's own address is printed on its page.
- No coordinate was taken from a directory, a map screenshot, or another venue.

## Transit

- Where a station is printed on the venue's own page, the record names it: TICC (台北101/世貿站 Exit 1), GTB (市政府站), SPACECO (中山國小 Exit 2, 松江南京 Exit 3), 華岡 (大安站 Exit 4/6), CHT (大安站, 6-minute walk).
- The other 14 records carry an explicit unknown. No stop is inferred from an address, even where a station is obviously nearby (for example Nangang Exhibition Hall 2).

## Events

- Only three 2027 rows could be tied to an organiser page: COMPUTEX (organiser guidelines page), Smart City Summit & Expo (Taipei City Government page printing the date span), BIO Asia-Taiwan (organiser site).
- The Smart City row's venue is not printed in the captured sentence; the row is flagged and carries a venue question rather than assuming Nangang.
- SEMICON Taiwan 2027 (18-20 August, per its own site) and COSCUP 2027 (August, dates TBA) were blocked or undated at the organiser page, so they are declared gaps, not rows.
- Taipei Tech Week 2027 prints "November 2027" only, with no ISO dates; it is not a row.

## Holidays

- The TW public rows and the TW:taipei school rows are read from the installed plan-event registry, whose captures are in the skill's `references/tw-captures/` (DGPA 116年 calendar, Executive Yuan letter, MOE rules, Taipei City Education Department page).
- The registry's 2027 public layer is attested for the year; the school layer prints the winter break (2027-01-21..2027-02-10) and summer break (2027-07-01..2027-08-29), with coverage resuming 2028-01-08. It does not print a dated 116學年度 first-semester start, and the ledger leaves 2027-08-30..2028-01-07 uncovered rather than inferred.
- Make-up working weekends (補班) are not carried as rows in this bundle; absence of a make-up row is not evidence that none exist.

## Communities

- Activity grades use only dates printed in the captures. Future-dated events (The AI Collective, 3 and 17 December 2026) are graded intermittent, not active.
- Member counts are the platform figures at the access date (Meetup, GDG) and move over time.
- No community page captured here prints venue-partnership or co-host language, so none is marked co-host open.
