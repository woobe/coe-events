## Declared gaps (read first)

- Photos: all 30 room records in `photos.raw.json` are withheld (`no_downloaded_room_photo`), with four `view_kinds_needed` (exterior, room_wide, screen_wall, access_route); no operator room photo was downloaded.
- Event sources: `miragather.com`, `miragather.com/?tab=side`, `miragather.com/ai` are Cloudflare 403 blocks (`captures/miragather_*.html`); `aitinkerers.org/all_cities` loaded (HTTP 200, 489 KB; `captures/aitinkerers_all_cities.html`) and prints "Cities (287)" with no Riga or Latvia entry ("Riga" 0, "Latvia" 0). The 403 pages and the 287-city list are not counted as evidence of a Riga event.
- Owner calendar: `captures/luma_decentralized_past.html` prints two 2027 organiser-dated events outside Riga (2027-02-27 Lisboa, 2027-03-13 Boston); both are in `events_2027.json` as `excluded_other_city`. Dated 2027 Riga events: 0 (`events_2027.json`).
- Pricing: 3 rooms print no price (`venues.raw.json`: Bolero, Islande A+B+C, Elefant 1), `cost_basis: unknown`, no USD estimate. Printed figures are recorded by their exact unit, never converted into an hourly rate.
- Accessibility: 12 rooms print an access value (including hotel-level phrases recorded with their scope), 18 rooms print none and carry a material `accessibility` question in `venues.raw.json` (`venues.shortlist.json` lead-tier).
- Transit: named station printed for 3 rooms (Avalon Room and Roof Conference Room: `Riga Central Railway Station`; MR-01: `"Riga Train Station, 167 m (3 min walk)"` and `"Station Rīga Pasažieru, 186 m (3 min walk)"` in `captures/venue_spaces_novira.html`); the other 27 rooms have `transit: unknown` with `transit_quote` in `venues.raw.json` and a `location` question.
- Opening hours: `event_window_status unknown` for 20 rooms, `allows_to_5` for 7 (MR-01 added from printed Mon–Fri 8h30–17h hours), `allows_to_6` for 3 (Joker Large Hall returned to unknown after removal of the fabricated evening clock range) (`venues.raw.json`, `venues.shortlist.json`).
- Coordinate provenance: 30 sourced rooms backed by 19 distinct saved geocoder responses in `captures/geo/`; 0 unsourced (`venues.raw.json`, `reviewed-inputs.json`).
- Closed/unverified: 3 held-out venue records in `venues.closed.json` — Albert Hotel prints "Permanently Closed" (`captures/venue_closed_albert_wanderlog.html`, `permanently_closed`), Great Guild prints "Temporarily closed" and "Closed for reconstruction until 2026." (`captures/venue_closed_ridzene_meetriga.html`, `temporarily_closed`), Radisson Blu Ridzene has only a 60-byte JS/ad-blocker capture with no usable evidence (`unverified_historical`).
- No date is recommended anywhere in this bundle.

# Evidence summary — Riga 2027 (riga-lv)

## 1. What was produced

- Active rooms: 30 (`venues.raw.json`), in four clusters: Vecrīga 7, Centrs 10, Skanste 7, Ķīpsala / Pārdaugava 6 (`venues.raw.json` `evidence.cluster`).
- Canonical shortlist (`venues.shortlist.json`, md5 `ff6d85cef3a87555ed2dc841648e170b`): 0 eligible, 1 shortlist_ready, 29 lead (`score_venues.py`, `--event-date 2026-12-30 --event-duration-hours 8 --target-attendance 50 --budget-usd 5000`).
- Closed / unverified venues held out of scoring: 3 (`venues.closed.json`).
- Communities with real group/contact URLs and captures: 8 (`communities.raw.json`; the Meetup "Group not found" record was removed and the `/techhubriga/` capture is correctly labelled Startup House Riga (Meetup)).
- Dated 2027 events: 0 included for Riga; 2 organiser-dated owner-calendar events outside Riga recorded with exclusion reasons (`events_2027.json`).
- Holiday-conflict rows: 20 (`calendar_conflicts.json`), 15 verbatim `LV` public_holiday rows plus 5 verbatim `LV:riga` school_holiday rows (`holiday_2027.json`, edition `school_holidays-00fa3b37.json`).
- Photo records: 30 withheld (`photos.raw.json`, `reviewed-inputs.json` `photos.records`).
- Canonical validator results: `venue venues.raw.json` exit 0 (30 rows), `community communities.raw.json` exit 0 (8 rows), `calendar_conflict calendar_conflicts.json` exit 0 (20 rows).

## 2. Split by cluster

