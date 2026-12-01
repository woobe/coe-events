# Boston 2027 — capture index

Access date for every source: **2026-12-01**. Files are saved in this directory; `.txt` files are local plain-text extractions of the sibling `.html` or `.pdf` capture, not a second source.

Direct curl captures used a desktop browser user agent. Pages that returned a WAF challenge (bpl.org) or HTTP 403 (mass.gov) were read through the r.jina.ai reader; those captures are named `*_jina.txt` and the reader is recorded in the row.

## Cited captures

| file | source URL | what it evidences |
|---|---|---|
| `afh_event_venue.html` | https://www.afhboston.org/event-venue | Artists For Humanity EpiCenter event venue |
| `armory_cafe.html` | https://artsatthearmory.org/spaces/cafe/ | Arts at the Armory — ROOTED Café space page |
| `armory_faq.html` | https://artsatthearmory.org/venue-rental/rental-faqs/ | Armory rental FAQ (capacity, food, alcohol, AV) |
| `armory_getting_here.html` | https://artsatthearmory.org/contact-us/getting-here/ | Armory Getting Here (Davis Square, Magoun Square) |
| `armory_mezzanine.html` | https://artsatthearmory.org/venue-rental/mezzanine/ | Armory Mezzanine page |
| `armory_performance.html` | https://artsatthearmory.org/venue-rental/performance-hall/ | Armory Performance Hall page |
| `armory_private.html` | https://artsatthearmory.org/venue-rental/private-rentals/ | Armory private rentals page |
| `armory_rental.html` | https://artsatthearmory.org/venue-rental/ | Armory venue rental landing page |
| `bpl_central_location_jina.txt` | https://www.bpl.org/locations/central/ | BPL Central Library location and hours (reader capture) |
| `bpl_community_rooms_jina.txt` | https://www.bpl.org/community-rooms/ | BPL community rooms (r.jina.ai reader capture; bpl.org blocks curl with an AWS WAF challenge) |
| `bpl_conference_rooms_jina.txt` | https://www.bpl.org/conference-room-rentals/ | BPL conference room rentals (reader capture) |
| `bpl_pricing_2020.pdf` | https://d4804za1f1gw.cloudfront.net/wp-content/uploads/sites/30/2020/02/10114843/Conference-Rental-Pricing-January-2020.pdf | BPL Conference Room Pricing Guide, January 2020 |
| `bpl_private_events_jina.txt` | https://www.bpl.org/private-event-space-rental/ | BPL private event space rental (reader capture) |
| `bpl_reservable_jina.txt` | https://www.bpl.org/reservable-community-spaces/ | BPL reservable community spaces (reader capture) |
| `cambridge_community_space_inventory.pdf` | https://www.cambridgema.gov/-/media/files/cdd/planning/neighborhoods/communityspaceinventory/communityspaceinventory_20260309.pdf | Cambridge Public Spaces Inventory (March 2026) |
| `cambridgefoundry_performance.html` | https://cambridgefoundry.org/performance-rentals | The Foundry performance rentals ($75/hr) |
| `cambridgefoundry_program.html` | https://cambridgefoundry.org/program-rentals | The Foundry program rentals and room list |
| `cambridgefoundry_redmulti.html` | https://cambridgefoundry.org/rooms/red-multi-room | The Foundry Red Multi Room (capacity 100, ceiling projector) |
| `cambridgefoundry_rentals.html` | https://cambridgefoundry.org/event-rentals | The Foundry event rentals ($300/hr small events; transit directions naming Kendall/MIT Red Line 0.4 mi and Lechmere Green Line 0.5 mi) |
| `cambridgefoundry_reserve.html` | https://cambridgefoundry.org/reserve-space | The Foundry reserve-space page |
| `camcc_rent.html` | https://www.cambridgecc.org/rent-space.html | Cambridge Community Center rent space |
| `ccae_rentals.html` | https://ccae.org/about/rentals | Cambridge Center for Adult Education space rentals |
| `cic_boston_meeting.html` | https://cic.com/boston/meeting-rooms/ | CIC Boston 50 Milk Street meeting rooms and event spaces |
| `cic_cambridge_meeting.html` | https://cic.com/cambridge/meeting-rooms/ | CIC Cambridge meeting rooms (Kendall Red Line statement) |
| `cic_cambridge_spaces.html` | https://cic.com/cambridge/events-spaces/ | CIC Cambridge event spaces (Venture Café, Mosaic, Santo Domingo capacities) |
| `claim_abcc_special_jina.txt` | https://www.mass.gov/info-details/apply-for-a-special-license-or-permit-abcc | Mass.gov ABCC one-day special permit (reader capture; mass.gov returns 403 to curl) |
| `claim_boston_one_day.html` | https://www.boston.gov/permitting/permits/special-one-day-alcohol-license | Boston Special One-Day Alcohol License ($75/$150 per day, three weeks) |
| `claim_boston_language_access.html` | https://www.boston.gov/departments/language-and-communications-access | City of Boston Office of Language and Communication Access (OLCA), 2016 ordinance and 2022 amendment |
| `claim_boston_language_services.html` | https://www.boston.gov/departments/language-and-communications-access/language-access-information-and-services | City language-access services, including the no-cost interpretation/translation sentence used in the store's language claim |
| `claim_boston_temp_food.pdf` | https://www.boston.gov/sites/default/files/file/document_files/2018/08/temporary_food_permit.pdf | Boston Temporary Food Service Application ($30 first day, $5 consecutive) |
| `cmac_venue.html` | https://multiculturalartscenter.org/venue | Multicultural Arts Center venue rental (theater, gallery, rates) |
| `comm_aitinkerers.html` | https://boston.aitinkerers.org/ | AI Tinkerers Boston |
| `comm_bba.html` | https://bostonblockchain.org/ | Boston Blockchain Association |
| `comm_bcbb.html` | https://www.meetup.com/boston-computational-biology-and-bioinformatics-meetup/ | Boston Computational Biology and Bioinformatics Meetup |
| `comm_bitdevs.html` | https://bostonbitdevs.org/ | Boston BitDevs |
| `comm_cambridgebiotech.html` | https://www.cambridgebiotechclub.org/ | Cambridge Biotech Club |
| `comm_cryptomondays_luma.html` | https://luma.com/cmboston | CryptoMondays Boston Luma calendar |
| `comm_ffmeetup.html` | https://bostonffmeetup.com/ | Boston Founder Funder Meetup |
| `comm_hdsi.html` | https://datascience.harvard.edu/ | Harvard Data Science Initiative |
| `comm_lfdt.html` | https://www.meetup.com/lfdt-boston | LFDT Boston (Hyperledger) Meetup |
| `comm_pydata.html` | https://boston.pydata.org/ | PyData Boston |
| `comm_sloan.html` | https://sloangroups.mit.edu/aiml/home/ | MIT Sloan AI and ML Club |
| `comm_startupbos.html` | https://www.startupbos.org/ | Startup Boston |
| `cpub_library_rooms.html` | https://www.cambridgema.gov/Departments/cambridgepubliclibrary/iwantto/bookaroomatalibrary | Cambridge Public Library book-a-room rules |
| `districthall_eventbookings.html` | https://districthallboston.org/eventbookings/ | District Hall event bookings |
| `districthall_host.html` | https://districthallboston.org/host-an-event/ | District Hall booking page (Assembly, bays, Lounge, pricing) |
| `districthall_meetingbookings.html` | https://districthallboston.org/meetingbookings/ | District Hall meeting bookings (Lounge, pods, Assembly) |
| `event_aiweek.html` | https://aiweek.boston/ | Boston AI Week 2027 dates |
| `event_animeboston_jina.txt` | https://www.animeboston.com/ | Anime Boston 2027 (reader capture; the site returns 403 to curl) |
| `event_emtech.html` | https://www.technologyreview.com/all-events/ | MIT Technology Review all events |
| `event_emtech_ai.html` | https://event.technologyreview.com/emtech-ai-2027 | EmTech AI 2027, MIT campus, 11-13 May 2027 |
| `event_fintech.html` | https://bostonfintechweek.org/ | Boston Fintech Week (2026 dates only; no 2027 day) |
| `event_hocr.html` | https://hocr.org/ | Head Of The Charles Regatta, 22-24 October 2027 |
| `event_marathon.html` | https://www.baa.org/races/boston-marathon/ | Boston Marathon, 19 April 2027 |
| `event_pax.html` | https://east.paxsite.com/ | PAX East 2027, 22-25 April 2027 |
| `hampshirehouse_faq.html` | https://www.hampshirehouse.com/faq/ | Hampshire House private-events FAQ (floor capacities, address) |
| `hampshirehouse_home.html` | https://www.hampshirehouse.com/ | Hampshire House home |
| `impacthub_home.html` | https://boston.impacthub.net/ | Impact Hub Boston ('New location coming soon!') |
| `mit_samberg_fees.pdf` | https://scheduling.mit.edu/static/samberg-use-fees.pdf | MIT Samberg Conference Center room rates |
| `mit_samberg_fees.txt` | https://scheduling.mit.edu/static/samberg-use-fees.pdf | Plain-text extraction of the Samberg fee schedule (Conference I 1,830 NSF; $725 External Day; $600 half-day / $1,000 full-day F&B minimum) |
| `msnerd_conference.html` | https://microsoftnewengland.com/conference-center/ | Microsoft New England conference center (free-use policy) |
| `npc_home.html` | https://tsne.org/the-nonprofit-center/ | The NonProfit Center (rooms, rates, South Station) |
| `somerville_library_room.html` | https://somervillepubliclibrary.org/how-do-i/reserve-a-room/ | Somerville Public Library reserve-a-room (closures until 19 Jan 2027) |
| `workbar_backbay.html` | https://www.workbar.com/locations/back-bay | Workbar Back Bay address (399 Boylston Street) and Arlington T Station, Green Line, 0.2 miles |
| `workbar_event2.html` | https://www.workbar.com/event-space-rental | Workbar event space rentals ($250/hr, 20-100 people) |

