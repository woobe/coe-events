# Source uncertainty notes — Athens 2027 (accessed 2026-12-01)

This file records what the evidence cannot settle, and why. It is not a list of findings; it is the boundary of the claims.

## 1. Pricing: the whole set is quote-only

No captured Athens operator publishes a room-day or half-day price for a 50-person room. That is not an assumption — it is the result of reading every operator's own hire page and, where one exists, its PDF rate sheet. The consequence is structural:

- all 23 records carry `estimated_cost_usd: null` and `cost_basis: unknown`;
- the scorer gives every record the deterministic 0.5 budget factor for a null cost, so **budget is not differentiating any venue in this package**;
- the package cannot answer "does Athens fit USD 5,000?" — it can only say that no operator printed a number to test it against.

The three published bases are recorded as text, not converted:

- Athens Meeting Rooms homepage title: "Book Your Space from 20€/hr" — a *floor* across a portfolio of rooms from 8 to 120 people, not the Agora Lounge rate.
- ViOS meeting rooms: "από 20€ ανά ώρα (προ ΦΠΑ 24%)" Downtown and "από 25€ ανά ώρα" Marousi, with a four-hour billing cap — meeting rooms of 3-12 people, not the event halls.
- Athens Capital Business Center: "Ενοικίαση χωρών meeting – € + ΦΠΑ / την ώρα" — an hourly basis with the amount withheld.

A reviewer should treat every "price" sentence in the summary as **basis only**. No USD conversion is claimed anywhere in this bundle, and no FX source was fetched because there was nothing to convert.

## 2. Hire windows: four sourced, nineteen unknown

The 09:00-21:00 brief is answered in writing by exactly one operator (Athens Meeting Rooms, "Monday-Sunday 08:00 - 24:00"). Piraeus Business Center prints Monday-Friday 09:00-17:00, which supports the 8-hour fallback but not the 21:00 preference. This is Loco prints a 16:00 weekday close. The other 19 records print nothing, so `event_window_status` is `unknown` and a soft `event_window` question is attached.

This means the package cannot currently say whether any museum, foundation, hotel or Technopolis room can host a 12-hour day. That is the second-largest gap after price.

## 3. Transit: three sourced, twenty explicitly unknown

The rule applied: a station is named only where the operator's own page prints it. Two operators do — Athens Meeting Rooms ("Neaby Metro Stations: Panepistimiou - 6 minutes / Monastiraki - 8 minutes") and ViOS Downtown ("5 minutes away from the Panepistimio or Omonia stop").

The uncomfortable cases are recorded as unknown rather than inferred:

- **Technopolis (Pireos 100)** is a short walk from Kerameikos metro, but the page prints no station. Unknown.
- **Cycladic Museum (Neofytou Douka 4)** sits between Syntagma and Evangelismos, but neither the hire page nor the brochure names a station. Unknown.
- **MEROPION (Dionysiou Areopagitou 45)** is on the Acropolis Museum pedestrian street, but the page prints no station. Unknown.
- **Piraeus Business Center (Ag. Dimitriou 41)** is near Piraeus metro/port, but the page prints only "easy reach of the center of Piraeus". Unknown.

## 4. Alcohol and food delivery: unknown across the board

No captured page publishes an alcohol rule for a rented room. The Cycladic brochure names an exclusive caterer but not a drinks permission; the hotel pages print banquet contacts but no licence terms. Rather than convert "they have a bar" into "alcohol is allowed", all 23 are `unknown` and the evidence summary says so. The Greek licensing authority route (which licence, who holds it, what it costs) was **not** captured in this run and is a declared gap for the store-build card.

Food delivery is equally unprinted. Only co-working and conference operators list catering as an option; none says whether a courier delivery is permitted.

## 5. Capacity is operator-claimed, and the basis varies

Every capacity is `capacity_basis: venue_claim` because every figure comes from the operator's own page or PDF. The layouts differ:

