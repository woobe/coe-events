# Capture index — Seattle 2027 deep research run (accessed 2026-12-01)

Every page cited in `venues.raw.json`, `venues.closed.json`, `calendar_conflicts.json`, `communities.raw.json` and `reviewed-inputs.json` is saved here, plus the legal page behind the food route, the US Census geocoder responses behind each coordinate, and the record of hosts that refused or returned nothing. Fetches used `curl -L --compressed` with a desktop browser user agent. Files are UTF-8 HTML unless noted; `*.txt` is a text extraction and `*.pdf` files are the operator's own downloads (with pypdf text extractions in `*.pdf.txt`).

## Coordinates

`geo/` holds 17 US Census Geocoder responses (`*_census.json`) plus `summary.json` with the query, the matched address string and the interpolated latitude/longitude for each address. The 16 bare `*.json` files that are not `_census` are the **failed Photon (Komoot) attempts** — nginx 503 bodies or empty responses — kept as the record of the refused geocoder. Photon then became unreachable altogether (`curl: (7) Failed to connect`) and Nominatim returned HTTP 403, so every pin is an address-range interpolation, not a building pin.

## Every capture

- `abbey_rent.html` — HTTP 200 — https://www.fremontabbey.org/rent/
- `abbey_specs.html` — HTTP 200 — https://www.fremontabbey.org/venues/abbey-specs/
- `ballardhomestead.html` — HTTP 404 — https://www.fremontabbey.org/venues/ballard-homestead/
- `block41.html` — HTTP 200 — https://www.block41.com/
- `cc_ballard.html` — HTTP 200 — https://www.seattle.gov/parks/community-centers/ballard-community-center
- `cc_hiawatha.html` — HTTP 200 — https://www.seattle.gov/parks/community-centers/hiawatha-community-center
- `cc_id.html` — HTTP 404 — https://www.seattle.gov/parks/community-centers/international-district-chinatown-community-center
- `cc_id2.html` — HTTP 404 — https://www.seattle.gov/parks/community-centers/international-district-community-center
- `cc_id3.html` — HTTP 200 — https://www.seattle.gov/parks/community-centers/international-districtchinatown-community-center
- `cc_miller.html` — HTTP 200 — https://www.seattle.gov/parks/community-centers/miller-community-center
- `cc_montlake.html` — HTTP 200 — https://www.seattle.gov/parks/community-centers/montlake-community-center
- `cc_queenanne.html` — HTTP 200 — https://www.seattle.gov/parks/community-centers/queen-anne-community-center
- `cc_yesler.html` — HTTP 200 — https://www.seattle.gov/parks/community-centers/yesler-community-center
- `claim_kc_food.html` — HTTP 200 — https://kingcounty.gov/en/dept/dph/health-safety/food-safety
- `cloudroom.html` — HTTP 200 — https://thecloudroom.com/
- `com_aitinkerers.html` — HTTP 200 — https://seattle.aitinkerers.org/
- `com_aittg.html` — HTTP 200 — https://www.meetup.com/aittg-seattle/
- `com_newtech.html` — HTTP 200 — https://luma.com/mz9vzii6
- `com_pydata.html` — HTTP 200 — https://www.meetup.com/pydata_seattle/
- `com_pydata_site.html` — HTTP 200 — https://seattle.pydata.org/
- `com_seabtc.html` — HTTP 200 — https://www.meetup.com/seabtc/
- `com_sgseattle.html` — HTTP 200 — https://www.meetup.com/startup-grind-seattle/
- `com_shai.html` — HTTP 200 — https://seattleaiclub.com/meetups
- `com_shai_scene.html` — HTTP 200 — https://seattleaiclub.com/scene
- `com_startupfriends.html` — HTTP 200 — https://www.meetup.com/startupfriends/
- `ev_eccc.html` — HTTP 200 — https://www.emeraldcitycomiccon.com/
- `ev_folklife.html` — HTTP 200 — https://seattlecenter.com/events/festivals/northwest-folklife
- `ev_pax.html` — HTTP 200 — https://west.paxsite.com/en-us.html
- `ev_rnr.html` — HTTP 200 — https://www.runrocknroll.com/seattle
- `ev_seafair.html` — HTTP 200 — https://www.seafair.org/
- `ev_siff.html` — HTTP 200 — https://www.siff.net/festival
- `ev_solstice.html` — HTTP 200 — https://fremontsolstice.com/
- `foundry.html` — HTTP 200 — https://www.herbanfeast.com/the-foundry
- `fremontfoundry.html` — HTTP 403 — https://www.fremontfoundry.com/
- `gsc2.html` — HTTP 404 — https://www.historicseattle.org/properties/good-shepherd-center/
- `gsc3.html` — HTTP 404 — https://historicseattle.org/good-shepherd-center/
- `gsc_rentals.html` — HTTP 404 — https://www.historicseattle.org/goodshepherdcenter/rentals
- `hub_rentals.html` — HTTP 404 — https://hfs.uw.edu/Conference-and-Event-Services/Husky-Union-Building/
- `hugohouse_rent.html` — HTTP 403 — https://hugohouse.org/rentals/
- `ih_dom.html` — HTTP  — 
- `impacthub.html` — HTTP 200 — https://impact-hub-seattle.square.site/
- `kcls_bellevue.html` — HTTP 202 — https://kcls.org/locations/bellevue/
- `kcls_rooms.html` — HTTP 202 — https://kcls.org/meeting-rooms/
- `meyden_rooms.html` — HTTP 200 — https://www.meydenbauer.com/meeting-rooms/
- `meydenbauer.html` — HTTP 404 — https://www.meydenbauer.com/rentals/
- `mohai.html` — HTTP 404 — https://mohai.org/rent-your-event/
- `mohai_host.html` — HTTP 200 — https://mohai.org/support/host-an-event/
- `mohai_rentals.html` — HTTP 404 — https://mohai.org/rentals/
- `mohai_venues.html` — HTTP 404 — https://mohai.org/venue-rentals/
- `offjackson.html` — HTTP 200 — https://www.theatreoffjackson.org/rental
- `parks_cc_rentals.html` — HTTP 200 — https://www.seattle.gov/parks/reserve/community-center-rentals
- `parks_fees_page.html` — HTTP 404 — https://www.seattle.gov/parks/about-us/fees-and-charges
- `parks_indoor_brochure.html` — HTTP 200 — https://www.seattle.gov/documents/departments/parksandrecreation/reserve/permits/2024_indoor_brochure.pdf
- `parks_rentals.html` — HTTP 404 — https://www.seattle.gov/parks/find/rentals
- `phinney_rentals.html` — HTTP 200 — https://phinneycenter.org/rentals/
- `pioneercollective.html` — HTTP 200 — https://www.thepioneercollective.com/meeting-rooms
- `sc_rentals.html` — HTTP 200 — https://www.seattlecenter.com/rentals
- `spl_branch_map.html` — HTTP 200 — https://www.spl.org/using-the-library/reservations-and-requests/reserve-a-room/branch-meeting-and-study-rooms/meeting-room-map
- `spl_branch_ms.html` — HTTP 200 — https://www.spl.org/using-the-library/reservations-and-requests/reserve-a-room/branch-meeting-and-study-rooms
- `spl_branch_rooms.html` — HTTP 404 — https://www.spl.org/using-the-library/reservations-and-requests/reserve-a-room/branch-meeting-rooms
- `spl_capacity.html` — HTTP 200 — https://www.spl.org/using-the-library/reservations-and-requests/reserve-a-room/central-library-meeting-rooms/meeting-room-capacity-and-photos
- `spl_caphill.html` — HTTP 200 — https://www.spl.org/hours-and-locations/capitol-hill-branch
- `spl_catering.html` — HTTP 200 — https://www.spl.org/using-the-library/reservations-and-requests/reserve-a-room/central-library-meeting-rooms/catering-information
- `spl_fremont.html` — HTTP 200 — https://www.spl.org/hours-and-locations/fremont-branch
- `spl_meeting.html` — HTTP 404 — https://www.spl.org/using-the-library/meeting-rooms
- `spl_rates.html` — HTTP 200 — https://www.spl.org/using-the-library/reservations-and-requests/reserve-a-room/central-library-meeting-rooms/rates-and-usage
- `spl_reserve.html` — HTTP 200 — https://www.spl.org/using-the-library/reservations-and-requests/reserve-a-room
- `spr_fees_2025_26.html` — HTTP 200 — https://www.seattle.gov/documents/Departments/ParksAndRecreation/Reserve/Permits/2025-2026%20SPR%20Fees%20and%20Charges.pdf
- `spr_fees_2026.html` — HTTP 404 — https://www.seattle.gov/documents/departments/parksandrecreation/aboutus/2026+spr+fees+and+charges+_ada.pdf
- `townhall_forum.html` — HTTP 200 — https://townhallseattle.org/the-wyncote-nw-forum/
- `townhall_location.html` — HTTP 404 — https://townhallseattle.org/plan-your-visit/location-entrances/
- `townhall_mehdi.html` — HTTP 200 — https://townhallseattle.org/the-mehdi-reading-room/
- `townhall_rent.html` — HTTP 200 — https://townhallseattle.org/rent-a-space/
- `townhall_transit.html` — HTTP 200 — https://townhallseattle.org/public-transit/
- `uhc_rentals.html` — HTTP 404 — https://www.universityheights.org/rentals
- `uheights_aud.html` — HTTP 200 — https://uheightscenter.org/the-auditorium
- `velocity.html` — HTTP 404 — https://velocitydancecenter.org/rentals/
- `washingtonhall.html` — HTTP 404 — https://www.washingtonhall.org/rentals
- `withinsodo.html` — HTTP 200 — https://withinsodo.com/

