# Source uncertainty notes — San Diego 2027

Every item below is a place where the evidence is thin, contradictory or explicitly unknown. None of them is smoothed over in `venues.raw.json`.

## Listed price contradictions

- **Porto Vista Hotel** prints "$1,150 to $900,000 for 50 Guests". A $900,000 upper bound is not a plausible room price; the record stores USD 1,150 and the gap list says the upper bound is unused.
- **Handlery Hotel San Diego** prints two different ranges: the directory card says "$900 to $1,950 for 50 People", the detail page says "$3,700 to $4,600 for 50 Guests". The detail page is stored.
- **The Loft @ Spark Studio Soundstages** prints "$1,400 to $3,750 / Meeting" on the card and "$2,450 to $3,950 / Event" on the detail page. The detail page is stored.
- **Mission Hills Venue** prints "$596 to $3,500 / Meeting" on the card and "$1,500 to $4,000 / Wedding" on the detail page. The detail page is stored, and the record's question names both.

## Address and coordinate issues

- **Balboa Park Club address.** The city page prints `2150 Pan American Road West`; the permit site table prints `2144 Pan American Road W`. The record uses the permit site's 2144 because the geocoder resolves it as a building; the discrepancy is declared.
- **War Memorial Building.** The city page prints no address; the park's permit table prints `3325 Zoo Dr.`. Nominatim resolves 3325 Zoo Drive to the park's north edge (32.7400933, -117.1480771), roughly 1.3 km from the Pan American Plaza building. No pin is claimed and the rooms are not recorded.
- **Casa del Prado, Recital Hall.** The city pages print no street address; the permit table prints `1650 El Prado` and `2150 Pan American Rd. W`. Coordinates come from those addresses, building tier.
- **Eight saved geocoder responses are not cited by any record.** `captures/geo/` holds 35 responses in total: 27 are cited by the 30 records (the two Balboa Park Club rooms share `addr_bpclub_pan_am`, and the three Central Library rooms share `addr_central_library`), and eight are unused probes. The unused files are alternate-address lookups (`addr_balboa_park_club` and `addr_casa_del_prado`, both building-name queries; `addr_recital_hall`, the only empty response), the two War Memorial probes (`addr_war_mem_zoo` for 3325 Zoo Drive and `addr_war_memorial` for 3325 Park Boulevard; both pins land about 1 km north at the park's north edge, so the rooms were not recorded), and discovery lookups for venues that were not recorded (`addr_flora`, `addr_hgi_mission_valley`, `addr_the_quin`). `addr_andaz`, `addr_marriott_la_jolla` and `addr_intercontinental` hold the accepted re-query responses; the earlier failed first-pass responses were not retained.

## Capacity uncertainty

- Every capacity is `venue_claim`; no record prints a seated count measured by a third party.
- **Central Library Mary Hollis Clark Conference Center** is 46 seats, below the 50-person brief. It stays `shortlist_ready` with a capacity_40_49 flag because the brief is 50 but the room is priced and bookable.
- **Central Library** capacities (300 / 46 / 500) come from the library's own fee table; Eventective lists the building at 216 with no room breakdown.
- **Casa del Prado** prints "Various classrooms hold from 66 to 210" without naming which classroom holds what, so only the Majorca Room is recorded.
- **San Diego Marriott La Jolla** prints a 1,000-theatre ballroom and a 14-person boardroom, with salons in between whose individual capacities are split across a long chart; only the ballroom is recorded and it is oversized for 50.

## Hours and event window

- Only the four Balboa Park rooms print a hire window (8 a.m. to 10 p.m.). Every other record's `event_window_status` is `unknown` because its captured page prints no hours. A hotel that plainly operates all day is still recorded as unknown: the rule is what the page prints, not what a hotel normally does.
- The Central Library policy prices 4-hour blocks, charges ancillary staffing outside open hours and does not print the open hours, so a 09:00-21:00 hire is a question rather than a fact.

## Community date years

- Meetup pages print the current year as a bare month and day ("Sat, Nov 7", "Wed, Mar 25"). Those dates are quoted as printed and the records that depend on them are graded `intermittent`; no year is inferred.
- **GDG San Diego** renders dates in a Spanish locale ("22 dic 2026", "25 sept 2026"). The ISO forms 2026-12-22 and 2026-09-25 are conversions of a printed day-month-year, and both forms are written in the record.
- **AI Tinkerers San Diego** prints a 3 December 2026 event and past meetups from September to November 2025; the most recent past event is 377 days before the access date, so the record is `intermittent` even though the chapter is clearly live.

## Event and calendar uncertainty

- **TED2027** is recorded as `major_other` for hotel and transport demand only. Its attendance is not printed on the captured page.
- **Life Sciences AI Summit 2027** prints a venue-to-be-announced line; no venue is asserted.
- **Mira** serves a shell page to the client for all three tabs; the rendered `/ai` calendar shows December 2026 with no San Diego entry, so no Mira-sourced event is claimed.
- **Luma** `decentralized_ai_events?period=past` renders an empty event list in the captured text; no past San Diego Decentralized AI Day is claimed.
- **AI Tinkerers San Diego** is listed in the all-cities directory, but the directory prints no San Diego event count, so none is claimed.
