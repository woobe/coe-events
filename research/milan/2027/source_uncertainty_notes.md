# Source uncertainty notes — Milan 2027 (accessed 2026-12-01)

## 1. What is directly supported

- Capacity: printed on the venue's own page for 19 of 20 records (14 as a seated figure, 5 as the operator's maximum layout). The one exception is Zumbini 6, whose page prints "auditorium di oltre 200 mq" with no seat count and is recorded as 0/unknown with a capacity question. Hotel Genius carries a reading conflict worth noting above the line: 50 mq with 30 platea vs 40 cocktail/cena.
- Price: printed on the venue's own page for 9 records (FAST ×3, Diadema, Tertulliano, Genius, Stella33, Zumbini, ICS). The other 11 carry no cost figure, and one of those (Palazzo Affari) prints a rate that could not be extracted from the captured PDF.
- Address: printed on the citing page or on a contact page of the same operator for every record.
- Transit: a metro, tram or bus stop is quoted from an operator page for 17 of 20 records (FAST ×3 share one contact page, Palazzo Affari and Impact Hub use their contact pages, Lattuada uses the venue's own "Come arrivare" block). Three records — Spazio Tertulliano, ICS Symbiosis, Villa Simonetta — print no stop on any page of their own and record transit as unknown.
- Coordinates: each pair comes from a saved Nominatim response; the query string is in `evidence.geo`. All 20 records have a numeric pair.

## 2. What is inferred rather than printed

- **Capacity basis on five records is `venue_claim`**, not `seated`: Hotel Genius (layout-dependent), Factory Plus Arena, Factory Plus Joule, Avanzi, Impact Hub. These are the operator's maxima, not tested seating for a 50-person talk layout.
- **"Oversize" is a judgement, not a fact.** Where a room seats 150-497, the record says so and the scorer penalises capacity fit; no record claims a room cannot be dressed for 50.
- **Alcohol** is unknown on all 20 records. No Italian venue page in this set publishes a permission for a rented room. The question is framed as an event-licence question in every record, and no record treats a hotel bar or a restaurant-pub as permission.
- **Food delivery** is unknown on all 20 records — not one page addresses it.
- **In-house catering** is claimed on 9 records, only where the operator advertises its own food service (FAST Aula A / Morandi / Maggiore, Campo Teatrale, Genius, Stella33, Zumbini 6, Avanzi, Palazzo Affari). The other 11 are unknown, never "not allowed".

## 3. Conflicting or weak sources

- **Palazzo Affari**: the only price evidence is a signed internal disposition dated 4 September 2025, not a live booking page. Its room and equipment text extracts cleanly; its amount glyphs do not, so the whole-day figure is unrecorded and the record carries `cost_unknown` plus a `final_quote` question.
- **SMAU Milano 2027**: the organiser's home page prints "SMAU Milano 3-4 Novembre 2027"; the Regione Lombardia 2027 international-fair calendar (`captures/regione_fiere_internazionali_2027.pdf`, Allegato A row 70) lists SMAU on 02/11/2027-03/11/2027. Two official sources disagree by one day, so no calendar row is written.
- **AI WEEK 2027**: the organiser's site prints "May 25-26, 2027" at Fiera Milano Rho; the same Regione Lombardia calendar lists AI WEEK at Rho on 18/05/2027-19/05/2027 (row 42). The organiser date is the one carried in `calendar_conflicts.json`; the regional entry is recorded as a conflict, not adopted.
- **Stella33 capacity**: the centre page advertises "un'arena eventi fino a 40 posti"/"Arena eventi da 55 posti" in different places, while the room page says "audience fino a 40 persone". The record uses the room page's 40 and asks about the 55.
- **Talent Garden Calabiana prices** circulate in search snippets (€1,500/day Green House, €5,500/day HUB) but every page that printed them is now a 404. They are excluded.
- **Copernico Isola** prices circulate on aggregators (Sala 102 at €1,220/day) but the operator domain is parked. Excluded.

## 4. Freshness and staleness

- Every capture in this package is dated 2026-12-01. No record is stale at the access date.
- The evidence will be more than 30 days old by any 2027 event date; the scorer's freshness term therefore decays to zero for real scheduling, which is expected and is why every record keeps an availability question.
- The Palazzo Affari disposition is 15 months old at access; its currency for 2027 is an explicit question.

## 5. Coverage limits that are not effort failures

- **No 2027 availability is confirmed anywhere.** Nothing here is a hold or a booking.
- **The 09:00-21:00 preferred window is published by only three records**: Tertulliano (09:00-23:30), Campo Teatrale (10:00-24:00, so from 10:00), Hotel Genius (08:30-24:00 package). Diadema closes at 18:00, ICS at 18:00, and the rest publish no hours at all.
- **Community sizes are Meetup membership, not attendance.** The two most recent attendance figures that are public (PyData Milano 42 and 39; Python Milano 43 and 51) are the only real crowd-size evidence in the set.
- **Community contact routes are the Meetup group page only.** Each of the 11 records carries `contact_info` pointing at its own group page with the label "Meetup group page (contact the organisers)" — no email address or phone number is stored, per the schema's anti-fabrication rule.
- **Transit is unknown for three rooms and that is a material gap, not a soft one.** The scorer tiers Spazio Tertulliano, ICS Symbiosis and Villa Simonetta as leads because `location` is a material question kind. Their capacity, price and AV evidence is otherwise as strong as the shortlist-ready rooms.
- **Web3 is thin on Meetup.** The Milan Web3 audience is event-led (Milano Blockchain Week, 20-22 May 2027), not meetup-led; the only active Meetup Web3 group found has 14 members.
