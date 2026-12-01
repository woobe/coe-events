# Capture index — Los Angeles 2027 deep research run (accessed 2026-12-01)

Every page cited in `venues.raw.json`, `venues.closed.json`, `calendar_conflicts.json`, `communities.raw.json` and `reviewed-inputs.json` is saved here, plus the legal pages behind the alcohol route, the Photon geocoder responses behind each coordinate, and the record of hosts that refused or returned nothing. Fetches used `curl -L` with a desktop browser user agent. Files are UTF-8 HTML unless noted; `*.txt` is a text extraction; `*.pdf` files are the operator's own downloads.

## Coordinates

`geo/` holds 17 Photon (Komoot) responses plus `summary.json` with query, URL, hit count, matched label, house number, street and coordinates for each. Nominatim was not used; Photon was the geocoder. Six Santa Monica park rooms resolve to a park polygon, not a street address, because the city page prints no street address for them.

## fx/legal

- `claim_abc_daily.html` -> https://www.abc.ca.gov/licensing/license-forms/form-abc-221-instructions/ — 200
- `claim_abc_fees.html` -> https://www.abc.ca.gov/licensing/license-fees/application-fee-schedules/ — 200
- `claim_lacounty_food.html` -> http://publichealth.lacounty.gov/eh/food/ — 404 body
- `claim_lacounty_tempfood.html` -> https://publichealth.lacounty.gov/eh/food/tempfood.htm — 404 body
- `claim_lacounty_tempfood2.html` -> https://ehservices.publichealth.lacounty.gov/tff/ — 404 body

## Venue pages cited by records

- `laci_event_space.html` -> https://laincubator.org/event-space/ — 200
- `laci_rental_services.pdf` -> https://laincubator.org/wp-content/uploads/LACI-RENTAL-SERVICES-LIST.pdf — 200 (text extraction in laci_rental_services.pdf.txt)
- `janm_rentals.html` -> https://www.janm.org/rentals — 200
- `sm_meeting.html` -> https://www.santamonica.gov/process-explainers/how-to-reserve-a-community-meeting-room — 200
- `sm_miles_fees_form.html` -> https://cityofsmculturalaffairs.smapply.us/prog/miles_memorial_playhouse_rental_submission_form/ — 200
- `smogshoppe.html` -> https://www.smogshoppe.com/ — 200
- `culverhotel_meeting.html` -> https://www.culverhotel.com/culver-city-meeting-space — 200
- `pas_maxwell.html` -> https://www.maxwellhousepasadena.com/non-profit — 200
- `pas_lapintoresca.html` -> https://cityofpasadena.net/library/branches/la-pintoresca-branch — 200
- `pas_facilities.pdf` -> https://cityofpasadena.net/library/wp-content/uploads/sites/11/Facilities-List-20250228.pdf — 200 (text extraction in pas_facilities.pdf.txt)
- `pas_library_meeting.html` -> https://cityofpasadena.net/library/meeting-rooms-facilities — 200
- `fumc_pasadena.html` -> https://www.fumcpasadena.org/facility-rental — 200
- `container_yard.html` -> https://www.thecontaineryard.com/ — 200
- `calendow_la.html` -> https://www.calendow.org/conference-center/los-angeles/ — 200 (read and rejected: not available evenings or weekends)
- `calendow_home.html` -> https://www.calendow.org/conference-centers/ — 200
- `pas_bgcp.html` -> https://www.bgcpasadena.org/rentals — 200 (read and rejected: no capacity printed)
- `pas_robinson.html` -> https://www.cityofpasadena.net/parks-and-rec/parks/robinson-park-recreation-center/ — 200 (read and rejected: no capacity printed)
- `pas_jackie.html` -> https://www.cityofpasadena.net/parks-and-rec/parks/jackie-robinson-community-center/ — 200 (read and rejected: no capacity printed)
- `millwick.html` -> https://www.millwick.com/ — 200 (read and rejected: 175 seated, no price)

## Communities

- `comm_aitinkerers_la.html` -> https://la.aitinkerers.org/ — 200
- `comm_joinai.html` -> https://www.joinai.la/ — 200
- `comm_meetup_aila.html` -> https://www.meetup.com/ai-la-meetup/ — 200
- `comm_meetup_aittg.html` -> https://www.meetup.com/aittg-la/ — 200
- `comm_meetup_cryptomondays.html` -> https://www.meetup.com/crypto-mondays-l-a/ — 200
- `comm_meetup_pydata_socal.html` -> https://www.meetup.com/pydata-socal/ — 200
- `comm_meetup_ladsml.html` -> https://www.meetup.com/los-angeles-data-science-machine-learning-ai/ — 200
- `comm_startupgrind_la.html` -> https://www.startupgrind.com/los-angeles/ — 200
- `comm_luma_cm_culver.html` -> https://luma.com/oany4azd — 200
- `comm_luma_la_crypto.html` -> https://luma.com/discover/la/crypto — 200
- `comm_swc_la.html` -> https://www.standwithcrypto.org/events — 200 (no Los Angeles row found)
- `comm_pydata_la.html` -> https://www.meetup.com/pydata-los-angeles/ — group not found
- `comm_laml.html` -> https://www.meetup.com/la-machine-learning-meetup/ — group not found
- `comm_datasci_la.html` -> https://www.meetup.com/data-science-la/ — group not found
- `comm_ethla.html` -> https://www.ethla.org/ — HTTP 200, near-empty body
- `comm_lablockchain.html` -> https://www.lablockchainsummit.com/ — 200 (states the summit is not currently running a conference)
- `comm_aila.html` -> https://www.aila.org/ — 200 (unrelated organisation; not used)
- `comm_latechweek.html` -> https://www.latechweek.com/ — no response

