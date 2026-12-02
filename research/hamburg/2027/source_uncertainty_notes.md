# Source uncertainty notes — Hamburg 2027

Access date: **2026-12-02**. What is weak in this bundle, stated plainly.

## Coordinates

- All 30 pins equal a point in the saved Nominatim response under `captures/geo/`. Twenty-three are building-level (the response names the venue or its building), seven are address-level.
- The seven address-level pins:
  - ElbFaire (three rooms) — the first response for Shanghaiallee 12 is the Ökumenisches Forum at the same number, not a venue polygon. The pin marks the address, not the ElbFaire door.
  - SiH (two rooms) — the first response for Mexikoring 15 is a tenant at 11-15; the pin marks the address range, not the entrance described in the arrival text.
  - Kunstklinik (two rooms) — the first response for Martinistraße 44a is the apartment building at that number; the pin marks the address.
- The HWK response names the Gewerbehaus at Holstenwall 12, the HSBA response names Campus 75, the Maritimes response names the museum, the MKG response names the museum, the Altonaer response names the museum, the Zinnschmelze response names the arts centre, the Zeise response names the cinema, the W3 response is the house at Nernstweg 34, and the Hotel Hafen and Dialoghaus responses name the hotel and museum respectively.
- No lookup failed; no pin is unsourced.
- Address text is the operator's printed address in every record except the Altonaer Museum, whose own pages print only "three minutes from Altonaer Bahnhof"; its "Museumstraße 23" comes from the Nominatim display name, not from the operator page.

## Capacity

- Twenty-eight capacities are operator-printed headcounts. Two are unknown: Dialoghaus Raum FLEET (the page prints 82 m² and no headcount) and MKG Vestibül (the page prints 200 m² plus a 75 m² gallery and no headcount). Both are leads.
- Four printed capacities sit at 40 to 49 (HSBA Großer Raum 40, Maritimes Klassenzimmer 40, SiH Raum 11 48, SiH Raum 12 40); they clear the scorer's 40-person floor but not the 50-person brief.
- Ten records print a capacity of 100 or more and are oversized for 50; the deck and hotel halls are usable only with a partial layout that the operator has not described.

## Price

- Seventeen printed figures, thirteen unknown. Four are printed gross including VAT (HWK). Nine are printed net with VAT added (HSBA four, W3, Zinnschmelze two, SiH two). Two are printed VAT-inclusive (Kunstklinik two: "inkl. der gesetzlich gültigen MwSt."); two state no VAT treatment (MKG two). The per-record `opening_hours` string states which basis applies.
- Hotel Hafen Hamburg prints per-person packages (63 and 76 EUR) and states room hire is extra; treating the package as a room price would understate the cost, so the room cost is unknown.
- Zeise's 240 EUR figure is a screening price for up to 20 people, not a 50-person day rate; it is context only.
- No figure is multiplied. There is no hourly-rate record in this set.

## Event window

- Only the Maritimes Museum Klassenzimmer prints clock hours (08:00-18:00). Every other record is window-unknown; the Kunstklinik day rate is capped at 12 hours but the page prints no start or end clock time, so it is not treated as a 09:00-21:00 interval.

## Food and alcohol

- Catering is answered on twenty records and unknown on ten.
- Food delivery is unknown on all thirty: no captured page prints a delivery rule.
- Alcohol is unknown on all thirty: no captured page states that a hired room may serve or sell alcohol, and a hotel bar or restaurant licence is not evidence for a function room.

## Transit

- Every record names a station, stop or printed walk time. Four records name only a bus stop or a walk time from the Hauptbahnhof (Kunstklinik twice, Dialoghaus twice). No stop is inferred from an address.

## Communities

- Member counts are the access-date figures printed on the page; they move.
- Five records are graded active on a dated in-person edition. Where the visible event line omits the year, the year is taken from the ISO datetime in the saved markup (for example `2026-11-26T18:15:00`), not inferred from the month and weekday.
- Two records are dormant because their latest dated edition is more than 12 months old; a 2027 revival would change the grade.

## Events

- Four 2027 events have an organiser page that prints both the dates and a venue. The OCP EMEA Summit 2027 page prints 6-8 April 2027 and "Hamburg, Germany" but names no venue, so it is not a record. d3con 2027 prints 16-17 March 2027 and Hamburg but no venue on the captured page.
- No 2027 Hamburg row was found on the four named event platforms; the Mira payload held 252 events with zero Hamburg, the Luma past payload held 8 events with zero Hamburg.

## Platform lanes

- miragather.com, its side tab and its AI tab were captured. The side tab served the same payload as the main page (different bytes, same 252-event data); the AI tab's page props held 550 side and 70 main events (620 rows), including one Hamburg side event dated 2026-12-04 and no 2027 Hamburg row.
- aitinkerers.org/all_cities lists Hamburg as a city; the Hamburg chapter page was captured and lists past editions only.
- luma.com/decentralized_ai_events?period=past renders client-side, so the calendar's own API response was saved as `luma_past_api.json` alongside the page body.