- Vecrīga — 7 rooms, 0 shortlist_ready, 7 lead (`venues.raw.json`, `venues.shortlist.json`): Amaryllis Hall, Lily Hall, Library (NEIBURGS Hotel); Georgs Hall, Kampenhauzens Hall (Konventa Sēta Hotel); Avalon Room, Roof Conference Room (AVALON HOTEL & Conferences). All 7 priced.
- Centrs — 10 rooms, 0 shortlist_ready, 10 lead (`venues.raw.json`, `venues.shortlist.json`): Gravity, Aurora, Glory (Monika Centrum Hotels); Living Room (Zuzeum Art Museum); Main Conference Room (Balcia Residence); MR-01 (Spaces RIGA, Novira Plaza); Meeting & Conference Room (Stabu Sēta Residence); Large Hall, Small Hall (Joker klubs); Conference Hall (Bella Riga Hotel). All 10 priced. Joker klubs and Bella Riga geocode to Pētersala, Centra apkaime (right bank, not Ķīpsala) and are labelled honestly in `venues.raw.json` `evidence.district`.
- Skanste — 7 rooms, 1 shortlist_ready, 6 lead (`venues.raw.json`, `venues.shortlist.json`): A, B, A+B, D (Skanstes City Conference Centre); RASA, SARMA (Elemental Conference Centre); Meeting Room (Workland Verde). All 7 priced. `Avalon Room` (Vecrīga) is the sole `shortlist_ready` room.
- Ķīpsala / Pārdaugava — 6 rooms, 0 shortlist_ready, 6 lead (`venues.raw.json`, `venues.shortlist.json`): Ballroom ABC (Park Inn by Radisson Riga Valdemara), Hartmaņa muiža Hall Complex, Conference Room (Bolero Shopping), A+B+C Conference Hall (Riga Islande Hotel), Daugava Ballroom (Radisson Blu Daugava Hotel), Elefant 1 Conference Room (Rixwell Elefant Hotel). 3 priced, 3 unpriced. District labels follow saved geocoder responses: Āgenskalns, Pleskodāle and Klīversala are Pārdaugava left-bank subdistricts, not Ķīpsala island.

## 3. Pricing

FX basis: ECB daily reference XML dated 2026-12-29, EUR 1 = USD 1.0662 (`captures_src/fx_ecb_latest.xml`, `reviewed-inputs.json` `local_requirements.fx_basis`). Printed EUR amounts and USD conversions are stored per room in `venues.raw.json` (`cost_local_amount`, `cost_rate_unit`, `estimated_cost_usd`, `evidence.fx_rate`).

- 27 of 30 rooms carry a printed price; 3 carry `cost_basis: unknown` (`venues.raw.json`).
- Printed units in `venues.raw.json`: hour 11, day 13 (including Stabu Sēta "8h - €120"), package 2, event 1 (Workland Verde "€500 / Minimum spend"), unknown 3.
- Hourly printed figures: NEIBURGS Amaryllis and Lily EUR 160/hour = USD 170.59; Library EUR 150/hour = USD 159.93; Monika Gravity EUR 50/hour = USD 53.31, Aurora EUR 60/hour = USD 63.97, Glory EUR 70/hour = USD 74.63; Zuzeum Living Room EUR 250/hour = USD 266.55; Spaces MR-01 EUR 123/hour = USD 131.14 (`captures/venue_neiburgs.html`, `captures/venue_monika_*.html`, `captures/venue_zuzeum.html`, `captures/venue_workin_riga.html`, `venues.raw.json`).
- Joker klubs Large Hall prints "Price EUR/hour 50.00" (USD 53.31), "Price DAY 200.00 EUR" and "Price EVENING 1300.00 EUR" (no clock hours printed); Small Hall prints "Price EUR/hour 25.00" (USD 26.66) and "Price DAY 70.00" (`captures/venue_jokerklubs.html`, `venues.raw.json`). The evening and day figures are not restated as hourly rates.
- Hartmaņa muiža prints approximate room/territory hire "20 eiro" per hour (USD 21.32), rooms plus territory "30 eiro stundā" (USD 31.99), and kitchen "50 eiro" (`captures/venue_ballites.html`, `venues.raw.json`). The `cost_local_amount: 30` figure is the combined rooms + territory rate, disclosed in `evidence.inference` and `evidence.extra_facts`; all are approximate third-party listing prices.
- Full-day / 8-hour printed figures: Avalon Room EUR 230/day (USD 245.23), Roof Conference Room EUR 395/day (USD 421.15), Balcia EUR 550 for 8 hours (USD 586.41), Stabu Sēta EUR 120 for 8 hours (USD 127.94), Bella Riga EUR 180 for 8 hours (USD 191.92), Skanstes City A EUR 420/day + VAT (USD 447.80), B EUR 280/day + VAT (USD 298.54), A+B EUR 680/day + VAT (USD 725.02), D EUR 260/day + VAT (USD 277.21), Elemental RASA EUR 350 for 8h + VAT (USD 373.17), SARMA EUR 150 for 8h + VAT (USD 159.93), Park Inn Ballroom ABC EUR 850/day (USD 906.27), Radisson Blu Daugava Ballroom EUR 1000/day (USD 1066.20) (`captures/*.html`, `venues.raw.json`).
- Per-person full-day packages (not hourly rates): Konventa Sēta Georgs and Kampenhauzens EUR 59 per person for 20–100 people (USD 62.91 per person, printed full-day hall rental, technical equipment, coffee breaks and lunch/buffet) (`captures/venue_konventa_ddr.html`, `venues.raw.json`). Total for 50 attendees is not asserted.
- Workland Verde prints "€500 / Minimum spend" (USD 533.10) recorded under `cost_rate_unit: event` with a `booking_terms` question; it is not an hourly room rate (`captures/venue_hirespace_workland.html`, `venues.raw.json`).
- Unpriced: Bolero Conference Room, Islande A+B+C, Elefant 1 (`venues.raw.json`; `cost_basis: unknown`, `estimated_cost_usd: null`).

