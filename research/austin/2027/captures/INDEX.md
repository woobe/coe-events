# Capture index — Austin 2027 research run (accessed 2026-12-02)

Every page cited in `venues.raw.json`, `venues.closed.json`, `calendar_conflicts.json` and `communities.raw.json` is saved here, plus the US Census geocoder response behind each coordinate. Fetches used Python `urllib` with a desktop browser user agent and saved the HTML plus a text extraction (`*.txt`); the Alamo Drafthouse page is the rendered DOM saved with the Playwright headless Chromium because its content is JavaScript-only. PDFs are the operator's own downloads with `pypdf` text extractions beside them (`*.pdf.txt`). Zero-byte, 503 and 404 bodies from refused lanes were removed before the index was written; the refused lanes are named in `source_uncertainty_notes.md`.

## Coordinates

`geo/` holds 21 US Census Geocoder responses (`*_census.json`) plus `summary.tsv` with the query, matched address string and interpolated latitude/longitude for each address. Fifteen distinct responses back the 22 scored rooms (the three Central Library rooms share one, the two Bullock rooms share one, the four MACC rooms share one and the two AARC rooms share one). The other six back no scored room: `convention_500`, `vuka_bouldin_411` and `vuka_north_5540` are the closed venues retained without pins, and `soc_1603`, `speakeasy_412` and `springdale_979` are the refused or dropped lanes.

## Every capture

- `aarc_rental` — HTTP 200 — https://www.austintexas.gov/aarc/asian-american-resource-center-rentals-and-reservations
- `aitinkerers_all` — HTTP 200 — https://aitinkerers.org/all_cities
- `aitinkerers_austin` — HTTP 200 — https://austin.aitinkerers.org/
- `alamo_rental_js` — HTTP 200 — https://drafthouse.com/austin/venue-rental
- `aloft_events` — HTTP 200 — https://www.marriott.com/en-us/hotels/ausal-aloft-austin-at-the-domain/events/
- `archer_venues` — HTTP 200 — https://archerhotel.com/austin/venues
- `bullock_rates.pdf` — HTTP 200 — https://pricing-sheets.s3.amazonaws.com/8167220b-8e5c-df11-849b-0014c258f21e/b6279cf0d6f47932f510f99c1b8b9d327ae427af/235406fc-32cf-41dc-a2c1-897491135edb
- `bullock_rentals` — HTTP 200 — https://www.thestoryoftexas.com/venue-rentals/
- `carver_rental` — HTTP 200 — https://www.austintexas.gov/carver/carver-rental-spaces
- `cathedral_private` — HTTP 200 — https://thecathedralatx.com/pages/private-events
- `com_aia_contact` — HTTP 200 — https://texasaialliance.org/home-austin-ai-alliance/austin-ai-alliance-contact/
- `com_aia_home` — HTTP 200 — https://austin-ai.org/
- `com_aidev_event` — HTTP 200 — https://stationaustin.org/event/austin-ai-developers-group-meetup
- `com_asn` — HTTP 200 — https://www.meetup.com/atx-startup-network/
- `com_atc` — HTTP 200 — https://www.austintechnologycouncil.org/events/
- `com_atxdao` — HTTP 200 — https://www.atxdao.com/events
- `com_bitcoin` — HTTP 200 — https://www.meetup.com/bitcoin-park-austin/
- `com_cf` — HTTP 200 — https://capitalfactory.com/events
- `com_data` — HTTP 200 — https://www.meetup.com/austin-data-meetup/
- `com_deep` — HTTP 200 — https://www.meetup.com/austin-deep-learning/
- `com_forum` — HTTP 200 — https://www.austinforum.org/events
- `com_pydata` — HTTP 200 — https://www.meetup.com/pydata-austin/
- `commune_events` — HTTP 200 — https://www.thecommuneatx.com/events
- `cong800_info` — HTTP 200 — https://800congressevents.com/info-specs/
- `conv_center` — HTTP 200 — https://www.austinconventioncenter.com/
- `distribution_hall` — HTTP 200 — https://www.distributionhall.com/
- `dwell_waller` — HTTP 200 — https://www.dwellcoworking.com/event-space-rental-austin-tx/event-spaces/waller-house-event-space
- `ev_acl` — HTTP 200 — https://www.aclfestival.com/ (2026 edition printed; no 2027 date)
- `ev_aff` — HTTP 200 — https://austinfilmfestival.com/
- `ev_atxtv` — HTTP 200 — https://atxfestival.com/
- `ev_f1` — HTTP 200 — https://circuitoftheamericas.com/event/f1/
- `ev_fantastic` — HTTP 200 — https://fantasticfest.com/ (2026 edition headed "Fantastic Fest 2026"; no 2027 date)
- `ev_sxsw` — HTTP 200 — https://sxsw.com/
- `ev_sxswedu` — HTTP 200 — https://sxswedu.com/
- `lib_rental` — HTTP 200 — https://library.austintexas.gov/rental
- `longcenter_rollins` — HTTP 200 — https://thelongcenter.org/rollins-studio-theatre/
- `luma_deai` — HTTP 200 — https://luma.com/decentralized_ai_events?period=past
- `macc_rentals` — HTTP 200 — https://www.austintexas.gov/macc/rentals
- `mira_ai` — HTTP 200 — https://miragather.com/ai
- `mira_home` — HTTP 200 — https://miragather.com/
- `mira_side` — HTTP 200 — https://miragather.com/?tab=side
- `rollins_specs.pdf` — HTTP 200 — https://thelongcenter.org/wp-content/uploads/2026/08/Rollins-Theatre-2026-Tech-Specs.pdf
- `thinkery_details` — HTTP 200 — https://thinkeryaustin.org/rental-details/
- `vuka_home` — HTTP 200 — https://vuka.co/

## Geo responses

`geo/` contains: aarc_8401_census.json, alamo_1120_census.json, aloft_11601_census.json, archer_3121_census.json, bullock_1800_census.json, carver_1165_census.json, cathedral_2403_census.json, central_library_710_census.json, commune_101_census.json, congress_800_census.json, convention_500_census.json, distribution_1500_census.json, dwell_1200_census.json, longcenter_701_census.json, macc_600river_census.json, soc_1603_census.json, speakeasy_412_census.json, springdale_979_census.json, thinkery_1830_census.json, vuka_bouldin_411_census.json, vuka_north_5540_census.json.
