# Shenzhen evidence summary (run A, 2027)

Accessed on 2026-12-13. Calendar window 2027-01-01 to 2027-12-31. No date is recommended.

## Counts (each equals the named file)

- Venue room records: 30 (venues.raw.json)
-   Cluster Longhua: 7
-   Cluster Nanshan/Futian: 20
-   Cluster Qianhai: 3
- Shortlist tiers: 0 eligible, 0 shortlist_ready, 30 lead (venues.shortlist.json)
- venues.shortlist.json md5: c57b957a5b0693ec2e7c88a24a34ab6b
- Schema validator: `validate_schema.py venue research/shenzhen/2027/venues.raw.json` exit code 0, 30 rows validated.
- Communities carried: 3 (communities.raw.json)
- Dated 2027 events carried: 1 (events.json; the same event also stands in calendar_conflicts.json)
- Excluded event candidates: 6; excluded sources: 3 (events.json)
- Gate scripts re-run 2026-12-13: _gates.py exit 0, _venue_gates.py exit 0, _verify_quotes.py exit 0 (7/7 quoted spans verbatim; NOTEs: 2 transit .source fallbacks, city_input light shape, calendar_conflict kind_relevance on the untouched record).
- Coordinate provenance: 25 sourced, 5 unsourced, of 30 (reviewed-inputs.json venue_coordinates)
- Photos: 27 kept across 30 venues; 3 rooms without a room-named image (photos.raw.json)
- Public holiday rows copied verbatim from the registry: 8 (holiday_2027.json public)
- Substitute workdays copied verbatim: 5 (holiday_2027.json substitute_workdays)
- Shenzhen/Guangdong school rows in the registry: 0 (declared gap GAP-1)
- FX: CNY 6.6956 per USD, time_last_update_utc Sun, 13 Dec 2026 00:02:32 +0000 (fx_evidence_2026-12-13.md)

## Price handling

Every captured venue price is printed as a 'from' (起) reference price with no stated hire
unit. Per the normalization contract a range-start price is not a published rate, so no record
carries a scored cost (cost_basis unknown, cost_rate_unit unknown, estimated_cost_usd null).
The printed figure, currency CNY, the FX rate, its date and the converted USD are kept under
evidence.price on each record that prints one.

## Accessibility handling

No captured Shenzhen page prints step-free access, wheelchair access, loading access or a
foreign-guest registration rule. Every room record carries access_status 'unknown' plus a
material `accessibility` verification question, and one declared gap (GAP-2) covers the rooms
that print nothing.

## Declared gaps

- **GAP-1** (holiday_school_layer): The approved registry carries exactly two China jurisdiction keys: CN and CN:shanghai. CN is the national public-holiday layer (applies to Shenzhen). CN:shanghai is a school layer whose printed remit is Shanghai municipal primary and secondary schools only. There is no Shenzhen or Guangdong school row, so no 2027 school-break span is asserted for Shenzhen.
- **GAP-2** (accessibility): No captured Shenzhen venue page prints step-free access, wheelchair access, loading access or a foreign-guest registration rule for any room. Every room record carries an accessibility verification question and access_status 'unknown'.
- **GAP-3** (price_unit): Every captured venue price is printed as a 'from' (起) reference price with no stated hire unit (hour, day or event). No record carries a scored cost; the printed figure, currency, FX rate, FX date and converted USD are kept under evidence.price.
- **GAP-4** (catering): No captured page prints a catering, food-delivery or alcohol rule for any room. catering_policy, the three decision_checks and recording_suitability are 'unknown'.
- **GAP-5** (coordinate): Two venue pins have no building-level geocoder match: 深圳观澜格兰云天国际酒店 and 深圳深铁铂尔曼酒店. Their saved Photon responses matched a differently-named property (深圳澔悦格兰云天国际酒店 / 深圳北 station), so latitude/longitude are null and the coordinate is marked unsourced.
- **GAP-6** (event_source_shell): Three mandated event sources are client-side shells or challenges and print zero dated events: miragather.com (and /?tab=side, /ai), aitinkerers.org/all_cities (Cloudflare challenge), and luma.com/decentralized_ai_events?period=past (month grid, no past events listed). Captured and declared. (Run-A text-extract verdict; the continuation mined the captures' embedded __NEXT_DATA__ — see events.json: miragather home/side print the 2026 muShenzhen edition and /ai prints the 2026 DevFest edition; no mandated source prints a 2027 Shenzhen-dated event. The all_cities challenge and the empty luma past grid stand as declared.)
