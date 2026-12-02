# Source uncertainty notes — Krakow 2027

Access date: **2026-12-02**.

## Price evidence

- Only three records carry a venue-printed price: Best Western Plus Sala Parkowa (799 PLN/day), ICE Studio S5 (2,500 PLN per 8-hour day) and ICE Sala Kameralna S3 (25,000 PLN/day).
- Many conference listings print a `Szacunkowa cena` (auxiliary estimate). The listing itself says the figure is "pomocniczy" and that the venue sets the final price. These values are recorded in the evidence text as unconfirmed signals and are **not** stored as `cost_local_amount`, converted or scored.
- The Best Western day rate does not state VAT treatment. The ICE price list explicitly states net plus 23% VAT. No figure is adjusted.

## Capacity

- Twenty-five records carry a capacity printed by the cited page. For three records the capacity is a chosen layout of several printed layouts (Qubus D and E use the training layout nearest 50; Wyndham Św. Marka uses the 46-person conference layout). The chosen layout is named in `evidence.observed_facts`.
- Two ICE rooms (Sala Kameralna S3, Studio Hybrydowe S5) print no seat count in the captured price list. Their capacity is recorded as unknown and they stay leads rather than being given an inferred number.
- Grand Hotel's Sala Wiedeńska I + II is recorded at 96 banquet seats; the operator text separately says the two rooms seat "do 100" when combined.

## Transit

- No captured page prints a tram stop for any of the 27 rooms, so transit is unknown on every record. No stop is inferred from an address or a map. This is a real gap for a reader choosing between clusters, and every record asks the venue.

## Alcohol and food

- Polish alcohol licensing is an event-level question. No captured page states that a hired room may serve or sell alcohol, and none names a licence route for a function room. The records therefore assert neither yes nor no.
- Catering is recorded only where the page prints it: ten records. The three Fabryczna rooms are answered from the CKF_13 operator page (`captures/v_fabryczna_site.txt` lines 131 and 133), not from the listing that supplies their room table. Food delivery is unknown everywhere because no page prints a delivery rule.

## Coordinates

- All 27 pins equal a coordinate in a saved Nominatim response. Twenty-six are building-level. Grand Hotel resolved to the Sławkowska pedestrian way (street-level) rather than a building polygon; the pin is labelled street-level, not exact-venue.
- The Zabłocie Cluster Offices address first resolved to a Kryspinów guidepost with an earlier query; that response was discarded and replaced with a Przemysłowa 12, Zabłocie query that returned Factory Park. The discarded body remains as `captures/geo/clusterzab.json`; the adopted body is `captures/geo/clusterzab__try1.json`.

## Photos

- Eight page-served images are recorded. None has alt text or a filename that names the room or a building view, so every image is `view_kind: unclassified`. The bundle makes no claim about what the image shows.

## Calendar

- School breaks come from the `PL:malopolska` registry rows exactly: 15–28 February, 25–30 March, 26 June–31 August and 23–31 December 2027. The `PL:mazowieckie` winter row is a different voivodeship and is not used.
- Digital Dragons 2027 is organiser-dated (23–25 May 2027) but the captured page prints the 2026 venue separately and no 2027 venue, so the 2027 venue is unknown.
- KotlinConf, GeeCON, Update Conference and Devoxx Poland print both 2027 dates and a venue. KotlinConf's only headcount-like text is '2,000+ developers.' in its partnership block, which is a reach statement rather than a stated attendance figure.
- Update Conference Krakow 2027 (2–3 June 2027) is organiser-dated and prints Fabryczna 13 (CKF_13) as its venue; that places it at one of the shortlisted Grzegórzki properties. The page prints no attendance figure.
- The CKF_13 operator page also prints MCE Central & Eastern Europe 2027 for 14–16 February 2027. That date is venue-announced, not organiser-dated, so it is not in the organiser-dated event set; it is named in the reader-facing gaps instead.

## Closed venue

- Hala Forum's closure is supported by a 19 May 2025 news report quoting the operator's final-weekend announcement and by the operator's own archive page. The building now hosts a different venue (Forum Fun & Food); no capture states that it can be hired privately, so it stays closed for this purpose.