## Calendar pages

- `ev_eccc.html` — HTTP 200 — https://www.emeraldcitycomiccon.com/ (hero prints March 4-7, 2027, Seattle Convention Center)
- `ev_pax.html` — HTTP 200 — https://west.paxsite.com/en-us.html (prints Sep 3 - 6, 2027 and 705 Pike Street)
- `ev_siff.html` — HTTP 200 — https://www.siff.net/festival (prints May 13–23, 2027)
- `ev_folklife.html` — HTTP 200 — https://seattlecenter.com/events/festivals/northwest-folklife ('The next festival is May 28-31, 2027.')
- `ev_seafair.html` — HTTP 200 — https://www.seafair.org/ (no 2027 Weekend date printed; not recorded)

## Legal / permit pages

- `claim_kc_food.html` — HTTP 200 — https://kingcounty.gov/en/dept/dph/health-safety/food-safety (food business permit categories incl. temporary food businesses and catering)
- `claim_lcb_banquet.html`, `claim_lcb_so.html` — no capture; curl failed with 'sslv3 alert handshake failure' (error 35) on every attempt to lcb.wa.gov

## PDFs

- `parks_indoor_brochure.pdf` — Seattle Parks Indoor Facility Rentals brochure (15 pages; text in `parks_indoor_brochure.pdf.txt`)
- `spr_fees_2025_26.pdf` — 2025-2026 SPR Fees and Charges, Attachment 1 (63 pages; text in `spr_fees_2025_26.pdf.txt`)
