# Source uncertainty notes — Madrid 2027

Access date **2026-12-01**. What is weak, what is inferred, and what a reader should not conclude.

## 1. Method substitutions and failures

- **Geocoder substitution.** Every address lookup against Nominatim returned HTTP 403 ("Access denied") on 2026-12-01, so the run used **Photon (Komoot)** instead. Responses are saved per query under `captures/geo/`. This is a different geocoder with a different index; a building-tier hit means Photon matched the house number, not that a door has been surveyed.
- **One failed address lookup.** `Calle del Hospital 2, 28012 Madrid` returned a node on Calle del Doctor Mata (a music conservatory). No coordinate is claimed for that address; the room it would have supported (Espacio Neutro Sala Gris) is not recorded.
- **EUR-Lex gated.** The food-hygiene regulation page returned HTTP 202 with no body, so `claim_852_2004.html` is a failed fetch and is cited by nothing.
- **Headless render failed.** The La Nave page returned 403 to curl and a 310-byte shell to `chrome-headless-shell`; the venue has no capacity or price in this bundle.

## 2. Field-level conflicts recorded rather than resolved

- **CN Centros de Negocios capacity.** The page's opening sentence and summary table say up to 50 people; its body says "con hasta 45 personas" and "el aforo real del grupo cabe en formación". The record carries 45 and a `capacity` question.
- **AIL Spaces room.** The product page describes a 33-151 m2 space up to 153 people, quotes a 70-person acoustic reference and says the tariff depends on the room selected. The record carries 153 with a `capacity` question; a 50-person booking would probably be quoted a smaller room.
- **Colegio Ágora capacity.** "un aforo de entre 40 o 50 personas" — the record carries the mid-point 45, flagged.
- **Aticco building.** The Madrid event page filters rooms by "Castellana" and "María de Molina" but prints no street address on the room card; the Conference Room is described as joining "La Cantina", which the María de Molina building page photographs. The record uses María de Molina 39 with a `room_assignment` question: this is an inference, not a printed room address.
- **CentroCentro tariff columns.** The Madrid Destino PDF prints four figures per room under "EVENTO" (jornada, media jornada) and "MONTAJE" (jornada, media jornada). The record reads Berlanga as 3,500 EUR event day and 1,200 EUR set-up day; the column reading is stated in the evidence and carries a question.
- **UC3M tariff year.** The prices are the 2026 budget tariffs ("presupuesto ... para el año 2026"), not a 2027 price list. They are recorded as published rates with a final-quote question.
- **South Summit venue.** The organiser page says the 2027 edition is at "una nueva sede en Madrid. La anunciaremos muy pronto"; several third-party listings still say La Nave. The calendar row carries the dates and no venue.
- **Mercedes-Benz Fashion Week Madrid.** IFEMA prints 15-18 March 2027; a fashion-media listing prints 17-22 March. The organiser date is carried and the conflict recorded.

## 3. Inferences, labelled as such

- The Aticco building assignment (above).
- The reading that CN's 45-seat body text overrides its 50-seat summary table.
- The reading that CentroCentro's four-column tariff maps to event day / half day / set-up day / half set-up day.
- Every `view_kind` in `photos.raw.json` is a keyword classification from alt text or filename, never a visual inspection.
- Transit: where a station is not printed, the record says unknown. No station has been inferred from a postcode or a map.

## 4. What these records do not prove

- No record proves 2027 availability, a hold, or a price the venue will honour. Every price is a published rate.
- No record proves an alcohol permission or a food-delivery rule. Alcohol and delivery are unknown on all 24 records by design.
- No record proves that a Saturday hire is possible at the printed weekday tariff; where a weekend surcharge is printed it is quoted, and where it is not, it is a question.
- A community record proves a public page existed on 2026-12-01, not that a group will answer, co-host or promote.

## 5. Registry and holiday limits

- The ES:madrid school scope covers 2027-01-01..2027-06-30 only, so the second half of 2027 is unknown for Madrid school holidays.
- The ES public scope carries nine 2027 rows and no 15 August 2027 row. The registry's own coverage row attests 2027-01-01..2027-12-31, so the omission is a registry gap, not evidence that the day is not a holiday.
- No Madrid civic holiday row exists in the registry, so San Isidro (15 May) and La Almudena (9 November) are not asserted.
