# Riyadh 2027 source uncertainty notes

Access date 2026-12-30. Statuses below are taken from `fetchlog_all.json`; none of these failed or shell pages is counted as evidence for a numeric claim.

## HTTP failures and shells
- `captures/event_gain2027.html` (`https://globalaisummit.org/en/Pages/About.aspx`) — curl code 0, 0 bytes, connection timeout. Not evidence.
- `captures/event_gain2027_home.html` (`https://globalaisummit.org/en/default.aspx`) — curl code 0, 0 bytes, connection timeout. Not evidence.
- `captures/event_sdaia_gain.html` (`https://sdaia.gov.sa/en/MediaCenter/Events/Pages/EventsDetails.aspx?EventID=123`) — curl code 0, 0 bytes, connection timeout. Not evidence.
- `captures/event_hci2027.html` (`https://humancapabilityinitiative.org/en`) — HTTP 403, 2,914 bytes. Blocked page; not evidence.
- `captures/event_details_mediforum.html` (`https://details.sa/ar/archives/events/saudi-media-forum-2027`) — HTTP 429, 0 bytes. Not evidence.
- `captures/comm_rain.html` (`https://riyadhainetwork.org/`) — curl code 0, 0 bytes. Not evidence; Meetup capture used instead.
- `captures_src/miragather_root.html` (`https://miragather.com/`), `miragather_side.html` (`?tab=side`), `miragather_ai.html` (`/ai`) — HTTP 200, 419,445 / 419,893 / 218,287 bytes; JS shells with no Riyadh 2027 organiser-dated event in extracted text.
- `captures_src/aitinkerers_all_cities.html` (`https://aitinkerers.org/all_cities`) — HTTP 200, 59,823 bytes; chapter list prints "Riyadh" on line 369 of extracted text, no 2027 event dates.
- `captures_src/luma_decentralized_past.html` (`https://luma.com/decentralized_ai_events?period=past`) — HTTP 200, 22,490 bytes; "2027" appears as a filter label, not an organiser-dated Riyadh event.

## Claim-specific uncertainties
- Attnd Royal1/Royal2 (`captures/attnd_royal1_77.html`, `attnd_royal2_73.html`) print "4,500 / day" without a currency symbol and "VAT Tax 15%" separately; SAR is inferred from Saudi context and flagged as `final_quote` verification question. The pages also print "SUN - SAT : 9:00 AM - 5:00 PM" verbatim although the Saudi weekend is Friday–Saturday; actual Friday/Saturday operation is unconfirmed. The 24.7102339, 46.6721847 "Hilton Riyadh Olaya" coordinate appears in no saved capture (`captures/geo/novotel_al_anoud.json` = `[]`), so both pins are null and unsourced; the listing address is not geocoder-verified.
- Hire Space `Guide prices` are labelled indicative ("Indicative pricing based on standard rates"); prices are printed as "Venue Hire Per Day", "Venue Hire Hourly", "Minimum spend" or "Delegate packages" and none is a confirmed 2027 all-in quote.
- NearU "from SAR ..." figures are third-party listing starting prices for 25-seat rooms, not confirmed 50-person or 2027 prices; the listing address and geocoder `display_name` differ in some house numbers, so geocoder addresses were used.
- Makanat T3653 (`captures/makanat_listing_T3653.json`) prints "from SAR 300 / hour" and "Send a request. This is not instant. The host replies with the final price."; its hours JSON prints Friday 09:00–17:00 and "available" with empty hours arrays for Monday–Thursday and Sunday, so no daily clock window is asserted for those days.
- `captures/nearu_regus-hamad-tower-cptlrg.html`: Nominatim matched "Al Olaya" in Al Quwayiyah (approx 23.76, 44.75), not Riyadh; coordinate withheld as unsourced (`latitude: null`, `longitude: null`).
- 23 sourced rooms use 15 distinct non-empty saved geocoder capture files (each cited file contains the room's coordinate); exact building coordinates are not asserted where only district/landmark responses exist, and `captures/geo/braira_olaya.json`, `novotel_al_anoud.json`, `radisson_dq.json` are empty (`[]`, `empty_response` in `captures/geo/geo_manifest.json`). `Royal1` and `Royal2` at Novotel Riyadh Al Anoud have null coordinates and listing text not backed by any saved geocoder response; Regus Hamad Tower is also unsourced (`captures/nearu_regus-hamad-tower-cptlrg.html`).
- Event exclusions and missing dates/venues are declared row-by-row in `events_2027.json`; no date is recommended anywhere in the bundle.
