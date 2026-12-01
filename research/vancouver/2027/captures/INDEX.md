# Capture index — Vancouver 2027 deep research run (accessed 2026-12-01)

Every page cited in `venues.raw.json`, `calendar_conflicts.json`, `communities.raw.json`, `reviewed-inputs.json` and `venues.closed.json` is saved here, plus the FX sources, the Photon geocoder responses behind each coordinate, and the record of hosts that refused or returned nothing. Fetches used `curl -L` with a desktop browser user agent. Files are UTF-8 HTML unless noted; `*.txt` is a text extraction.

## FX and legal claims

- `fx_boc_2026-12-01_range.xml` -> https://www.bankofcanada.ca/valet/observations/FXUSDCAD/xml?start_date=2026-11-24&end_date=2026-12-01 (Bank of Canada Valet date range; 2026-11-30 = 1.4275 is the conversion basis)
- `fx_boc_2026-12-01.xml` -> https://www.bankofcanada.ca/valet/observations/FXUSDCAD/xml?recent=1 (Bank of Canada Valet, most recent observation (2026-11-30))
- `fx_ecb_2026-12-01.xml` -> https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml (ECB reference rates dated 2026-12-01 (USD 1.0907, CAD 1.5550 per EUR) — cross-check only)
- `claim_lcrb_special_event.html` -> https://www2.gov.bc.ca/gov/content/employment-business/business/liquor-regulation-licensing/liquor-licence-permits/apply-for-liquor-licence-permit/apply-for-liquor-special-event-permit/prepare-and-apply-for-a-special-event-permit (BC LCRB Special Event Permit route, fees and hours)
- `claim_vch_temp_events.html` -> https://www.vch.ca/en/service/temporary-events-and-markets-permits (VCH temporary events and markets permits)
- `claim_vch_food.html` -> https://www.vch.ca/en/service/food-premises (VCH food premises page — HTTP 404 at access, kept as a failed lookup)

## Coordinates

- `geo/` holds 14 Photon (Komoot) responses and `geo/summary.json` with query, URL, hit count, matched label, house number, street and coordinates for each.
- Nominatim was not used; Photon was the geocoder. Several responses name a co-located business at the printed address; that is declared in `source_uncertainty_notes.md` and the gap list.

## Venue pages cited by records

- `dunbar_rooms.html` -> https://www.dunbarcentre.org/facilities-services/facility-rentals/ (Dunbar Community Centre room table, rates, equipment and booking rules)
- `kits_rooms.html` -> https://kitscc.com/facilities/room-rentals/ (Kitsilano Community Centre room table, rates, AV and rental restrictions)
- `cc_hillcrest.html` -> https://hillcrestcommunitycentre.com/our-facilities/room-rentals/ (Hillcrest Community Centre room table, food and alcohol rules, after-hours staffing)
- `cc_kerrisdale_rooms.html` -> https://kerrisdalecc.com/facilities-rentals/room-rentals/ (Kerrisdale room table, food and liquor answers, closing times and staff fees)
- `cc_mtpleasant_rooms.html` -> https://mountpleasantcc.ca/room-rentals/ (Mount Pleasant room cards, prices, equipment, alcohol and catering rules)
- `cc_westend_rooms.html` -> https://westendcc.ca/room-rentals/west-end-community-centre/ (West End Community Centre room cards, capacity, price, food and liquor rules)
- `cc_westend_coal.html` -> https://westendcc.ca/room-rentals/coal-harbour-community-centre-room-rentals/ (Coal Harbour Community Centre room cards, 12 am rental ceiling, insurance and permit route)
- `beaumont_pricing.html` -> https://thebeaumontstudios.com/venue-pricing/ (Beaumont 2026 rates, capacity tiers, staffing and fees, floor-plan annotations)
- `cdm_rentals.html` -> https://thecdm.ca/space-rentals (CDM space rentals page, links the event brochure)
- `cdm_brochure.pdf` -> https://thecdm.ca/sites/default/files/2026-11/EventBrochure1_2.pdf (CDM Event Spaces Brochure (12 pages, October 2026 version))
- `cdm_brochure.txt` -> https://thecdm.ca/sites/default/files/2026-11/EventBrochure1_2.pdf (Text extraction of cdm_brochure.pdf (pypdf))
- `heritage_rent.html` -> https://heritagehallvancouver.ca/rent-the-hall-2/ (Heritage Hall rental page — rate grid, caterer and bar rules, access times)
- `heritage_rates.pdf` -> https://heritagehallvancouver.ca/wp-content/uploads/2024/12/Heritage-Hall-Regular-Rates-Sheet-2025.pdf (Heritage Hall 2025 regular rate sheet (PDF))
- `sfu_harbour_centre.html` -> https://www.sfu.ca/mecs/venues/vancouver/harbour-centre.html (SFU Harbour Centre capacities, equipment, Wi-Fi, catering, Waterfront Station)

