# Capture index — Athens 2027 deep research run (accessed 2026-12-01)

Every page cited in `venues.raw.json`, `calendar_conflicts.json`, `communities.raw.json`, `reviewed-inputs.json` and `photos.raw.json` is saved here, plus the Photon geocoder responses behind each coordinate and the pages that were read but did not become records. Files are UTF-8 HTML unless noted; `*.pdf` are the originals and `*.pdf.txt` their pypdf text extractions. Fetches used `curl -L --compressed` with a desktop browser user agent and English/Greek `Accept-Language`.

## Coordinates

`geo/` holds one Photon (Komoot/OpenStreetMap) response per query plus `summary.json` with the query, matched label, coordinates and tier. 13 queries were run for 23 venue records (one query was a discarded candidate, Σεράφειο Πειραιώς 144). In the venue set, 20 records resolved to an address or venue point and 3 to a street centroid (Patmou 14 Marousi; Ag. Dimitriou 41 Piraeus, which carries two rooms). Nominatim was attempted first and returned HTTP 403 for every query; the 403 responses are not kept because no JSON was returned. Photon returned a wrong village match for the Marousi address on the first English query; the Greek street query replaced it and both the failed and the accepted response shape are described in `../source_uncertainty_notes.md`.

## Captured files (top level)

- `acg_home` — HTTP 200 — https://www.acg.edu/
- `acropolis_hire` — HTTP 403 — https://theacropolismuseum.gr/en/node/677
- `acropolis_hire2` — HTTP 403 — https://www.theacropolismuseum.gr/en/venue-hire
- `amr_agora` — HTTP 200 — https://www.athensmeetingrooms.com/agora
- `amr_athinas` — HTTP 200 — https://www.athensmeetingrooms.com/athinas-hall
- `amr_atlas` — HTTP 200 — https://www.athensmeetingrooms.com/atlas-room
- `amr_atlas2` — HTTP 200 — https://www.athensmeetingrooms.com/atlas-room
- `amr_booknow` — HTTP 200 — https://www.athensmeetingrooms.com/booknow
- `amr_hall23` — HTTP 200 — https://www.athensmeetingrooms.com/hall2-3
- `amr_home` — HTTP 200 — https://www.athensmeetingrooms.com/
- `amr_mainhall` — HTTP 200 — https://www.athensmeetingrooms.com/meeting-rooms
- `amr_summit` — HTTP 200 — https://www.athensmeetingrooms.com/the-summit-room
- `athenscentre_fac` — HTTP 200 — https://athenscentre.gr/facilities/
- `athenscentre_home` — HTTP 200 — https://www.athenscentre.gr/
- `aueb_home` — HTTP 200 — https://www.aueb.gr/en
- `benaki_pireos` — HTTP 403 — https://www.benaki.org/index.php?option=com_buildings&view=building&id=13&lang=en
- `capbc_rooms` — HTTP 200 — https://capitalbusinesscenter.gr/meeting-rooms/
- `cocomat_home` — HTTP 200 — https://www.athensbc.com/
- `com_ai_community` — HTTP 200 — https://www.meetup.com/ai-community-athens-meetup/
- `com_aitinkerers` — HTTP 200 — https://athens.aitinkerers.org/
- `com_athens_ai_ml` — HTTP 200 — https://www.meetup.com/athens-ai-machine-learning-data-science/
- `com_blockchain_gr` — HTTP 200 — https://www.meetup.com/blockchaingreece-0/
- `com_blockchain_past` — HTTP 200 — https://www.meetup.com/blockchaingreece-0/events/
- `com_foundation` — HTTP 200 — https://foundation.gr/
- `com_gdg` — HTTP 200 — https://gdg.community.dev/gdg-athens/
- `com_gdg_athens` — HTTP 000 — https://gdgathens.gr/
- `com_luma_python` — HTTP 200 — https://luma.com/7i0fc499
- `com_mindstone` — HTTP 200 — https://community.mindstone.com/events/mindstone-athens-october-ai-meetup-2026
- `com_opencoffee` — HTTP 200 — https://www.meetup.com/open-coffee-athens/
- `com_opencoffee_past` — HTTP 200 — https://www.meetup.com/open-coffee-athens/events/
- `com_opencoffee_site` — HTTP 200 — https://opencoffee.gr/
- `com_orangegrove` — HTTP 200 — https://orangegrove.eu/
- `com_panathenea` — HTTP 200 — https://www.panathenea.org/panathnea-2026/side-events1/blockchain-and-web3-applications/
- `com_startupgrind` — HTTP 200 — https://www.startupgrind.com/athens/
- `com_suihub` — HTTP 000 — https://www.suihub.athens/
- `com_suihub2` — HTTP 000 — https://suihub.athens/
- `com_suihub_coworking` — HTTP 200 — https://suihubathens.io/coworking
- `com_suihub_guidelines` — HTTP 200 — https://suihubathens.io/guidelines
- `com_suihub_io` — HTTP 200 — https://suihubathens.io/
- `com_suihub_io_events` — HTTP 200 — https://suihubathens.io/events
- `com_suihub_io_space` — HTTP 404 — https://suihubathens.io/space
- `com_suihub_launchpad` — HTTP 200 — https://suihubathens.io/coworking?space=launchpad
- `com_suihub_reserve` — HTTP 200 — https://suihubathens.io/reserve
- `com_web3_greece` — HTTP 200 — https://www.meetup.com/web3-greece/
- `com_web3_past` — HTTP 200 — https://www.meetup.com/web3-greece/events/
- `conservatoire_home` — HTTP 200 — https://www.athensconservatoire.gr/
- `cube_home` — HTTP 000 — https://thecubeathens.com/
- `cycladic_av` — HTTP 200 — https://cycladic.gr/wp-content/uploads/2025/12/MCA_AUDIOVISUAL-EQUIPMENT-OF-SPACES.pdf
- `cycladic_brochure` — HTTP 200 — https://cycladic.gr/wp-content/uploads/2025/12/CORPORATE-EVENTS-BROCHURE-2025_ENG.pdf
- `cycladic_hire` — HTTP 200 — https://cycladic.gr/en/diathesi-choron/
- `cycladic_home` — HTTP 200 — https://www.cycladic.gr/en/
- `electra_alkyoni` — HTTP 200 — https://www.electrahotels.gr/en/hotels/electra-palace-athens/events/alkyoni/
- `electra_events` — HTTP 200 — https://www.electrahotels.gr/en/hotels/electra-palace-athens/events/
- `electra_events_el` — HTTP 200 — https://www.electrahotels.gr/el/hotels/electra-palace-athens/events/
- `electra_room` — HTTP 200 — https://www.electrahotels.gr/en/hotels/electra-palace-athens/events/electra/
- `ev_athensseo` — HTTP 200 — https://athenseo.com/
- `ev_devoxx` — HTTP 200 — https://devoxx.gr/
- `ev_eacl` — HTTP 200 — https://2027.eacl.org/
- `ev_ecai` — HTTP 200 — https://ecai2027.org/
- `ev_haicai` — HTTP 200 — https://haicai2027.uniwa.gr/
- `ev_marathon` — HTTP 200 — https://www.athensauthenticmarathon.gr/
- `ev_panathenea` — HTTP 200 — https://www.panathenea.org/
- `ex_prelab_events` — HTTP 404 — https://www.prelab.gr/events/
- `ex_prelab_home` — HTTP 200 — https://www.prelab.gr/
- `ex_prelab_space` — HTTP 404 — https://www.prelab.gr/space/
- `ex_seed` — HTTP 000 — https://seedathens.com/
- `ex_stonesoup` — HTTP 200 — https://stonesoup.gr/
- `ex_stonesoup_event` — HTTP 200 — https://www.stonesoup.io/event-space/
- `ex_stonesoup_rooms` — HTTP 200 — https://www.stonesoup.io/meeting-rooms/
- `goldenage_conf` — HTTP 200 — https://hotelgoldenage.com/el/athens-synedria-ekdiloseis/
- `goulandris_home` — HTTP 200 — https://goulandris.gr/en/
- `hau_home` — HTTP 200 — https://www.hau.gr/
- `hau_venue` — HTTP 404 — https://www.hau.gr/en/venue-hire/
- `hub_home` — HTTP 200 — https://thehubevents.gr/
- `hub_java` — HTTP 200 — https://thehubevents.gr/our-venues-halls/javaen/
- `ifg_home` — HTTP 200 — https://www.ifg.gr/
- `ih_book` — HTTP 200 — https://athens.impacthub.net/book-a-space?lang=en
- `ih_contact` — HTTP 200 — https://athens.impacthub.net/contact?lang=en
- `ih_eventspaces` — HTTP 200 — https://athens.impacthub.net/_event-spaces?lang=en
- `ih_spaces` — HTTP 200 — https://athens.impacthub.net/our-spaces?lang=en
- `iicatene_home` — HTTP 200 — https://iicatene.esteri.it/
- `loco_events` — HTTP 200 — https://www.thisisloco.gr/events-page/
- `megaron_home` — HTTP 200 — https://www.megaron.gr/en/
- `megaron_rentals` — HTTP 404 — https://www.megaron.gr/en/venue-rental/
- `meropion_home` — HTTP 200 — https://www.meropion.com/
- `meropion_reception` — HTTP 200 — https://www.meropion.com/venue-events-reception-athens
- `meropion_services` — HTTP 200 — https://www.meropion.com/services
- `onassis_venue` — HTTP 403 — https://www.onassis.org/el/whats-on/venues
- `piraeus_bc` — HTTP 200 — https://serviced-office.gr/services/conference-hall/?lang=en
- `radisson_park` — HTTP 000 — https://www.rbathenspark.com/meetings-events-athens/
- `serafio_spaces` — HTTP 200 — https://serafio.gr/diathesi-choron
- `sixdogs_home` — HTTP 200 — https://www.sixdogs.gr/
- `snfcc_home` — HTTP 200 — https://www.snfcc.org/en
- `tech_catalog` — HTTP 200 — https://athens-technopolis.gr/images/etairikos_katalogos/ETAIRIKOS_105X210_ENG_2024.pdf
- `tech_contact` — HTTP 200 — https://athens-technopolis.gr/index.php/en/contact-us-eng
- `tech_courtyard` — HTTP 200 — https://athens-technopolis.gr/index.php/en/central-courtyard
- `tech_gasholder` — HTTP 200 — https://athens-technopolis.gr/index.php/en/gasholder-1-auditorium-miltiadis-evert
- `tech_machineworks` — HTTP 200 — https://athens-technopolis.gr/index.php/en/machine-works
- `tech_newretorts` — HTTP 200 — https://athens-technopolis.gr/index.php/en/new-retorts
- `tech_oldretorts` — HTTP 200 — https://athens-technopolis.gr/index.php/en/old-retorts
- `tech_purifier` — HTTP 200 — https://athens-technopolis.gr/index.php/en/purifier
- `technopolis_old` — HTTP 404 — https://old.cityofathens.gr/en/technopolis-venues-0
- `technopolis_rent` — HTTP 200 — https://athens-technopolis.gr/index.php/en/event-space-rental
- `thf_hire` — HTTP 200 — https://thf.gr/en/venue-hire
- `thf_hire_el` — HTTP 200 — https://thf.gr/diathesi-choron/
- `vios_contact` — HTTP 200 — https://vios.gr/contact/
- `vios_eventspaces` — HTTP 200 — https://vios.gr/event-spaces/
- `vios_home` — HTTP 200 — https://vios.gr/en/
- `vios_meeting` — HTTP 200 — https://vios.gr/el/meeting-rooms/
- `wyndham_home` — HTTP 000 — https://www.wyndhamgrandathens.com/

