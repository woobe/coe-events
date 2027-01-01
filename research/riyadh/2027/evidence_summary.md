# Riyadh 2027 research — evidence summary (riyadh-sa)

Accessed 2026-12-30. Calendar 2027 only. No date is recommended. Saudi weekend is Friday–Saturday; workweek is Sunday–Thursday.

## Declared gaps (read before using the bundle)

1. Accessibility: 21 of 26 rooms print no access value and carry a mandated `accessibility` verification question plus one declared gap each; only 4 NearU rooms print "Disabled access" and Makanat T3653 prints "wheelchair". Accessible-toilet details are unprinted for every room. Count from `venues.raw.json`.
2. Transit: 2 of 26 rooms record a printed transit station with a named source (`venues.raw.json`): Al Faurouz 1 at Hyatt Regency Riyadh Olaya prints "Hind Bint Utbatnearest station" (Location "Hind Bint Utbat") in `captures/hirespace_hyatt_faurouz1.txt`, and Enterprise Hub KAFD prints "Convenient Access to KAFD Metro" in `captures/enterprisehub_event.txt` (no distance, exit or walking time printed; no transit-authority confirmation). `transit_station`, `transit_source` and `transit_evidence` are null for the remaining 24 rooms.
3. Photos: 26 of 26 rooms in `photos.raw.json` are withheld with `empty_state_reason: no_downloaded_room_photo`; 0 operator room photographs were downloaded, with four `view_kinds_needed` per room.
4. Alcohol and recording: 0 of 26 captures print an alcohol-service or recording/filming policy; both are `unknown` for every room (`venues.raw.json`).
5. Coordinate precision: 23 sourced rooms come from 15 distinct non-empty saved geocoder capture files (each cited file contains the room's latitude/longitude; two rooms sharing one capture counts once), and 3 rooms are unsourced with null latitude/longitude (`Royal1` and `Royal2` at Novotel Riyadh Al Anoud; `nearu_hamad_xl`). `captures/geo/braira_olaya.json`, `novotel_al_anoud.json` and `radisson_dq.json` are empty (`[]`), recorded as `empty_response` in `captures/geo/geo_manifest.json`; the two Braira rooms cite `captures/geo/hyatt_regency_olaya.json` (nearest named Olaya Street landmark, neighborhood precision), Radisson Blu DQ cites `captures/geo/courtyard_dq.json` (DQ district precision), and the two Novotel rooms have null pins with the listing address unconfirmed by any geocoder. Most sourced pins are district, neighborhood or landmark precision rather than exact building matches; each row records `coordinate_precision` and the geocoder's `display_name` as the address (`venues.raw.json`, `captures/geo/geo_manifest.json`).
6. Capacity shortfalls: 6 rooms carry a capacity shortfall question (25–40 seats): 4 NearU "Extra Large" rooms print 25 seats, Enterprise Hub KAFD prints "Up to 40 People", and The Executive Centre KAFD prints "28 Seats" — all below the 50-person brief. Royal2 at Novotel Riyadh Al Anoud prints "Capacity 45" (5 below 50, `capacity_basis: venue_claim`, near-target with no capacity question), making 7 rooms in `venues.raw.json` with `capacity_comfortable` below 50. `kafd_exhibition` prints 600 Theatre / 800 Standing, oversized for 50. `hyatt_faurouz1` prints 100 Classroom with no 50-person layout. These remain in `venues.raw.json` as leads with explicit `capacity_note` and verification questions; no 50-person capacity is inferred from a generic range.
7. Pricing gaps: 22 rooms print an explicit SAR figure and 2 (Attnd Royal1/Royal2) print "4,500 / day" with no currency symbol (SAR inferred from Saudi context and flagged for confirmation); 2 Marriott Diplomatic Quarter rooms print no price (`cost_local_amount: null`, `cost_basis: unknown`). Hire Space guide prices are indicative and no capture confirms 2027 availability or a final all-in quote. 22 of 26 rooms carry a `final_quote` verification question (`venues.raw.json`, `venues.shortlist.json`).
8. Operational window: 11 rooms have `screen_status: unknown`, 4 have `wifi_status: unknown` (Royal1, Royal2, Courtyard Meeting room, Al Consul 1), and 2 rooms (Enterprise Hub KAFD and Sard Cultural Center) have `event_window_status: unknown` (hourly/list prices printed, no clock hours); The Executive Centre KAFD prints Sunday–Thursday 08:30–18:00 and is `allows_to_6`. 17 rooms carry `availability_unconfirmed` (`venues.shortlist.json`).
9. Required event sources: `captures_src/miragather_root.html`, `miragather_side.html`, `miragather_ai.html` (all HTTP 200) are JS shells with no Riyadh 2027 organiser-dated event in extracted text. `captures_src/aitinkerers_all_cities.txt` line 369 prints "Riyadh"; `captures_src/riyadh_aitinkerers.txt` prints 2026 demos and no 2027 dated meetup. `captures_src/luma_decentralized_past.txt` prints "2027" only as a filter label. No event was asserted from these sources.
10. Failed event captures (not evidence): `globalaisummit.org/en/Pages/About.aspx`, `globalaisummit.org/en/default.aspx` and `sdaia.gov.sa/.../EventsDetails.aspx?EventID=123` returned curl code 0 / 0 bytes; `humancapabilityinitiative.org/en` returned HTTP 403 (2,914 bytes); `details.sa/.../saudi-media-forum-2027` returned HTTP 429 / 0 bytes. All are logged in `fetchlog_all.json` and `source_uncertainty_notes.md`.
11. Holiday coverage gaps: registry edition `school_holidays-b10b4b74.json` (sha256 `b10b4b747a74bf65d3a604a73afcf29a5e06499f3071ee82a61c962936b150cb`) has 4 `SA` public_holiday rows (all `rule_derived`) and 5 `SA:riyadh` school_holiday rows (all `dated_table` start milestones with no printed end date), plus 9 `SA` and 14 `SA:riyadh` coverage rows (23 total; `SA`: 5 `printed_none`, 4 `rule_derived`; `SA:riyadh`: 7 `pending`, 2 `printed_none`, 5 `dated_table`) and 0 substitute_workday rows; the coverage ledger confirms 160 scopes / 868 rows at `ledger_revision 2`. Rows are copied verbatim into `holiday_2027.json` and `calendar_conflicts.json`.

## Venues

`venues.raw.json` holds 26 rooms across 4 clusters: Al Olaya 7, KAFD 6, Diplomatic Quarter 7, Al Malaz / King Saud University area 6. `venues.closed.json` is empty (0 confirmed closed venues in captured evidence).

Canonical `~/.hermes/skills/plan-event/scripts/score_venues.py` generated `venues.shortlist.json` (md5 `9a8cc04f0c93d866d052b6ec01b6a716`, exit 0): eligible 0, shortlist_ready 1, lead 25. The sole `shortlist_ready` room is Sard Cultural Center (Makanat T3653, score 0.6718); by cluster: Al Olaya 0 shortlist_ready / 7 lead, KAFD 0 / 6, Diplomatic Quarter 0 / 7, Al Malaz / KSU 1 / 5. Every other room is a `lead` because it carries a material `accessibility` question (no access value printed) or a `capacity` shortfall question. This mirrors the approved Barcelona (24/24 leads) and Nagoya (28/28 leads) precedent.

Canonical `validate_schema.py` exit codes and row counts (true results):
- `venue` on `venues.raw.json`: exit 0, 26 rows (`validation_venue.txt`).
- `community` on `communities.raw.json`: exit 0, 10 rows (`validation_community.txt`).
- `calendar_conflict` on `calendar_conflicts.json`: exit 0, 9 rows (`validation_calendar_conflict.txt`).

Pricing uses `captures_src/fx_sar_erapi.json`: 1 SAR = 0.266667 USD at `Wed, 30 Dec 2026 00:02:32 +0000`; 22 rooms print an explicit SAR figure, 2 more (Attnd Royal1/Royal2) print "4,500 / day" with no currency symbol (SAR inferred), 2 print none, and 1 exceeds the USD 5,000 soft budget. See `fx_evidence_2026-12-30.md`.

Coordinate provenance: 15 distinct non-empty saved geocoder capture files sourcing 23 rooms, plus 3 unsourced rooms (`Royal1` and `Royal2` at Novotel Riyadh Al Anoud, `nearu_hamad_xl`). Addresses are taken from the saved geocoder responses, not listing text (except the two unsourced Novotel rooms, whose listing address is flagged as geocoder-unconfirmed).

## Communities

`communities.raw.json` holds 10 Riyadh groups, each with a real group/contact URL and its own saved capture: Cycls Community / Sabtiah, sa/acc (Saudi Acceleration), Riyadh AI Network (RAIN), AI Tinkerers Riyadh, LFDT Riyadh, Riyadh - OffChain Community, Web3 Alliance of Saudi Arabia, Riyadh Data Community, Saudi Startup: Idea to IPO, Saudi Startup Majlis. All 10 have contact routes (10 with contact routes, 0 generic roots or placeholders).

## 2027 events

`events_2027.json` holds 12 rows: 4 included organiser-dated 2027 events with printed venue (or explicit venue-not-printed note) and capture, and 8 declared exclusions with reasons (1 duplicate LEAP listing, 1 LEAP East similar-events line without venue/city, 1 Saudi Media Forum release without dates, 1 past undated Luma event, and 4 online LFDT January 2027 sessions without a Riyadh venue).
- Included: LEAP 2027 (12–15 April 2027, Riyadh Exhibition & Convention Centre, Malham; `captures/event_leap2027_info.html`); Fourth Global AI Summit (7–9 September 2027, Riyadh, venue not printed; `captures/event_arabnews_gain.html`); Accounting & Business Expo Saudi Arabia 2027 (2–3 November 2027, Riyadh Front; `captures/event_terrapinn_ksa.html`); Saudi Makes Future 2027 (14–16 November 2027, Riyadh International Convention & Exhibition Center; `captures/event_saudimakesfuture.html`).
- Excluded: Eye of Riyadh LEAP 2027 duplicate listing (adds printed 10:00–18:00 GMT+3 window); LEAP East 2027 similar-events line (no printed venue/city/organiser); Saudi Media Forum 2027 SPA release (no printed dates, details.sa 429); Luma "Unlocking Web3 Gaming" past event (no printed date); 4 LFDT Riyadh January 2027 online network sessions (no in-person Riyadh venue printed in `captures/comm_lfdt_riyadh.html`).

## Holiday interaction

`holiday_2027.json` and `calendar_conflicts.json` use registry edition `school_holidays-b10b4b74.json` (sha256 `b10b4b747a74bf65d3a604a73afcf29a5e06499f3071ee82a61c962936b150cb`) verbatim: 4 `SA` public_holiday rows (all `rule_derived`) and 5 `SA:riyadh` school_holiday rows (all `dated_table`), 23 coverage rows, 0 substitute_workday rows. Candidate-weekday (Sunday–Thursday) spans printed in `holiday_2027.json`:
- SA-PUB-01 Founding Day: Mon 2027-02-22 (1 weekday).
- SA-PUB-02 Eid al-Fitr holiday: Thu 2027-03-04 through Sat 2027-03-13 (6 candidate weekdays, 4 Friday/Saturday weekend days).
- SA-PUB-03 Eid al-Adha holiday: Tue 2027-05-11 through Fri 2027-05-21 (8 candidate weekdays, 3 Friday/Saturday weekend days).
- SA-PUB-04 Saudi National Day: Thu 2027-09-23 (1 weekday).
- SA-RIY-SCH-01 to 04 school-break start milestones fall on Fridays 2027-01-08, 2027-02-19, 2027-02-26, 2027-05-07 (weekend days); SA-RIY-SCH-05 falls on Thu 2027-06-24 (1 weekday, last day of classes). School breaks have no printed end date in the registry; continuation is covered by pending coverage grades, so no additional school-break days are asserted.

## Sources

- All HTTP captures and extracted text: `captures/`, `captures_src/`, `captures/geo/`, indexed by sha256, HTTP status, byte count and UTC fetch time in `fetchlog_all.json` (123 fetch entries).
- Holiday registry: `~/.hermes/skills/plan-event/references/school_holidays.json` and `references/editions/school_holidays-b10b4b74.json`; coverage ledger `references/holiday-coverage-ledger.json` (unmodified).
- Canonical scripts: `~/.hermes/skills/plan-event/scripts/validate_schema.py` and `score_venues.py` (unchanged copies in bundle root).
- Bundle files: `city_input.json`, `venues.raw.json`, `venues.shortlist.json`, `venues.closed.json`, `communities.raw.json`, `events_2027.json`, `calendar_conflicts.json`, `holiday_2027.json`, `photos.raw.json`, `reviewed-inputs.json`, `fx_evidence_2026-12-30.md`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`, `validation_venue.txt`, `validation_community.txt`, `validation_calendar_conflict.txt`, `score_venues.log`.
- Field-shape reference only: `dubai-ae` record in `references/cities.json` (not edited; `riyadh-sa` onboarding is a later card).
