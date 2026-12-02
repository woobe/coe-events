# Source uncertainty notes — Toronto 2027

Access date for every source: **2026-12-02**.

## Conflicts and what was chosen

1. **TorontoAI member count.** `toronto-ai.org` prints "Join 5,000+ members already building, learning, and connecting"; `meetup.com/torontoai` prints "7,029 members". Both are recorded in `communities.raw.json`; `member_size_public` is 7,029 because it is the only exact figure. The conflict is a verification question, not a resolved fact.
2. **GDG Toronto dates.** The chapter page renders dates in a Chinese locale (`2026年12月8日`, `2026年11月15日`). The record treats them as 2026-12-08 and 2026-11-15 and says so in `uncertainty_notes`. If the locale is not a straight YYYY年MM月DD日 rendering, the dates are wrong.
3. **TacoTaco postcode.** The Tagvenue listing prints "319 Augusta Avenue, Toronto, ON M5T 1N9". Nominatim returned the same street address with postcode M5T 2M2. The record keeps the operator's M5T 1N9; the coordinate is street-level and the postcode disagreement is recorded here.
4. **St. Lawrence Hall capacity.** Only the Great Hall prints a capacity (250 theatre-style / 200 seated). The Third Floor Package record uses 200 because the package includes the Great Hall; the East Room and Room C print prices but no capacity and are therefore leads with `capacity` questions.
5. **Theatre Passe Muraille Backspace capacity.** The room page text prints "maximum seating capacity of 40-45 (retractable seating)", while a footer block on the same page prints "185" next to "Mainspace Theatre". The record uses 45 and a capacity question; 185 is the Mainspace figure, not the Backspace.
6. **Tagvenue tax wording.** Tagvenue room pages print "All prices include sales tax" while Toronto.ca price tables are silent. No figure is tax-adjusted; a final_quote question covers HST.
7. **Room vs venue names.** Several Tagvenue listings carry a venue-level brand that differs from the room name (for example "Block By Allied" in the alt text of The Social 460 image, and "Location A" for Bellwoods). The record name follows the room page title and the address follows the listing.
8. **Evidence age.** The only explicit age stamps in the used set are "Pricing updated by venue 4 months ago" (The Social 460) and two review stamps, "Submitted 5 months ago" (OEB) and "Submitted 2 months ago" (Address). Most listings print no price-review date, so the age of their figures is unknown beyond the access date.

## Unknowns that are declared, not resolved

- 2027 availability, holds and quotes: none published by any operator in the set.
- Food delivery: no captured page prints a delivery rule; all 24 records are `unknown`.
- Recording: no captured page prints a recording or streaming package or confirms suitability for recording; all 24 records are `unknown`. Bellwoods prints "Camera and photography equipment available on site", "Video equipment" and "Equipment for video or phone conferencing", and Legends prints that "photography/video, podcast recording, livestreaming ... can be arranged separately" — add-ons, not a package, so neither is recorded as recording-ready.
- Transit: One King West prints King Subway Station and Startuptive prints "2 minutes walk from St Patrick Subway" and "Streetcar access". The Great Hall prints a streetcar stop "right outside our doors" without a name. The other 21 records are explicit unknowns and no stop is inferred from an address.
- Access: 16 records print an access fact and 8 print none. Bellwoods states the unit has "a few steps" and is not accessible; Legends marks wheelchair access, ground level and lift "Unavailable". The four St. Lawrence Hall rooms, Metro Hall Room 309, the two Theatre Passe Muraille rooms and The Great Hall Conversation Room print no step-free, lift or entrance statement.
- Alcohol: eight records print a venue licence or bar, three print a BYO route free of charge with corkage marked unavailable (Legends, Address and Startuptive; Startuptive adds "Please submit a permit prior to the event if you're serving alcohol"), three print an explicit no, ten print nothing. The Ontario route (AGCO Special Occasion Permit or a licensed caterer) is recorded as the general route; no page names the licence holder or says an outside hirer may serve alcohol under the venue's licence.
- Insurance: no captured venue page prints a public-liability figure for these rooms.

## Lanes that produced no record

- Toronto Public Library (WAF 202), MaRS (403), Artscape (protocol error), socialinnovation.org (reset), 2nd Floor Events, Berkeley Church, The Burroughes, Propeller, Scadding Court (reset), Vector Institute (403), HackerNest and Toronto DAO (no response).
- Blockchain Futurist Conference 2027: the organiser site still shows 2026, so the 2027 dates are unknown and no date is asserted.
- Collision Toronto 2027: third-party pages describe the Canadian event as replaced by Web Summit Vancouver from 2025; no organiser page prints a 2027 Toronto edition.