## 4. Coordinates

- Coordinate provenance: 19 distinct saved geocoder responses in `captures/geo/` back all 30 sourced rooms; 0 unsourced (`reviewed-inputs.json` `declared_gaps.coordinate_provenance`, `venues.raw.json`).
- Every room `address` and `latitude`/`longitude` pair is copied from its saved Nominatim response (`evidence.geo`, `evidence.geo_capture` in `venues.raw.json`); listing-text housenumbers were not used.
- Three historical/closed records in `venues.closed.json` carry `latitude: null`, `longitude: null` and `address: unknown (no saved geocoder response)`.

## 5. Declared gaps (above Sources)

Same nine gaps listed at the top of this file, sourced from `reviewed-inputs.json` `declared_gaps` and enumerated in `source_uncertainty_notes.md`. Each room's specific open questions are in `venues.raw.json` `verification_questions` and `verification_question_kinds`.

## 6. Holidays

- Registry edition: `references/editions/school_holidays-00fa3b37.json`, sha256 `00fa3b376a4588ce617e5688c55a0a30611cec834578c4633dccf4630658bf71`, confirmed via `holiday-coverage-ledger.json` `registry_edition`; ledger 155 scopes / 796 rows, `ledger_revision` 2 (`holiday_2027.json`, `reviewed-inputs.json` `holiday_registry`).
- `LV`: 16 public_holiday rows + 27 coverage rows (16 attested + 11 unknown `printed_none`). `LV:riga`: 5 school_holiday rows + 10 coverage rows (5 + 5). Total 37 coverage rows (`holiday_2027.json`). All rows copied verbatim; no other city's breaks or interaction notes appear.
- `calendar_conflicts.json` carries 20 `major_other` logistics rows derived verbatim from 15 `LV` 2027-dated public-holiday rows and the 5 `LV:riga` school_holiday rows; 9 of the 16 `LV` public holidays fall on candidate weekdays Monday–Friday (`calendar_conflicts.json` `evidence.candidate_weekday`): 2027-01-01 Friday Jaungada diena; 2027-03-26 Friday Lielā piektdiena; 2027-03-29 Monday Otrās Lieldienas; 2027-05-04 Tuesday Latvijas Republikas Neatkarības atjaunošanas diena; 2027-06-23 Wednesday Līgo diena; 2027-06-24 Thursday Jāņu diena (vasaras saulgrieži); 2027-11-18 Thursday Proklamēšanas diena; 2027-12-24 Friday Ziemassvētki; 2027-12-31 Friday Vecgada diena. No date recommendation is made.
- `LV:riga` school breaks from `holiday_2027.json` (verbatim spans; all 5 also included in `calendar_conflicts.json` as `major_other` / `other` / `none` and summarised in `holiday_2027.json` `interaction_notes`): Ziemas brīvdienas 2026./2027. 2026-12-21..2027-01-01; Pavasara brīvdienas 2027. 2027-03-08..2027-03-12; Vasaras brīvdienas 2027. 2027-06-01..2027-08-31; Rudens brīvdienas 2027. 2027-10-18..2027-10-22; Ziemas brīvdienas 2027./2028. 2027-12-20..2027-12-31.

## 7. Sources

- Required event-source checks: `https://miragather.com/`, `https://miragather.com/?tab=side`, `https://miragather.com/ai` (403, `captures/miragather_*.html`); `https://aitinkerers.org/all_cities` (HTTP 200, 489 KB, "Cities (287)", no Riga/Latvia entry, `captures/aitinkerers_all_cities.html`); `https://luma.com/decentralized_ai_events?period=past` (saved `captures/luma_decentralized_past.html`).
- FX: `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml` saved `captures_src/fx_ecb_latest.xml` (2026-12-29, EUR 1 = USD 1.0662).
- Registry: `~/.hermes/skills/plan-event/references/school_holidays.json` / `references/editions/school_holidays-00fa3b37.json` and `references/holiday-coverage-ledger.json`; no registry edits.
- Venue and community capture list with exact URLs, fetch dates and checks: `fetchlog_all.json`, `captures/`, `captures_src/`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`, `fx_evidence_2026-12-29.md`.