## Discovery pages and link hops

- `cc_kerrisdale_home.html` -> https://kerrisdalecc.com/ (Kerrisdale Community Centre home page (link discovery))
- `cc_mtpleasant_home.html` -> https://mountpleasantcc.ca/ (Mount Pleasant Community Association home page (link discovery))
- `cc_westend_home.html` -> https://westendcc.ca/ (WECCA home page (link discovery))
- `cc_britannia_home.html` -> https://britanniacentre.org/ (Britannia home page (link discovery))
- `cc_falsecreek_home.html` -> https://falsecreekcc.ca/ (False Creek home page (link discovery))
- `cc_hastings_home.html` -> https://hastingscc.ca/ (Hastings Community Centre home page — no rental links in captured HTML)
- `cc_strathcona_home.html` -> https://strathconacc.ca/ (Strathcona home page (link discovery))
- `cc_sunset_home.html` -> https://mysunset.net/ (Sunset Community Centre home page (link discovery))
- `cc_wpg_home.html` -> https://westpointgrey.org/ (West Point Grey home page (link discovery))
- `roundhouse_rooms.html` -> https://www.roundhouse.ca/facilities-rentals/ (Roundhouse facilities page — rates by quote only)
- `cdm_home.html` -> https://thecdm.ca/ (CDM home page (link discovery))
- `sfu_mecs.html` -> https://www.sfu.ca/mecs.html (SFU MECS home page (link discovery))
- `venue_permanent_home.html` -> https://www.thepermanent.ca/ (The Permanent home page (link discovery))
- `venue_polygon_home.html` -> https://thepolygon.ca/ (Polygon Gallery home page (link discovery))
- `venue_mov_home.html` -> https://museumofvancouver.ca/ (Museum of Vancouver home page (link discovery))
- `comm_luma.html` -> https://luma.com/vancouver (Luma Vancouver events feed — discovery only)

## Community pages

- `comm_ethvan.html` -> https://www.meetup.com/ethvancouver-meetup-group/ (Ethereum Vancouver — members, weekly DCTRL events)
- `comm_btcvancity.html` -> https://www.meetup.com/btc_vancity (BTC VanCity — members and 2026 in-person events)
- `comm_trunorth.html` -> https://www.meetup.com/trunorth-ai-community-vancouver-chapter-meetup/ (TruNorth AI Vancouver — monthly second-Wednesday events at The Butcher & Bullock)
- `comm_vanai_dev.html` -> https://www.meetup.com/vancouver-ai-tech-talk/ (Vancouver AI Developer Group (AI Camp) — 4,016 members, online events)
- `comm_vanai_ml.html` -> https://www.meetup.com/vancouver-ai-machine-learning-and-computer-vision-meetup/ (Vancouver AI/ML/CV Meetup — 560 members, online network events)
- `comm_mlgroup.html` -> https://www.meetup.com/MachineLearning/ (Machine Learning Meetup Group — 1,787 members, online events)
- `comm_vandatascience.html` -> https://www.meetup.com/vandatascience/ (Vancouver Data Science and Big Data Meetup — 3,533 members, online workshops)
- `comm_datacloudai.html` -> https://www.meetup.com/vancouver-data-ai-user-group/ (Vancouver Azure Data & AI User Group — last event 2025-03-04)
- `comm_cognitive.html` -> https://www.meetup.com/cognitive-vancouver/ (Vancouver Cognitive AI & Data Science — last event 2022)
- `comm_bitcoinvan.html` -> https://www.meetup.com/bitcoinvan (Bitcoin Vancouver — 3,691 members, last event July 2022)
- `comm_startupgrind.html` -> https://www.startupgrind.com/vancouver/ (Startup Grind Vancouver chapter page)