## Files without a cited source

Probe, duplicate or blocked-fetch files kept for audit. They are not used as a record's source:

- `armory_rental.err`
- `armory_rentals.html`
- `bpl_community_rooms.err`
- `bpl_community_rooms.html`
- `bpl_cr.err`
- `bpl_event_spaces.html`
- `build_index.py`
- `build_sidecars.py`
- `build_venues.py`
- `cac_space.html`
- `cic_boston_spaces.html`
- `claim_abcc_special.html`
- `claim_boston_temp_food_jina.txt`
- `cmac_home.html`
- `cmac_tech.html`
- `comm_bostonfintech.html`
- `comm_cryptomondays.html`
- `districthall_wpi.html`
- `event_animeboston.html`
- `event_bookfest.html`
- `hampshirehouse_events.html`
- `hil_event.html`
- `htmltext.py`
- `massrobotics_event.html`
- `msnerd_home.html`
- `nerd_home.html`
- `nonprofitcenter_rentals.html`
- `somerville_library_rooms.html`
- `workbar_event.html`

## Geocoder responses

`geo/` holds the US Census Bureau geocoder response for every Boston and Cambridge address used in `venues.raw.json`, plus the rejected CIC Cambridge queries (`ciccam.json`, `ciccam2.json`) that resolve to the wrong Broadway and are recorded as a gap. Photon (photon.komoot.io) was unreachable from this host at access, so the Census geocoder is the coordinate source. For the store build on 2026-12-01 Photon was reachable again: `geo/photon_cic.json` is its One Broadway building record (OSM way 141434940, postcode 02142), used only for the three CIC Cambridge rooms whose Census query failed.