- Cycladic prints theatre / school / cabaret per room; the Auditorium is 120 theatre but 59 school.
- Impact Hub prints "90-120 chairs / 150 persons" for the Open Space and "100+ chairs / persons" for the Hub Deck.
- Technopolis prints "120 pax seating capacity / 50 pax seating capacity with tables" for INNOVATHENS — the 50 is with tables, which is the honest fit for a seated day.
- MEROPION prints boardroom 90, U-shape 50, classroom 120, cabaret/classroom with desks 50.
- Golden Age prints a Greek table header order (Theater, School, U-Shape, Round Table, Cabaret, Cocktail); the record reads the Theatre column.

A 50-person event in a 120-150 seat room is not the same product as 50 in a 50-seat room; the capacity-fit weight does not know that distinction. That is why the summary lists both the band and the layout basis.

## 6. Coordinates: two tiers, and one wrong first match

Photon was used after Nominatim returned HTTP 403 for every query. The first English query for the Marousi address ("Patmou 14, Marousi 15123") matched a village called Doliani, about 200 km away. That response was replaced by a Greek street query (`Πάτμου 14, 151 23, Δήμος Αμαρουσίου`) returning the Patmou street centroid in Marousi, which is the pin used and is labelled `street_centroid`.

Piraeus also resolves to a street centroid. The other 20 records across 12 addresses resolve to address or venue points. None is a building entrance or door pin. A reviewer should not read the coordinates as "the room is here" — they are "the street address is here".

## 7. Communities: client-rendered event lists

Eight of the eleven saved community pages show no dated event row in the saved HTML: the five Meetup pages (Athens AI/ML, AI Community, Open Coffee, Web3 Greece, Bitcoin & Blockchain), AI Tinkerers, Startup Grind and Mindstone. The HTML contains the group header and member count, but the rows are rendered client-side and are absent from the captures. The three pages that do print dated rows are Luma (Athens Python Meetup, 2 December 2026), GDG Athens (DevFest, 12 December 2026) and SuiHub (server-rendered December 2026). That is why no group is graded active even where the group is obviously live.

The three exceptions are dated but fall after the access date:

- Athens Python Meetup: 2026-12-02, 19:00, City Unity College amphitheatre — 1 day after access.
- GDG Athens: DevFest 2026 on 2026-12-12 at egg – enter grow, Moschato — 11 days after access.
- SuiHub Athens: 22 dated events across December 2026 (2, 4, 7, 10 December and later) at Agiou Markou 22 — all after access.

The schema rule is explicit (only dates on or before `accessed_on` count), so all three are `intermittent` with a question naming the date. A future run with a later access date would grade them active on the same evidence.

## 8. Calendar: what was not asserted

- **Athens Authentic Marathon 2027** — widely reported as 13-14 November 2027 (aggregators, and a "tentatively set" framing). The race organiser's page (`athensauthenticmarathon.gr`) was fetched and printed no 2027 date in the capture, so **no row is asserted**. This is the city's largest logistics event and its absence is a declared gap, not an oversight.
- **Panathēnea 2027** — the organiser page prints "26-28 MAY 2027" and "SEE YOU IN ATHENS" but no venue. It is recorded as `major_other` with a logistics question because the venue footprint is unknown.
- **EACL 2027** — the organiser page prints Athens and the dates but no building.
- **WordCamp Athens** (December 2026), **Release Athens** (summer 2027) and any Web3 conference in Athens 2027 — no organiser page with a 2027 date was captured, so none is recorded.

## 9. Registry scope limits

The GR rows are statutory public holidays under άρθρο 60 ν. 4808/2021 and cover 2027-01-01..2028-01-07. The GR:attica rows are the Attica school calendar under π.δ. 79/2017 read with the 2026/27 operation circular; they attest 2026-09-01..2027-06-21 and the summer 2027-06-22..2027-08-31. The 2027/28 school year is an audited `unpublished` unknown.

Consequences for a reader: the first week of January 2027 is a school holiday week (break runs to 7 January) even though only 1 and 6 January are public holidays; the Easter school break (26 April – 7 May) overlaps the 1 May Saturday and the 3 May Easter Monday; September-December 2027 school closures are unknown, so no claim is made about them.
