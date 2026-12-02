# Melbourne 2027 - capture index

Access date for every source: **2026-12-02**. Files are saved in this directory. `.txt` files are local plain-text extractions of the sibling `.html` or `.pdf` capture, not a second source. City of Melbourne pages are headless-Chromium renders because the site serves an AWS WAF challenge to plain requests; Yarra pages are direct fetches. `geo/` holds one saved OpenStreetMap Nominatim response per address query.

The directory also contains working files from an earlier interrupted pass (`acmi_hire.md`, `christie_*.md`, `cliftons_*.md`, `carlton_nlc_hire.md`, `collingwood_nh_hire.md`, `com_*.md` duplicates). They informed the discovery log but are not cited by any record and are not part of the evidence set.

## City of Melbourne

- `mel_libraries_summary.html` - https://www.melbourne.vic.gov.au/libraries-hubs-bookable-spaces-summary - capacity, AV and commercial hourly cost for every bookable library and hub room
- `com_hubs.html` - https://www.melbourne.vic.gov.au/community-hubs-spaces-for-hire - hub and room index, neighbourhood and capacity bands
- `mel_multicultural_hub.html` - https://www.melbourne.vic.gov.au/multicultural-hub - room list, capacities, 9am-9pm booking window, equipment hire rates
- `com_city-library-majorca-room.html` - https://www.melbourne.vic.gov.au/facility/city-library-majorca-room - 60 seats, $69.80/hour, 9.30am-6.30pm Mon-Wed, projector, Flinders Street Station
- `com_multicultural-hub-orange-room.html` - https://www.melbourne.vic.gov.au/facility/multicultural-hub-orange-room - capacity conflict 50 vs 70, $25/$35/$50 tiers, free wi-fi, QVM tram stop 7
- `com_multicultural-hub-red-room.html` - https://www.melbourne.vic.gov.au/facility/multicultural-hub-red-room - 50 (120 combined), same tiers, free wi-fi
- `com_multicultural-hub-green-room.html` - https://www.melbourne.vic.gov.au/facility/multicultural-hub-green-room - 50, same tiers, free wi-fi
- `com_multicultural-hub-purple-room.html` - https://www.melbourne.vic.gov.au/facility/multicultural-hub-purple-room - 70, $30/$50/$75 tiers, free wi-fi
- `com_narrm-ngarrgu-multipurpose-room.html` - https://www.melbourne.vic.gov.au/facility/narrm-ngarrgu-multipurpose-room - 10 people, $41.20/hour, 10am-6.30pm Mon-Thu, projector and screen
- `com_boyd-assembly-hall.html` - https://www.melbourne.vic.gov.au/facility/boyd-assembly-hall - 60 seated/70 standing, $69.80/hour, 7am-10pm, projector/mics, tram 12 stop 126
- `com_library-at-the-dock-activity-room.html` - https://www.melbourne.vic.gov.au/facility/library-at-the-dock-activity-room - 40 people, $69.80/hour, 70-inch screen, tram 48/11 stop D18 and Southern Cross
- `com_library-at-the-dock-performance-space.html` - https://www.melbourne.vic.gov.au/facility/library-at-the-dock-performance-space - 120 people, $158.50/hour, control desk, 1080p projector, 130-inch screen
- `com_community-hub-at-the-dock-multipurpose-room.html` - https://www.melbourne.vic.gov.au/facility/community-hub-at-the-dock-multipurpose-room - 120 people, $122.50/hour, two 130-inch screens, lectern mics, hearing loop
- `com_kathleen-syme-multipurpose-room-1.html` - https://www.melbourne.vic.gov.au/facility/kathleen-syme-multipurpose-room-1 - 56 theatre, $69.80/hour, 7am-10pm, projector and hearing loop
- `com_kathleen-syme-multipurpose-room-2.html` - https://www.melbourne.vic.gov.au/facility/kathleen-syme-multipurpose-room-2 - 30 seated/50 standing, $69.80/hour
- `com_east-melbourne-library-large-meeting-room.html` - https://www.melbourne.vic.gov.au/facility/east-melbourne-library-large-meeting-room - 50 seated/60 standing, $69.80/hour, free wifi, access only after 6pm

## Yarra City Council

