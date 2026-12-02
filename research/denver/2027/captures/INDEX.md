# Capture index - Denver 2027

Every file was fetched on 2026-12-02 with `curl -L` and a desktop browser user agent. HTML files have a sibling `.txt` produced by a local text extractor; PDFs have a sibling `.pdf.txt` produced with pypdf. The `.txt` files are reading aids, never the evidence: quotes in the records are checked against the saved HTML/PDF.

## Venue sources (HTTP 200 unless noted)

- `dpr_room_inventory.pdf` - https://www.denvergov.org/files/assets/public/v/2/parks-and-recreation/documents/rentals-amp-permits/inventorylist_recreationcenterrooms.pdf - Recreation Center Room Inventory (PDF)
- `dpr_rec_rentals.html` - https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Parks-Recreation/Recreation-Centers-Pools/Activities/Recreation-Center-Rentals/Recreation-Center-Room-Rentals - Recreation Center Room Rentals - City and County of Denver
- `rc_highland.html` - https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Parks-Recreation/Recreation-Centers-Pools/Recreation-Centers/Highland-Recreation-Center - Highland Recreation Center
- `rc_glenarm.html` - https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Parks-Recreation/Recreation-Centers-Pools/Recreation-Centers/Glenarm-Recreation-Center - Glenarm Recreation Center
- `rc_laalma.html` - https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Parks-Recreation/Recreation-Centers-Pools/Recreation-Centers/La-Alma-Recreation-Center - La Alma Recreation Center
- `rc_carlamadison.html` - https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Parks-Recreation/Recreation-Centers-Pools/Recreation-Centers/Carla-Madison-Recreation-Center - Carla Madison Recreation Center
- `rc_plattpark.html` - https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Parks-Recreation/Recreation-Centers-Pools/Recreation-Centers/Platt-Park-Recreation-Center - Platt Park Recreation Center
- `rc_scheitler.html` - https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Parks-Recreation/Recreation-Centers-Pools/Recreation-Centers/Scheitler-Recreation-Center - Scheitler Recreation Center
- `rc_barnum.html` - https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Parks-Recreation/Recreation-Centers-Pools/Recreation-Centers/Barnum-Recreation-Center - Barnum Recreation Center
- `alliance_spaces.html` - https://www.thealliancecenter.org/event-spaces - Events | Book Your Event Now - The Alliance Center
- `hc_daytime.pdf` - https://pricing-sheets.s3.amazonaws.com/concierge/19463-671a6b69-f7ec-4cb2-87be-7f973e030b87.pdf - History Colorado Center Daytime and Evening Rates
- `mcnichols_rates.html` - https://www.mcnicholsbuilding.com/private-events-rentals/capacity-and-rates - Capacity and Rates | McNichols Civic Center Building
- `dpl_event_rental_2026.pdf` - https://www.denverlibrary.org/sites/dplorg/files/Accessible%20PDFs/Event%20Rental/Accessible_DPL_Event%20Rental%20Guide%202026.pdf - Denver Public Library Central Library Event Rental Guide 2026
- `t_denverlib.html` - https://www.denverlibrary.org/meeting-spaces - Meeting Spaces | Denver Public Library
- `redline_rental.html` - https://www.redlineart.org/event-rental - Event Rentals - RedLine Contemporary Art Center
- `thrive_cc.html` - https://thriveworkplace.com/locations/cherry-creek/ - Cherry Creek coworking and meeting rooms - Thrive Workplace
- `milehigh.html` - https://www.milehighstation.com/ - Mile High Station - Denver event venue
- `posner_rental.html` - https://posnercenter.org/space-rental/ - Posner Center - Event Space Rental
- `posner_pricing_2026.pdf` - https://posnercenter.org/wp-content/uploads/2026/03/Space-Rental-Policies-Pricing1_REVISED_2026.pdf - Posner Center - Space Rental Policies and Pricing 2026
- `industryrino.html` - https://industryrinostation.com/ - INDUSTRY RiNo Station
- `bindery.html` - https://thebinderydenver.com/events - The Bindery - private events
- `com_denverai.html` - https://www.meetup.com/meetup-group-zpqvmxup/ - Denver AI Group | Meetup
- `com_denverml.html` - https://www.meetup.com/denverml/ - Denver AI and Machine Learning Group | Meetup
- `com_datadudes.html` - https://www.meetup.com/denver-data-dudes-dudettes/ - Denver Data Dudes and Dudettes | Meetup
- `com_datadialogues.html` - https://www.meetup.com/data-science-dtc/ - Denver Data Dialogues | Meetup
- `com_pydata.html` - https://www.meetup.com/pydata-denver/ - PyData Denver | Meetup
- `com_denverpython.html` - https://www.meetup.com/denverpython/ - Denver Python Users Group | Meetup
- `com_aiden.html` - https://luma.com/ldfe9s74 - AIDEN (A.I. Denver) - Luma
- `com_aaif.html` - https://luma.com/edj6zkr8 - AAIF Community Denver - Luma
- `com_rmaiig.html` - https://rmaiig.org/ - Rocky Mountain AI Interest Group
- `com_thespace.html` - https://luma.com/the-space-events - The Space - Event Calendar - Luma
- `ethdenver.html` - https://ethdenver.com/ - ETHDenver 10
- `fanexpo.html` - https://fanexpohq.com/fanexpodenver/ - FAN EXPO Denver
- `mira_home.html` - https://miragather.com/ - Mira - global event list (home)
- `mira_side.html` - https://miragather.com/?tab=side - Mira - side events tab
- `mira_ai.html` - https://miragather.com/ai - Mira - AI events
- `aitinkerers_denver.html` - https://aitinkerers.org/ - AI Tinkerers - global site (denver subdomain redirects here)
- `luma_deai.html` - https://luma.com/decentralized_ai_events?period=past - Decentralized AI Days calendar - Luma (past)
- `denverstartupweek.html` - https://www.denverstartupweek.org/ - Colorado Startup Week