## Calendar pages

- `cal_websummit.html` -> https://vancouver.websummit.com/ (Web Summit Vancouver 2027 — 25-28 May, Vancouver Convention Centre)
- `cal_investcanada27.html` -> https://conference.cvca.ca/ (Invest Canada '27 — 1-3 June, Vancouver (no venue printed))
- `cal_aiinnovation.html` -> https://aiinnovationconference.org/ (AIIC 2027 — 1-2 April, UBC Robson Square)
- `cal_fringe.html` -> https://vancouverfringe.com/artist-zone (Vancouver Fringe 2027 — 9-19 September, Granville Island)
- `cal_marathon.html` -> https://bmovanmarathon.ca/info (BMO Vancouver Marathon 2027 — 2 May, expo 30 April-1 May)
- `cal_sunrun.html` -> https://www.vancouversunrun.com/ (Vancouver Sun Run 2027 — 18 April, Burrard and Georgia start, BC Place finish)
- `cal_sunrun_faq.html` -> https://www.vancouversunrun.com/frequently-asked-questions/ (Vancouver Sun Run FAQ — 2027 race date 18 April, 'roads start closing as early as 5 a.m.', road-closure schedule due April 2027; captured 2026-12-01 after the landing page's own FAQ link was found)
- `cal_sunrun_course.html` -> https://www.vancouversunrun.com/10k-sun-run/ (Vancouver Sun Run 10K course page — 2027 race date, 'starting at Burrard and Georgia heading North to Denman street', 'Finish outside the iconic BC Place Stadium')
- `cal_nwhacks.html` -> https://nwhacks.io/ (nwHacks 2027 — 16-17 January, UBC Life Sciences Institute (checked, not recorded as a row))
- `cal_pne.html` -> https://www.pne.ca/ (PNE events page — no 2027 fair dates in captured text)
- `cal_pride.html` -> https://vancouverpride.ca/ (Vancouver Pride — no 2027 date printed)

## Rejected, blocked or dead lanes (not evidence for any record)

