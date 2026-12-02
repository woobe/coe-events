# Source uncertainty notes - Denver 2027

Access date 2026-12-02. These are the places where the evidence is thin, contradictory or absent. They are stated here so the records can be read honestly.

## Prices

- **McNichols rates are dated 2024.** The capacity-and-rates page prints '2024 Rental Rates / last date of revision 4/5/24' and says 'The City and County of Denver reserves the right to adjust rental rates at any time unless there is a fully executed contract in place.' The records use the printed 2024 figures and carry a final-quote question; they are not 2027 quotes.
- **History Colorado fees are a search-indexed rate sheet.** The PDF was fetched from a pricing-sheet host and prints 'History Colorado Center Daytime Rates' with no revision date. Non-profit, military and government discounts exist ('Ask your catering manager') and are not applied. The sheet prints four fee columns per room — weekday half day, weekday full day, weekend half day and weekend full day — and the records store the **weekday full-day** column for the three daytime rooms (Ballantine USD 550, 3rd Floor Boardroom USD 600, Martin Foundation USD 700) and the **weekday evening** column for Cafe Rendezvous (USD 800); the weekend full-day figures (USD 400 / USD 400 / USD 850) and the Saturday/Sunday evening figures (USD 1,050 / USD 650) are printed in each record for comparison. A weekday candidate is supported by the stored weekday column; a weekend hire would cost less on the daytime rooms and more for Martin.
- **Denver Parks rates are an inventory PDF dated 1.29.26.** The rate is per hour with tables and chairs included; projectors, sound systems and microphones are 'available upon request' with no printed fee.
- **Hourly-to-day conversions are estimates.** Denver Parks and Thrive Cherry Creek publish hourly rates only; the record multiplies by 8 and says so in `rate_estimate_note`. No hourly rate was converted silently.
- **No price includes tax.** Colorado state sales tax and the Denver combined rate are not stated on any captured page; no tax is added or removed.

## Windows

- **No venue publishes a 09:00-21:00 hire window.** Six rooms cover 09:00-17:00 on the printed hours; eight cannot reach 17:00; eleven print no clock interval at all.
- **Denver Parks hours are centre hours, not rental hours.** The rentals page says 'After-hours rentals may be accommodated based on staffing availability and include an additional cost for staff', which is a route, not a printed window. The recorded window is the centre's published opening hours.
- **Alliance, McNichols, RedLine, Thrive and Mile High print no hire window.** McNichols prices a 'standard 10 hour block' with no start time; RedLine prints gallery hours (Tue-Sun 11am-5pm) that are not rental hours; The Alliance Center prints nothing.

## Capacity

- **Mile High Station** prints 'up to 1,200' for the venue, not a room. No 50-person room capacity is evidenced.
- **RedLine Main Exhibition Space** prints 90 at tables, 140 lecture and 250 standing; the record uses 140 (lecture) and the room is flagged oversized-band by the scorer.
- **Thrive Cherry Creek** prints 'three meeting rooms for groups of 2 to 32, plus a Training Room that doubles as event space' and a FAQ line about 'training rooms for 13-80 people', but prices no training room. The only priced room holds 32.
- **History Colorado 3rd Floor Boardroom** prints conference 40 against a 50-person brief; it is kept in shortlist_ready with a `capacity_40_49` flag rather than promoted.

## Coordinates

- All 24 sourced pins are US Census Geocoder address-range interpolations, not building or door pins.
- **Mile High Station is unsourced.** Three queries for '2027 W Colfax Ave, Denver, CO 80204' returned no match; a fourth returned 2027 **E** Colfax Ave, a different street, and is recorded as a failed lookup rather than used. The record has null coordinates and the `map_location_unknown` flag.

## Food, alcohol, tech

- **Food delivery is unknown on every record.** No captured Denver page states whether a caterer may deliver.
- **Alcohol:** Denver Parks prohibits it; The Alliance Center allows it 'for some private events only'; the other 15 records publish nothing. The Colorado Liquor Enforcement Division host did not resolve, so no state permit or fee is cited.
- **Wi-Fi** is printed on one page (Thrive Cherry Creek). **Screen** is printed on seven: three History Colorado daytime rooms (Ballantine Classroom, 3rd Floor Boardroom and Martin Foundation Room), three Denver Public Library rooms (Gates Meeting Room, 7th Floor Training Room and Park View) and Thrive Cherry Creek. History Colorado's Cafe Rendezvous states that basic A/V is not available. No page publishes a recording statement. **Accessibility** is printed at room level on none: the only concrete line is Park View's 'dedicated, all-gender restrooms designed for comfort, privacy, and accessibility' and '2 accessible stalls', recorded as a restroom-level partial; the other 24 records carry access unknown.

## Transit and access

- **Transit is named on three records only, all one building.** The three Alliance Center rooms print 'less than a block from Union Station'; it is the same stop for the same address, not three independent finds. RedLine's Main Exhibition Space prints 'close to the light rail and many bus stops' without naming a stop, recorded as unnamed. The remaining 21 records carry an explicit per-record unknown in `evidence.transit`; no stop is inferred from an address.
- **Accessibility is unprinted.** No captured Denver venue page carries an accessibility statement (step-free entry, lift, accessible WC). The single concrete line is the DPL guide's Park View 'dedicated, all-gender restrooms designed for comfort, privacy, and accessibility' and '2 accessible stalls', a restroom statement graded partial rather than a venue-access yes. Every record carries `evidence.access`; 24 are unknown.

## Events

- **mira gather** is a JavaScript application. Two Denver 2027 rows were read from the saved page's embedded JSON: FinAi Banking Summit (2027-03-01..02) and ETHDenver (2027-03-24..25, described on Mira as provisional). Only ETHDenver survives because ethdenver.com prints the dates itself; finai.events returned 403.
- **ETHDenver's own site** prints 'March 24 & 25, 2027 - Denver' and 'New website in the works. Full event details and registration information coming soon.' The venue and the side-event week are unknown.
- **No AI Tinkerers Denver chapter** could be confirmed, and the Luma Decentralized AI Days past calendar contains no Denver occurrence.

## Registry

- **Edition cited: 9be2c344**, the registry edition installed on 2026-12-02. The US-CO and US-CO:dps rows were checked against edition 3778bbbb (the edition installed at build time) and are identical: 12 US-CO rows and 16 US-CO:dps rows in both. Edition e37cb4cc carries 60 jurisdictions and no US-CO or US-CO:dps rows, so it cannot be the source for the Colorado or DPS sections.
- The US-CO:dps summer row 2027-06-05..2027-08-22 is flagged `needs_human_verify` because it is the complement of two printed bounds (last day 4 June 2027, first day 23 August 2027), not a printed break.
- The brief describes a DPS 'early August start'; the registry's 2027-28 calendar prints the first day of school K-12 as 23 August 2027. The registry figure is used and the discrepancy is flagged.