## Failed or blocked lanes (recorded, not used)

- `https://www.denverlibrary.org/private-events` - 404 - The Event Rental Guide was reached from the Meeting Spaces page instead.
- `https://www.historycolorado.org/rental` - 404 - The rate sheet was reached from a search result; the PDF URL is saved as hc_daytime.pdf.
- `https://www.historycolorado.org/sites/default/files/media/document/2025/25VenueRental_FA+(Updated+12.25)_0.pdf` - 404 - Superseded by the daytime/evening rate sheet that was captured.
- `https://www.redlineart.org/rentals and /space-rental` - 404 - /event-rental captured.
- `https://greenspaces.com/denver/` - no connection (000) - No Green Spaces record.
- `https://www.officeevolution.com/locations/denver-tech-center/ and /cherry-creek/` - 504 / timeout - No DTC coworking record.
- `https://www.wework.com/cities/denver--CO` - 403 - No WeWork record.
- `https://www.industriousoffice.com/locations/co/denver` - 404 - No Industrious record.
- `https://www.thecrawfordhotel.com/meetings` - 404 - No Union Station hotel record.
- `https://www.unionstationindenver.com/events` - 404 - No Union Station record.
- `https://www.thesourcehotel.com/meetings and https://www.dairyblock.com/private-events` - 404 - No Source or Dairy Block record.
- `https://claytonmembersclub.com/events and https://www.denvercentralmarket.com/events` - no connection (000) - No Cherry Creek club or market record.
- `https://www.denvercomiccon.com/, https://www.greatamericanbeerfestival.com/, https://www.denvermarchpowwow.org/` - no connection (000) - No 2027 date captured.
- `https://finai.events/banking/` - 403 - FinAi Banking Summit cannot be organiser-verified; not recorded.
- `https://aitinkerers.org/all_cities` - 403 - Denver chapter check used denver.aitinkerers.org, which redirects to the global site; the global page shows no Denver city entry.
- `https://dvl.colorado.gov/liquor` - DNS failure - No Colorado Liquor Enforcement Division page; no state fee cited.
- `US Census Geocoder - Mile High Station (2027 W Colfax Ave)` - no match, 3 attempts - Pin marked unsourced; the near match to 2027 E Colfax Ave is not used.

## Coordinates

`geo/` holds one saved US Census Geocoder response per address query plus `summary.json` (14 queries: 13 matched, 1 no match, plus 3 further Mile High Station variants that all failed). `geo/milehigh_attempt2.json` is the near match to 2027 E Colfax Ave that is **not** used.

## Event-source lanes

- `mira_home.html`, `mira_side.html`, `mira_ai.html` - JavaScript pages; two Denver 2027 rows were read from the saved page's embedded JSON and written to `mira_denver_2027.jsonl`.
- `aitinkerers_denver.html` - `denver.aitinkerers.org` redirects to the global site; no Denver chapter.
- `luma_deai.html` - the past Decentralized AI Days calendar; the saved page contains no occurrence of "Denver".
