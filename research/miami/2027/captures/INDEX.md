# Capture index — Miami 2027 deep research run (accessed 2026-12-01)

Every page cited in `venues.raw.json`, `venues.closed.json`, `calendar_conflicts.json`, `communities.raw.json` and `reviewed-inputs.json` is saved here, plus the US Census geocoder responses behind each coordinate and the record of hosts that refused or returned nothing. Fetches used `curl -L --compressed` with a desktop browser user agent; JavaScript pages that curl could not render were retried with the Playwright headless shell (`chromium_headless_shell-1255`). Files are UTF-8 HTML unless noted; `*.txt` is a text extraction and `*.pdf` files are the operator's own downloads (with pypdf text extractions in `*.pdf.txt`).

## Coordinates

`geo/` holds 19 US Census Geocoder responses (`*_census.json`) plus `summary.tsv` with the query, matched address string and interpolated latitude/longitude for each address. All pins are `address_range_interpolation` tier. `actors_miracle_census.json` is the refused query for 280 Miracle Mile (no match), kept as the record of the failed geocode.

## Every capture

- `actors_rental` — HTTP 200 — https://www.actorsplayhouse.org/rental
- `bandshell_home` — HTTP 200 — https://www.northbeachbandshell.com/
- `bandshell_rental` — HTTP 404 — https://www.northbeachbandshell.com/rental
- `biltmore_events` — HTTP 404 — https://www.biltmorehotel.com/events/
- `biltmore_home` — HTTP 200 — https://www.biltmorehotel.com/
- `biltmore_meeting` — HTTP 200 — https://www.biltmorehotel.com/meetings/
- `biltmore_meetings` — HTTP 404 — https://www.biltmorehotel.com/meetings-events/
- `books_events` — HTTP 403 — https://www.booksandbooks.com/events/
- `books_events_hs` — HTTP HS — https://www.booksandbooks.com/events/
- `booksandbooks_home` — HTTP 403 — https://www.booksandbooks.com/
- `cg_museum_home` — HTTP 200 — https://coralgablesmuseum.org/
- `cg_museum_hs` — HTTP HS — https://coralgablesmuseum.org/weddingsandprivateevents/
- `cg_museum_weddings` — HTTP 200 — https://coralgablesmuseum.org/weddingsandprivateevents/
- `co_lab` — HTTP 200 — https://www.thelabmiami.com/contact
- `colony_alt` — HTTP 404 — https://www.miamibeachfl.gov/colony-theatre/
- `colony_home` — HTTP 000 — https://www.colonytheatre.com/
- `colony_hs` — HTTP HS — https://www.colonytheatre.com/
- `colony_rental` — HTTP 000 — https://www.colonytheatre.com/rental
- `com_aibuilders` — HTTP 200 — https://www.meetup.com/ai-builders-club/events
- `com_aiprofessionals` — HTTP 200 — https://www.meetup.com/miamiai/
- `com_aitinkerers` — HTTP 200 — https://miami.aitinkerers.org/
- `com_bitdevs` — HTTP 200 — https://miamibitdevs.org/
- `com_bitdevs_about` — HTTP 200 — https://miamibitdevs.org/about
- `com_cryptomondays` — HTTP 200 — https://www.meetup.com/cryptomondaysmiami/
- `com_hello` — HTTP 200 — https://refreshmiami.com/news/coding-cafecito-and-community-get-to-know-5-groups-powering-miamis-tech-scene/
- `com_hello_luma` — HTTP 200 — https://luma.com/hello-7dyn
- `com_hello_luma2` — HTTP 200 — https://luma.com/hello-39lf
- `com_miamiaihub` — HTTP 200 — https://miamiaihub.com/
- `com_miamiaihub_ct` — HTTP 200 — https://miamiaihub.com/contact
- `com_purple` — HTTP 200 — https://purplehorizons.io/events
- `com_pydata` — HTTP 200 — https://www.meetup.com/miami-machine-learning-meetup/
- `com_refresh` — HTTP 200 — https://refreshmiami.com/
- `com_refresh_ct` — HTTP 200 — https://refreshmiami.com/contact/
- `com_startupgrind` — HTTP 200 — https://www.startupgrind.com/miami/
- `com_startupgrind2` — HTTP 200 — https://www.startupgrind.com/events/details/startup-grind-miami-presents-the-startup-grind-post-conference-reception-emerge-edition/
- `com_web3miami` — HTTP 200 — https://luma.com/web3miami
- `coral_gables_fees` — HTTP 200 — https://coralgablesmuseum.org/venue-rental-inquiry/
- `cosuite_event` — HTTP 200 — https://cosuite.com/event-space
- `element_brickell` — HTTP 200 — https://www.marriott.com/en-us/hotels/miaek-element-miami-brickell/events/
- `ev_aidigital` — HTTP 200 — https://us.america-digital.com/
- `ev_aiengineer` — HTTP 200 — https://ai.engineer/miami/2027
- `ev_aiweek` — HTTP 403 — https://miamiaiweek.co/
- `ev_consensus` — HTTP 200 — https://consensus.coindesk.com/
- `ev_emerge` — HTTP 200 — https://emergeamericas.com/about/events/
- `ev_israeltech` — HTTP 200 — https://www.israeltechweek.com/agenda
- `ev_marathon` — HTTP 200 — https://www.themiamimarathon.com/race/
- `ev_miamiopen` — HTTP 200 — https://www.miamiopen.com/faq-items/when-is-the-2027-miami-open-presented-by-itau/
- `ev_ultra` — HTTP 200 — https://ultramusicfestival.com/festival-info
- `frost_breakout` — HTTP 200 — https://www.frostscience.org/meetings-and-event-rentals/breakout-rooms/
- `frost_capacity` — HTTP 404 — https://www.frostscience.org/meetings-and-event-rentals/event-venue-capacity-chart/
- `frost_catalog` — HTTP 200 — https://www.frostscience.org/wp-content/uploads/2025/07/Event-Catalog-2025.pdf
- `frost_conference` — HTTP 200 — https://www.frostscience.org/meetings-and-event-rentals/conference-suite/
- `frost_rentals` — HTTP 200 — https://www.frostscience.org/meetings-and-event-rentals/
- `gables_museum` — HTTP 200 — https://coralgablesmuseum.org/weddingsandprivateevents/
- `graffiti_events` — HTTP 403 — https://museumofgraffiti.com/private-events/
- `graffiti_hs` — HTTP HS — https://museumofgraffiti.com/private-events/
- `hist_weddings` — HTTP 404 — https://temp.historymiami.org/weddings-special-occasions/
- `historymiami_corp` — HTTP 200 — https://temp.historymiami.org/corporate-non-profit/
- `historymiami_event` — HTTP 200 — https://museumofmiami.org/about-us/plan-your-event-at-hmm/
- `ica_hs` — HTTP HS — https://icamiami.org/venue-rental/
- `ica_rental` — HTTP 404 — https://icamiami.org/venue-rental/
- `iconic_home` — HTTP 404 — https://connect.iconicworkspaces.com/
- `iconic_rooms` — HTTP 200 — https://connect.iconicworkspaces.com/meeting-rooms
- `lab_host` — HTTP 200 — https://thelabmiami.com/host
- `lincoln_events` — HTTP 200 — https://www.1111lincolnrd.com/event-space
- `lincoln_ratecard` — HTTP 200 — https://prod-partyslate.s3.amazonaws.com/prices-pdf/297/pdf-cb7a36c9-1214-40c1-8e98-96ce6dfde100.pdf
- `lowe_events` — HTTP 200 — https://www.lowemuseum.org/rentals/
- `lowe_home` — HTTP 200 — https://www.lowemuseum.org/
- `lowe_hs` — HTTP HS — https://www.lowemuseum.org/venue-rental/
- `lowe_rental` — HTTP 200 — https://www.lowemuseum.org/venue-rental/
- `mana_plan` — HTTP 200 — https://www.manacontemporary.com/plan-an-event/
- `mana_rentals` — HTTP 404 — https://manacontemporary.com/venue-rental/
- `mana_wynwood` — HTTP 200 — https://manawynwood.com/event-spaces/
- `mbcc_alt` — HTTP 403 — https://www.miamibeachconvention.com/meetings/
- `mbcc_chrome` — HTTP CHROME — https://www.miamibeachconvention.com/plan-an-event/venue-rentals/
- `mbcc_home` — HTTP 403 — https://www.miamibeachconvention.com/
- `mbcc_home_hs` — HTTP HS — https://www.miamibeachconvention.com/
- `mbcc_rentals` — HTTP 403 — https://www.miamibeachconvention.com/plan-an-event/venue-rentals/
- `mbcc_rentals_hs` — HTTP HS — https://www.miamibeachconvention.com/plan-an-event/venue-rentals/
- `mbgarden_events` — HTTP 200 — https://www.mbgarden.org/private-events
- `mbgarden_rentals` — HTTP 404 — https://www.mbgarden.org/rentals
- `mdpls_main` — HTTP 200 — https://mdpls.org/miami-dade-public-library-system/branch-main
- `mdpls_miamibeach` — HTTP 200 — https://mdpls.org/miami-dade-public-library-system/branch-miami-beach-regional
- `mdpls_reserve` — HTTP 200 — https://mdpls.org/miami-dade-public-library-system/room-reservation
- `miami_irish` — HTTP 000 — https://www.miamiirishbar.com/
- `miamidda_downtown` — HTTP 200 — https://www.miamidda.com/files/assets/miamidda/v/1/business-development/documents/data-amp-research/research-amp-reports/downtown_venues_jan2025.pdf
- `mindwarehouse` — HTTP 200 — https://mindwarehouse.com/office-floor-hourly-use
- `moore_events` — HTTP 000 — https://themooremiami.com/private-events
- `moore_home` — HTTP 000 — https://themooremiami.com/
- `moore_hs` — HTTP HS — https://themooremiami.com/private-events
- `newman_catering` — HTTP 200 — https://www.newmanalumnicenter.com/catering-event-services
- `newman_map` — HTTP 404 — https://www.newmanalumnicenter.com/map-parking-directions
- `nws_faq` — HTTP 404 — https://www.nws.edu/rent-nws/new-world-center-faqs/
- `nws_rent` — HTTP 200 — https://www.nws.edu/rent-nws/rent-overview/
- `ocinema_alt` — HTTP 000 — https://www.ocinema.org/
- `ocinema_home` — HTTP 000 — https://ocineamiami.com/
- `ocinema_hs` — HTTP HS — https://ocineamiami.com/
- `ocinema_rental` — HTTP 000 — https://ocineamiami.com/rental
- `olympia_alt` — HTTP 200 — https://olympiatheater.org/
- `olympia_home` — HTTP 000 — https://www.theolympiatheater.org/
- `olympia_rental` — HTTP 000 — https://www.theolympiatheater.org/rental
- `pamm_alt` — HTTP 403 — https://pamm.org/en/event-spaces/
- `pamm_chrome` — HTTP CHROME — https://www.pamm.org/en/event-spaces/
- `pamm_host_chrome` — HTTP CHROME — https://www.pamm.org/en/host/
- `pamm_host_hs` — HTTP HS — https://www.pamm.org/en/host/
- `pamm_spaces` — HTTP 403 — https://www.pamm.org/en/event-spaces/
- `pamm_spaces_hs` — HTTP HS — https://www.pamm.org/en/event-spaces/
- `rubell_events` — HTTP 404 — https://rubellmuseum.org/private-events
- `rubell_events2` — HTTP 200 — https://rubellmuseum.org/plan-your-private-event
- `superblue_events` — HTTP 200 — https://www.superblue.com/private-events
- `um_events` — HTTP 000 — https://studentcenter.miami.edu/event-services/index.html
- `um_eventservices` — HTTP 000 — https://studentcenter.miami.edu/event-services/
- `um_newman_rates` — HTTP 200 — https://www.alumni.miami.edu/_assets/pdf/new-capacity-and-rate-sheet-060125.pdf
- `um_shalala` — HTTP 000 — https://studentcenter.miami.edu/events/index.html
- `um_studentcenter` — HTTP 000 — https://studentcenter.miami.edu/
- `um_studentcenter_hs` — HTTP HS — https://studentcenter.miami.edu/
- `unarthodox_home` — HTTP 200 — https://unarthodox.com/
- `unarthodox_venue` — HTTP 404 — https://unarthodox.com/venue