## Calendar

- `ev_lamarathon.html` -> https://www.lamarathon.com/ — 200
- `ev_animeexpo.html` -> https://www.anime-expo.org/ — 200
- `ev_roseparade.html` -> https://tournamentofroses.com/events/rose-parade/ — 200
- `ev_techweek_la.html` -> https://www.tech-week.com/la — Vercel security checkpoint (429 body)
- `ev_techweek_la2.html` -> https://tech-week.com/la — Vercel security checkpoint (429 body)
- `ev_a16z_techweek.html` -> https://a16z.com/tech-week/ — 404
- `ev_awssummit_la.html` -> https://aws.amazon.com/events/summits/los-angeles/ — 200 (no 2027 date printed)
- `ev_ciclavia.html` -> https://www.ciclavia.org/events — 200 (no 2027 dates printed)
- `ev_ethglobal.html` -> https://ethglobal.com/events — 403
- `ev_lablockchain.html` -> https://www.lablockchainsummit.com/ — 200 (directory, no LA 2027 conference)

## Blocked or unreadable lanes (kept as evidence of the attempt)

- `cc_rates.pdf` -> https://www.culvercity.org/files/assets/public/v/1/documents/prcs/facility-rentals/rental-room-rates.pdf — 403
- `cc_caps.pdf` -> https://www.culvercity.org/files/assets/public/v/1/documents/prcs/facility-rentals/rental-room-capacities.pdf — 403
- `cc_vmc.html` -> https://www.culvercity.gov/Explore/Culver-City-PRCS-Rentals/VMC-and-Outdoor-Rentals — 403
- `cc_vmc_chrome.html` -> same URL via headless google-chrome — 0 bytes; browser crashed (trace/breakpoint trap)
- `cc_activenet.html` -> https://anc.apm.activecommunities.com/culvercity/reservation/landing?locale=en-US — 200 (no room table printed)
- `lapl_rates.html` -> https://lapl.org/meeting-room-facility-rentals/facility-rentals-rates-and-occupancy — 403
- `lapl_meeting.html` -> https://www.lapl.org/meeting-room-facility-rentals — 403
- `lapl_central.html` -> https://www.lapl.org/branches/central-library — 403
- `wework_dtla.html` -> https://www.wework.com/l/meeting-rooms/downtown-la--los-angeles--CA — 403
- `wework_sm.html` -> https://www.wework.com/l/meeting-rooms/santa-monica--CA — 403
- `wework_culver.html` -> https://www.wework.com/l/meeting-rooms/culver-city--CA — 403
- `wework_pasadena.html` -> https://www.wework.com/l/meeting-rooms/pasadena--CA — 403
- `hunt_venues.html` -> https://huntington.org/explore-our-venues — 429
- `hunt_events.html` -> https://huntington.org/special-events — 429
- `huntington_rental.html` -> https://www.huntington.org/venue-rental — 429
- `armory_rentals.html` -> https://www.armoryarts.org/rentals — 403
- `musiccenter_rental.html` -> https://www.musiccenter.org/visit/rentals/ — 403
- `belasco_events.html` -> https://www.thebelasco.com/private-events — 429
- `cityclub_events.html` -> https://www.cityclubla.com/private-events — 301 only
- `colburn_rentals.html` -> https://www.colburnschool.edu/rentals/ — 200 (no room rates or capacities)
- `nhm_rentals.html` -> https://nhm.org/rentals — 404
- `ace_events.html` -> https://acehotel.com/los-angeles/events/ — 403
- `hoxton_meetings.html` -> https://thehoxton.com/los-angeles/dtla/meetings-events/ — 404
- `reef_magicbox.html` -> https://www.thereef.com/ — wrong operator (Caribbean resort)
- `sm_playhouse.html` -> https://www.santamonicaplayhouse.org/rentals — no response
- `sm_miles.html` -> https://www.santamonica.gov/places-to-visit/miles-memorial-playhouse — 404
- `sm_annenberg.html` -> https://www.santamonica.gov/places-to-visit/annenberg-community-beach-house — 404
- `sm_miles_venue.html` -> https://www.santamonica.gov/places/cultural-venue/miles-playhouse — bot wall (5,996-byte challenge body)
- `sm_annenberg_venue.html` -> https://www.santamonica.gov/places/cultural-venue/annenberg-community-beach-house — bot wall (5,996-byte challenge body)
- `sm_miles_guidelines.pdf` -> https://www.santamonica.gov/media/Art/MilesMemorialPlayhouse_FacilityUseGuidelines.pdf — bot wall body, not a PDF
- `sm_library_rooms.html` -> https://www.santamonica.gov/process-explainers/how-to-book-a-meeting-room-at-the-library — bot wall (5,996-byte challenge body)
- `sm_library_fees.html` -> same URL — bot wall (5,996-byte challenge body)
- `annenberg_home.html` -> https://www.annenbergbeachhouse.com/ — bot wall
- `annenberg_rentals.html` -> https://www.annenbergbeachhouse.com/rentals — 404
- `southpas_indoor.html` -> https://www.southpasadenaca.gov/How-Do-I/Reserve/Indoor-Facilities-Reservations — 403
- `jaccc_rental.html` -> https://www.jaccc.org/venue-rental — 404
- `art_share.html` -> https://www.artsharela.org/rentals — 404
- `artshare_creative.html` -> https://www.artsharela.org/creative-space-rentals — 200 (no capacity or price printed)
- `artshare_affordable.html` -> https://www.artsharela.org/affordable-space-rentals — 200 (same page body)
- `helms_design.html` -> https://www.helmsbakerydistrict.com/helms-design-center/ — 200 (no event-hire information)
- `bioscience_home.html` -> https://biosciencela.org/ — 200 (no event-space page linked)
- `bioscience_spaces.html` -> https://biosciencela.org/spaces/ — 404
- `biosciencela.html` -> https://biosciencela.org/event-space/ — 404
- `wende_visit.html` -> https://www.wendemuseum.org/visit — 200 (no rentals)
- `wende_rental.html` -> https://www.wendemuseum.org/rentals — 404
- `langham_pasadena.html` -> https://www.langhamhotels.com/en/the-langham/pasadena/meetings-and-events/ — 404
- `laci_rental.html` -> https://www.laci.org/space-rental/ — 404
- `smc_facility.html` -> https://www.smc.edu/community/facility-rentals/ — 200 (rental landing page, no room table)
- `smc_rates.html` -> https://www.smc.edu/community/facility-rentals/rates.php — 404
- `smc_campus_rates.html` -> https://www.smc.edu/community/facility-rentals/campus-rental-rates.php — 200 (filming and athletic rates only)
- `smc_pac.html` -> https://www.smc.edu/community/facility-rentals/performing-arts-center/index.php — 200 (Broad Stage, 500+ seats)
- `smc_pac_rates.html` -> https://www.smc.edu/community/facility-rentals/performing-arts-center/performing-arts-center-rental-rates.php — 200
- `culver_floor_ground.pdf` -> https://symphony.cdn.tambourine.com/the-culver-hotel/media/floorplan_groundfloor_final-ua-620ada144d4f9.pdf — 200 (encrypted; no text extractable)
- `culver_floor_gallery.pdf` -> https://symphony.cdn.tambourine.com/the-culver-hotel/media/floorplan_gallerylevel_final-ua-620ada6900fc7.pdf — 200 (encrypted; no text extractable)