- `cc_britannia_rental.html` -> https://britanniacentre.org/room-rental/ (Britannia room rental page — rates withheld)
- `cc_britannia_rentals.html` -> https://britanniacentre.org/room-rentals/ (Britannia room rentals page — rooms listed, rates withheld)
- `cc_falsecreek_rentals.html` -> https://falsecreekcc.ca/facilities-rentals/ (False Creek facilities page — room names, no rate table)
- `cc_strathcona_rentals.html` -> https://strathconacc.ca/about/rentals (Strathcona rates and square footage — no capacity figure)
- `cc_sunset_cc.html` -> https://mysunset.net/facilities-rentals/community-centre/ (Sunset community-centre page — no room rates)
- `cc_sunset_moberly.html` -> https://mysunset.net/facilities-rentals/moberly-arts-cultural-centre/ (Moberly Arts & Cultural Centre page — no room rates)
- `cc_wpg_aberthau.html` -> https://westpointgrey.org/program-facility/aberthau-mansion/ (Aberthau Mansion page — no room table)
- `cc_wpg_jac.html` -> https://westpointgrey.org/program-facility/jericho-arts-centre-jac/ (Jericho Arts Centre page — no room table)
- `sfu_policy_rooms.html` -> https://sfu.ca/mecs/facilities/harbour-centre/meeting-rooms/interactive-lecture-room.html (Older SFU policy-room rate page — HTTP 404 at access)
- `sfu_labatt.html` -> https://sfu.ca/mecs/facilities/harbour-centre/meeting-rooms/labatt-hall.html (Older SFU Labatt Hall page — HTTP 404 at access)
- `sfu_terasen.html` -> https://sfu.ca/mecs/facilities/harbour-centre/meeting-rooms/terasen-cinema.html (Older SFU Terasen Cinema page — HTTP 404 at access)
- `sfu_mclean.html` -> https://sfu.ca/mecs/facilities/harbour-centre/meeting-rooms/mclean-management-studies-lab.html (Older SFU McLean lab page — HTTP 404 at access)
- `sfu_segal.html` -> https://sfu.ca/mecs/facilities/segal-building.html (Older SFU Segal page — HTTP 404 at access)
- `sfu_wosk.html` -> https://sfu.ca/mecs/facilities/morris-j-wosk-centre-for-dialogue.html (Older SFU Wosk page — HTTP 404 at access)
- `sfu_segal_venue.html` -> https://www.sfu.ca/mecs/venues/vancouver/segal-building.html (Segal Building page — no room rates; not recorded)
- `sfu_wosk_venue.html` -> https://www.sfu.ca/mecs/venues/vancouver/morris-j-wosk-centre-for-dialogue.html (Wosk Centre capacities — no rates; not recorded)
- `venue_permanent_rental.html` -> https://www.thepermanent.ca/venue-rental (The Permanent rental page — capacity and inclusions, rates by inquiry)
- `venue_polygon_rentals.html` -> https://thepolygon.ca/gallery/rentals/ (Polygon rentals — 180 seated, bar monopoly and minimum spends)
- `venue_mov_rentals.html` -> https://museumofvancouver.ca/venue-rentals (MOV venue rentals — spaces and caterer note, no capacity or rate)
- `ubc_robsonsquare_home.html` -> https://robsonsquare.ubc.ca/ (UBC Robson Square — JavaScript browser-verification wall)
- `vpl_rentals.html` -> https://www.vpl.ca/rentals (Vancouver Public Library rentals — HTTP 403 to curl)
- `vpl_alice.html` -> https://www.vpl.ca/rentals/alice-mackay-room (VPL Alice MacKay Room — HTTP 403 to curl)
- `vpl_branches.html` -> https://www.vpl.ca/facilities/meeting-rooms/branches (VPL branch meeting rooms — HTTP 403 to curl)
- `cov_coal_harbour.html` -> https://vancouver.ca/parks-recreation-culture/coal-harbour-community-centre-room-rentals.aspx (City of Vancouver Coal Harbour page — Cloudflare 403 to curl)
- `cov_creekside.html` -> https://vancouver.ca/parks-recreation-culture/creekside-room-rentals.aspx (City of Vancouver Creekside page — Cloudflare 403 to curl)
- `cov_hillcrest.html` -> https://vancouver.ca/parks-recreation-culture/hillcrest-centre-room-rentals.aspx (City of Vancouver Hillcrest page — Cloudflare 403 to curl)
- `cov_thunderbird.html` -> https://vancouver.ca/parks-recreation-culture/thunderbird-community-centre-room-rentals.aspx (City of Vancouver Thunderbird page — Cloudflare 403 to curl)
- `cov_coal_harbour_err.txt` -> https://vancouver.ca/parks-recreation-culture/coal-harbour-community-centre-room-rentals.aspx (Headless Chromium crash log (trace/breakpoint trap) for the City of Vancouver lane)
- `comm_aitinkerers.html` -> https://www.aitinkerers.org/p/vancouver (AI Tinkerers Vancouver feed — no chapter venue or cadence; not recorded)
- `comm_vanblockchain.html` -> https://www.meetup.com/vanblockchain (YVR Crypto — Burnaby group; not recorded (cross-city))
- `comm_tezvan.html` -> https://www.meetup.com/tezvan (Tezos Vancouver — 2027 dates, no 2026 past event; not recorded)
- `comm_vanpydata.html` -> https://www.meetup.com/vanpydata/ (PyData Vancouver slug — Group not found)
- `comm_pydata.html` -> https://www.meetup.com/pydatavancouver/ (PyData Vancouver guessed slug — Group not found)
- `comm_vancouverai.html` -> https://www.meetup.com/vancouver-ai-meetup/ (Guessed AI slug — Group not found)
- `comm_vanml.html` -> https://www.meetup.com/vanml/ (Guessed VanML slug — Group not found)
- `comm_blockchain.html` -> https://www.meetup.com/blockchain-vancouver/ (Guessed blockchain slug — Group not found)
- `cal_investcanada.html` -> https://www.investcanada.ca/ (Invest Canada guessed domain — HTTP 403)
- `cal_cvca.html` -> https://www.cvca.ca/invest-canada-2027/ (CVCA guessed path — HTTP 404)

---

Every file in this directory appears above or is the index itself; no capture is listed without a file and no file is unlisted.