## Calendar pages

- `ev_emerge` — HTTP 200 — https://emergeamericas.com/about/events/
- `ev_consensus` — HTTP 200 — https://consensus.coindesk.com/
- `ev_aiengineer` — HTTP 200 — https://ai.engineer/miami/2027
- `ev_ultra` — HTTP 200 — https://ultramusicfestival.com/festival-info
- `ev_miamiopen` — HTTP 200 — https://www.miamiopen.com/faq-items/when-is-the-2027-miami-open-presented-by-itau/
- `ev_marathon` — HTTP 200 — https://www.themiamimarathon.com/race/
- `ev_israeltech` — HTTP 200 — https://www.israeltechweek.com/agenda
- `ev_aidigital` — HTTP 200 — https://us.america-digital.com/

## Closed-venue pages

- `closed_delacruz_site` — HTTP ? — manual
- `closed_delacruz` — HTTP ? — manual
- `closed_ocinema_home` — HTTP ? — manual
- `closed_ocinema_fb` — HTTP ? — manual

## Blocked or refused lanes

- `pamm_spaces` / `pamm_spaces_hs` — HTTP 403 Cloudflare challenge on curl and an empty challenge on headless shell — https://www.pamm.org/en/event-spaces/
- `mbcc_rentals` / `mbcc_rentals_hs` — HTTP 403 — https://www.miamibeachconvention.com/plan-an-event/venue-rentals/
- `cg_museum_hs` — reCAPTCHA 'Bot Verification' shell — https://coralgablesmuseum.org/weddingsandprivateevents/
- `books_events_hs` — HTTP 403 — https://www.booksandbooks.com/events/
- `ev_aiweek` / `ev_aiweek_hs` — Cloudflare challenge — https://miamiaiweek.co/ (Miami AI Week 20-22 Aug 2027 is therefore an unverified lead, not a row)
- `colony_hs`, `ocinema_hs`, `um_studentcenter_hs`, `moore_hs` — empty responses / dead hosts
- `lowe_hs` — 325-byte empty shell — https://www.lowemuseum.org/venue-rental/
- `museum of graffiti` — HTTP 403 on curl; the headless capture is an ecommerce shell with no event terms