## Blocked or refused lanes

- `acropolis_hire` / `acropolis_hire2` — HTTP 403 Cloudflare challenge on curl — https://www.theacropolismuseum.gr/en/venue-hire
- `acropolis_hire_hs` — Cloudflare "Just a moment" shell on the Playwright headless shell (`chromium_headless_shell-1255`) — same URL
- `benaki_pireos` — HTTP 403 — https://www.benaki.org/index.php?option=com_buildings&view=building&id=13&lang=en
- `onassis_venue` — HTTP 403 — https://www.onassis.org/el/whats-on/venues
- `snfcc_home` — HTTP 403 on the first attempt, 200 on the second but the page carries no venue-hire terms; not used
- `zappeion` — HTTP 403 — https://zappeion.gr/
- `gdgathens.gr`, `thecubeathens.com`, `seedathens.com`, `romantso.gr`, `bios.gr`, `impacthubathens.com`, `suihub.athens` — DNS failure / host does not resolve. `stonesoup.gr` resolves and redirects to the same site as `www.stonesoup.io`. SuiHub's real host `suihubathens.io` resolves and is captured (`com_suihub_*`).
- `megaron_rentals`, `hau_venue` — HTTP 404 (no venue-rental page at the guessed path)
- `foundation.gr` — HTTP 200 but the domain is parked for sale; no community content

## PDFs

- `tech_catalog.pdf` — Technopolis City of Athens, Event venues for lease (68 pages; text in `tech_catalog.pdf.txt`)
- `cycladic_brochure.pdf` — Museum of Cycladic Art corporate and special events brochure 2025 (18 pages; text in `cycladic_brochure.pdf.txt`)
- `cycladic_av.pdf` — Museum of Cycladic Art audiovisual and technical equipment per space (2 pages; text in `cycladic_av.pdf.txt`)

## Text extractions

Every HTML capture has a sibling `*.html.txt` produced by the local `extract.py`; PDFs have `*.pdf.txt` produced under `uv run --with pypdf`. The `fetch_status.txt` file is the append-only status log from the five fetch rounds.
