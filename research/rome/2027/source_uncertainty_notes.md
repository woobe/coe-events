# Source uncertainty notes — Rome 2027

What is uncertain in this bundle, why, and what would settle it. Nothing here upgrades an unknown to a fact.

## Capacity

- **Palazzo Panisperna** capacities are operator claims in three configurations (platea 120/60/40, banchi 60/40/18, ferro di cavallo 60/32/18). The recorded `capacity_comfortable` is the platea maximum; the banchi and U-shaped capacities are lower and printed.
- **Diadema Sala Andromeda** prints "50/65 persone" (50 writing tablets, up to 65 theatre). Recorded as 50 seated, the conservative reading.
- **Cattolica** sells "sale polifunzionali da 20 a 330 persone" without naming which room a 50-person booking receives; the record carries 330 as a venue claim and a `room_assignment` question. It is a lead in substance even though the scorer keeps it shortlist-ready.
- **Sapienza Aula Multimediale** has a printed tariff and no printed capacity; recorded with 0/unknown and a material capacity question, which is why it is a lead.

## Price and VAT

- Every Italian figure in this bundle is printed either "+ IVA" (Diadema, Panisperna) or without a VAT statement (Santa Rita prints "+ IVA"; Sapienza prints "al netto di I.V.A."). The recorded local amount is exactly the printed figure; **no VAT is added or removed**.
- No venue issued a written quote. Every price is a published rate, so every priced record also carries a `final_quote` question.
- Sapienza's tariff has a **15% surcharge for "giorni festivi o notturno"** and a separate service schedule (fire assistance, cleaning, recording) in Allegato B; the 1,000 EUR figure is the room only.

## Hours

- Only Sala Santa Rita and the two Diadema spaces publish a clock window, and Diadema's is **reception** hours on weekdays, not a hire block. The other 23 records print no hire hours at all, so `event_window_status` is `unknown` for them by design, not by omission.
- Where a page prints building opening hours (WeGil "dalle 10 alle 19"), those are recorded as `opening_hours` with a note but **not** converted into an event window.

## Transit

- Five room records at three venues name a stop on their own page (Diadema's two rooms, Acquario Romano's two rooms, Cattolica). For the other 21, the address is known but the stop is not, and no walking time is inferred. Google/ATAC journey planners were not used.

## Coordinates

- The geocoder is **Photon (Komoot)**; every query and response is saved under `captures/geo/`.
- Six of the 17 queries returned a street or POI match without a house number. Via Panisperna 207 matched **San Lorenzo in Panisperna** on the adjacent block (Via Cesare Balbo) — the pin is the street block, not the palazzo door. Piazza Manfredo Fanti 47 matched a café on the piazza; Via Palermo 41 matched a gallery at the same address.
- Building tier is claimed only where the response carries the street plus the house number **and** a named building/POI at that address (MAXXI, Palazzo delle Esposizioni, WeGil, Frentani, Sapienza Salaria).

## Community counts and dates

- Meetup member counts move daily: Rome AI ML & CV printed 502 and 504 across two captures on the same day; Blockchain Roma printed 1,039 and 1,043; OpenSearch printed 91 and 92. The record carries the count read on the fetched page and the discrepancy is visible in the captures.
- Two Rome PyData pages exist. `pydata-rome` (285 members, last event 2025-01-21) is **not** the active chapter; `pydata-roma-capitale` (387 members, 2026 editions) is recorded. Confusing the two would have marked the Rome chapter dormant incorrectly.
- Rome AI ML & CV's upcoming events are **online network webinars**; the record is graded `intermittent` for that reason, not `active`.
- Startup Grind Rome's December 2026 dinner is **after** the access date (2026-12-12); the dated in-person fact used for the active grade is the September 2026 session.

## Calendar

- Rome Future Week's page prints the week and the theme but no venue list; the festival is "eventi diffusi" so no venue field is asserted.
- The marathon page prints the date and the route profile but **no street-closure map**; the closure question is a verification question, not a finding.
- Festa del Cinema (19-31 October 2027) and Maker Faire Rome 2027 were both visible in search results but their organiser pages returned HTTP 502 and 403; neither is recorded.

## Legal

- The Italian-language rule (legge 482/1999, art. 1) is a statement about the State, not a duty on a private event; the record says so.
- The alcohol and food route is a **temporary SCIA with Roma Capitale SUAP**; the page states the route and the duration limit, never a per-venue permission. Who files it — venue or organiser — is unknown for every room.
