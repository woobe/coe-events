# Source uncertainty notes — Miami 2027

Access date 2026-12-01. These are the places where a reader could reasonably misread this bundle, and what the evidence actually supports.

## 1. Library fees depend on the applicant's status

The Miami-Dade Public Library System prints two regimes on one page: "There are no fees or charges for use of our library spaces by nonprofit and governmental entities and educational institutions" and, for for-profit entities, $75/hour for large rooms, $50/hour for medium and $25/hour for small. The recorded $600 estimate for each auditorium is the for-profit rate × 8 hours. If the Decentralized AI Day entity qualifies as nonprofit or educational, the room fee may be zero; that is a verification question, not an assumption.

The fee schedule's $75/hour row is labelled "Fees (up to 4 hours)". The eight-hour estimate is therefore an extrapolation of the printed hourly rate, not a printed full-day price.

## 2. Saturday hours are building hours, not guaranteed room availability

The Main Library and Miami Beach Regional pages print branch hours (Main Mon-Sat 09:30-18:00; Miami Beach Mon-Thu 09:30-20:00, Fri-Sat 09:30-18:00). A printed building window does not prove the room is free on a given Saturday, and both records carry an availability question. The 09:30 opening also means a 09:00 start is not available; both are graded `cannot_to_5`.

## 3. HistoryMiami capacity comes from a DDA guide, not the museum's own rate card

The museum's own pages print the address, the Government Center transit sentence and a contact, but no capacity or price. The 160-seat theater and 75-seat North Lobby come from the Miami Downtown Development Authority's *Downtown Miami Venues* guide (January 2025), an official economic-development publication. It is a year old at access time, so the capacities are recorded as venue claims with a freshness question.

## 4. 1111 Lincoln Road has two seasonal rates

The operator rate card prints peak season (November-April) at $15,000 for 1-250 guests and off season (May-October) at $20,000 for the same guest count. The bundle records the lower, peak-season figure and keeps the applicability as a verification question. Either figure is far above the $5,000 soft budget; the record is a market-ceiling reference, not a 50-person recommendation.

## 5. Newman Alumni Center has three rate columns

The rate sheet prints community, alumni/non-profit and university-department rates for each room. The community rate is recorded because the applicant's status is not settled. A 15% surcharge on the food-and-beverage sub-total and a mandatory authorized-caterer list apply to catered events. AV and staff are included in the flat fee; Wi-Fi and a screen are not stated.

## 6. The LAB's two buildings and four rooms

The host page lists six spaces under two venue names. The contact page (rendered with the headless browser) prints "THE LAB — 2750 NW 3rd Ave #24" and "THE DOCK — 400 NW 26th St". The four recorded rooms are assigned to the building their venue name belongs to: LAB Event Hall and LAB Living Room to 2750 NW 3rd Ave; Dock Event Hall and Dock Flex Space to 400 NW 26th St. No rate, hire window or station is printed for any of them.

## 7. Blocked operators and why they are missing

Coral Gables Museum, Pérez Art Museum Miami, Miami Beach Convention Center, Books & Books, Olympia Theater, The Moore and the University of Miami Student Center could not be read: each returned a Cloudflare/bot challenge, a dead host or an empty JavaScript shell on both curl and the Playwright headless shell. None is recorded from a search snippet, and none enters the scored set. This is the largest single gap in the bundle, because PAMM and the Convention Center are the two most obvious large Miami venues.

## 8. Transit is almost entirely unknown

Only three records name a stop on their own page: HistoryMiami's theater and North Lobby ("just steps away from the Government Center Metrorail and Metromover") and mindwarehouse ("near Metrorail (Government Center), Metromover (First Street)"). The two library branches sit beside Government Center but do not print the station, so they are recorded unknown rather than inferred. The other 21 records carry an explicit per-record unknown; 10 did so from the first pass and 11 were silent until review round 2 added the same sentence (three LAB rooms, Rubell, Superblue, two New World Center rooms and four Newman rooms). No stop is inferred from an address.

## 9. Alcohol, food delivery and insurance

No venue page publishes a room-level alcohol permission. Only mindwarehouse prints a rule: guests may be served, alcohol may not be sold, the reservation and insurance forms must record it, and a caterer serving alcohol must submit a Florida liquor licence. Florida DBPR/ABT pages were not captured, so no state fee or filing window is cited. Food delivery is answered only by mindwarehouse, which exempts delivery services from its caterer-insurance requirement. Insurance is explicit at mindwarehouse ($1M/$2M or onsite waiver) and 1111 Lincoln Road (licensee and all vendors), and not published by the libraries or museums in the captures.

## 10. Photos and view kinds

Five operator images are kept across six rooms. `view_kind` is taken from the operator's own alt text or filename — "Main Library Exterior", "Miami Beach Regional Library Exterior", "Meeting Space", the Newman building banner and Superblue's teamLab installation alt text — not from a visual inspection. The other 18 rooms have no operator image that identifies the room, and that is recorded rather than filled with a placeholder.

## 11. Holiday layers

- US and US-FL coverage each attest 2027-01-01..2028-01-07 in one row.
- The MDCPS lane is the district's **2026-2027** calendar. Its printed breaks touching 2027 are Winter Recess to 1 January 2027 and Spring Recess 22-26 March 2027. The 2027-28 Thanksgiving, winter and spring breaks are `pending`, and 2027-07-01..2028-01-07 is an audited `unpublished` unknown. No February recess is printed (15 February is All Presidents Day only).
- Florida's legal-holiday lane is broader than the state-agency paid-holiday list. It includes Robert E. Lee's birthday, Lincoln's birthday, Confederate Memorial Day, Pascua Florida Day and a county-limited Shrove Tuesday on 9 February. The three state-agency observance dates (18 January, 26 November, 24 December) are separate rows suffixed "(state agencies)".
- The statute fixes Martin Luther King's Birthday on 15 January 2027 (a Friday); state agencies observe the third Monday, 18 January. Both rows exist and are not the same holiday.
- There is no City of Miami municipal row, so no city holiday is asserted.

## 12. Community counts that are not local

- AI Tinkerers cites "281 cities, 148,000+ members" globally; no Miami member count is printed.
- AI Professionals cites "over 70,000" globally; the Miami Meetup group prints 1,037.
- AI Builders prints 3,425 Meetup members and describes a 5,000+ multi-city community.
- hello_miami (~1,000), ÁgoraÑ (nearly 500) and Purple Horizons (2,500+) come from Refresh Miami's March 2026 profile, not from the groups' own pages.
- Miami AI Hub's 7,000+ is the Hub's own community claim.

## 13. Calendar thinness

Eight organiser-dated 2027 rows, all `major_other` logistics flags. No AI or Web3 community 2027 date is asserted, because none of the 13 groups publishes one. Miami AI Week (20-22 August 2027) is an unverified lead only: the site was Cloudflare-blocked on every capture attempt. Art Basel Miami Beach 2027 has not announced dates; Miami Book Fair 2027 dates were not published at access time.