## PDFs

- `um_newman_rates.pdf` — Newman Alumni Center capacity and rate sheet (1 page; text in `um_newman_rates.pdf.txt`)
- `miamidda_downtown.pdf` — Miami Downtown Development Authority, Downtown Miami Venues, January 2025 (62 pages; text in `miamidda_downtown.pdf.txt`)
- `frost_catalog.pdf` — Frost Science Meeting & Event Rentals catalogue 2025 (15 pages; text in `frost_catalog.pdf.txt`)
- `lincoln_ratecard.pdf` — 1111 Lincoln Road rate card and event policies (6 pages; text in `lincoln_ratecard.pdf.txt`)

## Text extractions

Every HTML capture has a sibling `*.html.txt` produced by the local `extract.py`; PDFs have `*.pdf.txt` produced by `pdf_extract.py` under `uv run --with pypdf`.

## Additional probe files (supporting, not record sources)

- `com_agora` — captured — URL in the capture body / operator page
- `ev_aiweek_hs` — captured — URL in the capture body / operator page
- `ev_aiweek_launch` — captured — URL in the capture body / operator page
- `iconic_contact` — captured — URL in the capture body / operator page
- `lab_about` — captured — URL in the capture body / operator page
- `lab_contact` — captured — URL in the capture body / operator page
- `lab_contact-us` — captured (site shell, no venue text; byte-identical to `lab_host-event`) — probe URL not recorded in `fetch_status.txt`
- `lab_contact2` — captured — URL in the capture body / operator page
- `lab_contact_hs` — captured — URL in the capture body / operator page
- `lab_contact_json` — captured — URL in the capture body / operator page
- `lab_home` — captured — URL in the capture body / operator page
- `lab_host-event` — captured (same body as `lab_contact-us`; no venue text) — probe URL not recorded in `fetch_status.txt`
- `lab_membership` — captured — URL in the capture body / operator page
- `mind_about` — captured — URL in the capture body / operator page
- `mind_contact` — captured — URL in the capture body / operator page
- `mind_contact-us` — HTTP 404 body (byte-identical to `mind_contact`) — probe URL not recorded in `fetch_status.txt`
- `mind_contact2` — captured — URL in the capture body / operator page
- `mind_space` — captured — URL in the capture body / operator page
- `mindwarehouse_contact` — captured — URL in the capture body / operator page
- `mindwarehouse_reserve` — captured — URL in the capture body / operator page
- `newman_home` — captured — URL in the capture body / operator page
- `newman_site` — captured — URL in the capture body / operator page
- `refresh_events` — captured — URL in the capture body / operator page