- `yarra_fees.html` - https://www.yarracity.vic.gov.au/things-to-do/community-centres-and-venues/venues-and-events-fees-and-charges - rate card per room class, effective to 30 June 2027
- `yarra_find_venue.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue - venue index and standing-capacity table
- `yarra_collingwood-library-meeting-room.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/collingwood-library-meeting-room - 60 people, $44/hour, 8am-11pm, projector and screen, alcohol not permitted, near Collingwood station
- `yarra_fitzroy-town-hall.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/fitzroy-town-hall - 300 theatre, $330/hour, no accessible wifi, external caterer, temporary limited licence
- `yarra_reading-room.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/reading-room - 100 cocktail, $330/hour, external caterer, temporary limited licence
- `yarra_djerring-centre.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/djerring-centre - 100 people, 55 chairs, $88/hour, outside business hours only
- `yarra_collingwood-town-hall.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/collingwood-town-hall - 500 theatre, $330/hour, no accessible wifi, near Collingwood station
- `yarra_connie-benn-centre-community-room.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/connie-benn-centre-community-room - 20 people, 9am-5pm, wifi, no printed price
- `yarra_fitzroy-library-meeting-room-1.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/fitzroy-library-meeting-room-1 - 30 people, $44/hour, 8am-11pm, alcohol not permitted
- `yarra_richmond-library-meeting-room.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/richmond-library-meeting-room - 50 people, $44/hour, screen and speakers, alcohol not permitted
- `yarra_richmond-senior-citizens-centre.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/richmond-senior-citizens-centre - 50 people, $79/hour, external caterer, temporary limited licence
- `yarra_richmond-town-hall.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/richmond-town-hall - 200 people, $330/hour, in-built screens, no accessible wifi
- `yarra_jack-dyer-community-room.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/jack-dyer-community-room - 100 people, $88/hour, screen, no wifi
- `yarra_loughnan-hall.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/loughnan-hall - 100 people, $79/hour, conflicting Friday-Saturday finish times
- `yarra_richmond-theatrette.html` - https://www.yarracity.vic.gov.au/things-to-do/find-a-venue/richmond-theatrette - 80 theatre/120 cocktail, $83/hour and $913 day rate

## Communities

- `comm_ai_devs.html` - https://www.meetup.com/melbourne-ai-developers-group/ - 5,069 members, 8 December 2026 event, co-host and venue-sponsor language
- `comm_mlai.html` - https://www.meetup.com/machine-learning-ai-meetup/ - 13,736 members, monthly talks, January-March 2027 listings
- `comm_genai_devs.html` - https://www.meetup.com/genai-for-developers/ - 1,713 members, six-week cadence, October and November 2026 events at Community Hub at The Dock
- `comm_gdg.html` - https://gdg.community.dev/gdg-melbourne/ - 1,112 members, monthly, catering provided, December 2026 event
- `comm_ai_enthusiasts.html` - https://www.meetup.com/melbourne-ai-enthusiasts/ - 1,847 members, June 2026 event, nothing since
- `comm_aitinkerers.html` - https://melbourne.aitinkerers.org/ - one recent event (10 December 2025), none scheduled
- `comm_ausblockchain.html` - https://luma.com/2ie8qq06 - Aus Blockchain & AI Network Melbourne, 9 June 2026, 452 Flinders Street
- `comm_eth_melb.html` - https://www.meetup.com/ethereum-melbourne/ - 358 members, private, monthly Wednesday cadence
- `comm_mlops.html` - https://www.meetup.com/melbourne-mlops-community1/ - 2,182 members, no public event list
- `comm_pydata.html` - https://www.meetup.com/pydata-melbourne/ - 204 members, "just getting started"
- `comm_blockchain_melb.html` - https://www.meetup.com/blockchainmelbourne/ - 3,328 members, last event 6 March 2024
- `comm_startupgrind.html` - https://www.meetup.com/startup-grind-melbourne/ - 3,577 members, last event 12 December 2023
- `comm_melb_startups.html` - https://www.meetup.com/melbourne-startups/ - 2,046 members, last event 12 December 2023

## 2027 events

- `ev_aisummit_2027.html` - https://australia.theaisummit.com/attendees - 23-25 August 2027, MCEC
- `ev_enterpriseai_2027.html` - https://www.enterpriseaiglobal.com/melbourne/overview - 18 March 2027, MCEC
- `ev_dataengbytes_2027.html` - https://dataengbytes.com/2027/melbourne/ - 12 October 2027, venue TBA
- `ev_opensummit_2027.html` - https://opensummit.ai/melbourne - 13 May 2027, Melbourne Town Hall
- `ev_mbs_ai_2027.html` - https://mbs.edu/events/2027-02-16-ai-leadership-conference - 16 February 2027, Victory Room, Marvel Stadium
- `ev_ao_2027.html` - https://ausopen.com/articles/news/australian-open-2027-dates-announced - 10-31 January 2027, Melbourne Park
- `ev_agp_2027.html` - https://www.grandprix.com.au/en/news/4577322/formula-1-australian-grand-prix-2027-dates-confirmed-with-debut-of-sprint-race - 1-4 April 2027, Albert Park
- `ev_comedy_2027.html` - https://www.comedyfestival.com.au/news/first-highlights-announced-for-the-2027-melbourne-international-comedy-festival/ - 24 March-18 April 2027
- `ev_afl_2027.html` - https://www.afl.com.au/news/1636515/afl-2027-fixture-statement - Grand Final Saturday 2 October 2027

## Holidays, liquor, FX, closed venue

- `biz_holidays_2027.html` - https://business.vic.gov.au/business-information/public-holidays/victorian-public-holidays-2027 - Victorian 2027 public-holiday table, Melbourne Cup 2 November, AFL Friday subject to schedule
- `vic_school_terms.html` - https://www.vic.gov.au/school-term-dates-and-holidays-victoria - 2027 Victorian school terms
- `whatson_gf_2027.html` - https://whatson.melbourne.vic.gov.au/article/whats-open-on-the-grand-final-public-holiday-long-weekend - public holiday Friday 1 October, Grand Final Saturday 2 October 2027
- `mcv_calendar_2027.pdf` - https://www.mcv.vic.gov.au/sites/default/files/2026-09/MCV_2027_Calendar.pdf - corroborating 2027 calendar printing AFL Grand Final public holiday Friday 1 October and Melbourne Cup Tuesday 2 November
- `vic_temp_liquor.html` - https://www.vic.gov.au/apply-temporary-limited-liquor-licence - Victorian temporary limited liquor licence route
- `ecb_fx.xml` - https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml - ECB reference rates, reference date 2026-12-01
- `closed_ybf.html` - https://www.smartcompany.com.au/startupsmart/ybf-tech-hub-administration/ - YBF Ventures in liquidation, November 2021

## Coordinates

- `geo/<slug>.json` - one saved https://nominatim.openstreetmap.org/search response per venue address. 26 responses are used by this bundle; six addresses needed a broader retry query. The folder also holds responses from the earlier interrupted pass for venues this bundle does not cite.
