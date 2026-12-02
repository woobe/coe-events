# Source uncertainty notes — Hanoi, 2027

Access date 2026-12-02. This file records conflicts and things the evidence does not settle. It is not a date proposal.

## Conflicts and dual figures

- **Tết closure.** The brief gives 5-13 February 2027 as the practical closed window. The Government's published 2027 leave schedule gives the statutory public-employee block as 4-10 February 2027 (five statutory days 4-8 February plus compensatory 9-10 February). Both are recorded: the statutory block as sourced fact, the 5-13 February window as planning guidance. They are not the same thing and the bundle does not merge them.
- **Toong Embassy price.** The English page prints the event venue "from đ1,200,000/ hour"; the Vietnamese version of the same page prints "từ 8.000.000đ/4 giờ", which is VND 2,000,000 per hour if the four-hour block is read straight. The English floor is used for scoring and the conflict is printed in the record; a written quote is required.
- **Vplace price unit.** The operator's own price list prints VND 2,400,000 against "60 chỗ" and VND 2,900,000 against "80 chỗ" with no unit on the line. A secondary directory (Maison Office, not used as evidence) prints "from 399,000 VND/hour" for the same operator. The two cannot both describe the same booking, so both records are cost-unknown with a unit question rather than converted.
- **VIETNAM EXPO duration.** The organiser page prints "13 – 15 May 2027" and "open to visitors from 9:00 AM to 5:00 PM, from 13 – 15 May 2027" but also "over the four days of the exhibition". The record stores the printed dates 13-15 May and notes the four-day phrase.
- **InterContinental Grand Ballroom.** The hotel page prints "capacity of up to 420 guests" and a room card "1st Floor 450 Guests"; the Cvent listing captured the same day prints maximum 420 and theater 380. The record uses 420 and carries a capacity question.
- **Melia Function Room 1+2.** The Cvent listing prints maximum capacity 80. A Northstar search snippet (the page itself returned HTTP 403 and was not captured) printed 128 sqm and auditorium 150 for "Function room I + II". The uncaptured snippet is not used; the Cvent figure stands.
- **Lotte Charlotte Room.** The hotel page prints "from 60 to 150 guests"; the Cvent seat chart prints Charlotte maximum 150 and theater 140. The record uses 150 with a capacity question.
- **Hanoi Hotel capacity.** The page prints "conference and meeting room facilities that can accommodate up to 100 guests" for the facilities as a whole and names no room. The record stores 100 with `venue_claim` and a material capacity question, which is why it is a lead.
- **Toong stations in the navigation.** Toong Trang Thi and Toong 126 Minh Khai appear in the site's station list but their location URLs return HTTP 404; they are not recorded and no capacity is asserted for them.
- **GITEX AI Vietnam 2027 is not recorded.** Public sources disagree: a Wikipedia entry describes the Hanoi edition as 1-2 October 2026, one directory lists "Nov 2027" and another "2026/12", and no organiser page reached here prints a 2027 date. No 2027 row is asserted.
- **Hanoi marathon 2027 is not recorded.** One running directory prints 3 October 2027, while a Hanoi guide published 14 November 2026 states the 2027 dates are not announced. No organiser-dated 2027 race date is asserted.
- **GDG Cloud Hanoi locale.** The chapter page renders past-event dates in Korean ("2026년 10월 31일"); the year, month and day are printed and are read from that form.
- **Cluster assignment.** Clusters are the brief's five practical areas, not a stored field: Toong Embassy prints Xuan Dinh Ward (the Diplomatic Corps area beside West Lake) and is grouped with Tay Ho as the West Lake zone, with its full ward printed in the record; Melia and Hotel de l'Opera print Cua Nam Ward and Hoan Kiem; Lotte prints Cong Vi Ward; Hanoi Hotel prints Giang Vo Ward.

## Secondary-source facts

- The Melia Hanoi, Lotte Hotel Hanoi and InterContinental Hanoi Westlake seat charts come from Cvent listing pages captured on 2026-12-02, because the hotels' own pages print prose capacities only. Each record says so in `source_title` and carries a room-level capacity question.

## What is not asserted

- No 2027 availability, hold, quote, deposit or cancellation term.
- No alcohol permission or licence route for any venue.
- No food-delivery permission for any venue.
- No recording capability anywhere.
- No closed venue: no operator page in the set states a closure, so `venues.closed.json` is empty.
- No dated pupil Tết break: the registry marks the Hanoi span pending (bracketed 15 January-28 February 2027).
- No 2027-2028 Hanoi school table: the registry declares the framework applies to following years on the same printed annual dates, and that is all that is stated.

## Geocoding

Every pin was queried on 2026-12-02 with Nominatim (`nominatim.openstreetmap.org/search`, jsonv2, addressdetails) and, for one address (Hanoi Hotel, D8 Giang Vo), with Photon (`photon.komoot.io/api`), because Nominatim returned no match for it. The full response for each address is saved in `captures/geo/<slug>.json`, and every record coordinate equals a coordinate printed in its own saved response — none is hardcoded or copied from a directory. The query URL used is stored on each record as `evidence.geo`.

- `building` (16 records): the chosen response carries a house number matching the record's address (51 Phan Boi Chau, 44B Ly Thuong Kiet, 29 Trang Tien, 1 Thanh Nien, 54 Lieu Giai, 1 Luong Yen, 241 Xuan Thuy, 5 Duy Tan, 117 Tran Duy Hung) or names the venue (Melia Hà Nội, Pan Pacific Hanoi, Lotte Center Hanoi, Hotel de l'Opera Hanoi, Hanoi Creative City, Novotel Suites).
- `street` (5 records): no house-number field was returned, so the pin is a road segment or a building named without a house number — the 25T2 Hoang Dao Thuy building (Vplace ×2 and Toong Hoang Dao Thuy share one saved response), N01-T4 Hoang Minh Thao (Toong Embassy) and Pham Van Bach (Grand K).
- `area` (3 records): the three InterContinental Hanoi Westlake rooms share the 1A Nghi Tam response, which names the road and ward but returns no house-number and no road field in its address object, so the pin is classified as an area/road match rather than a building match.
- Known limits, stated rather than papered over: the Toong Hoang Dao Thuy page and the two Vplace halls describe the same 25T2 building, so all three share one saved response; Hanoi Hotel is the only Photon pin — the Nominatim query for "Hanoi Hotel D8 Giang Vo" returned an empty array and the saved file `geo/hanoi_hotel.json` now holds the Photon response; `geo/toong_hoang_dao_thuy.json` is a failed Nominatim query (`[]`) and is not used by any record.