## Build-time additions (store build, 2026-12-01)

The research bundle as approved carried no language-access claim, and the two
closed venues had no coordinates. These four fetches were made by the store
build so the store could be assembled without inventing either:

- `claim_lacity_language_access.html` -> https://communityinvestment.lacity.gov/office-immigrant-inclusion-and-language-access — 200, sha256 `f1fd75922d4af0f840e841c9aa09a91209df07e58657f7c0207ee0a8ad032fdf`. Prints "Language assistance and disability-related accommodation services are available at no cost to participate in a City of Los Angeles program, service, or activity." The claim's scope is City programmes and services; it does not bind a private hired room.
- `geo/pasadena_central_library.json` -> Photon lookup of "285 E Walnut Street, Pasadena, CA 91101" — 200, sha256 `66ec94f6bd5e91a20dcaa79badf021139abd346703d5c76c9920606d33acf6fb`; first hit is the Pasadena Public Library house node (building tier).
- `geo/container_yard.json` -> Photon lookup of "800 E 4th Street, Los Angeles, CA 90013" — 200, sha256 `59d3af06428fb70c40574a73356abc12751fb444fcafb9c381590677c598cff0`; first hit is the East 4th Street centreline (street tier, no building node).

`build/make_reviewed_inputs.py` and `build/closed_venue_run.py` read these files.

## Files not individually listed

- `geo/*.json` (17 address responses and `summary.json`) are listed above only as a directory; each file's query and result are recorded inside `geo/summary.json`.
- `*.err` files hold empty stderr for successful fetches; they are not evidence.
