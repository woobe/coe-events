#!/usr/bin/env python3
"""Generate captures/INDEX.md from files on disk plus a URL map."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ACCESS = "2026-12-01"

MAP = {
 "afh_event_venue.html": ("https://www.afhboston.org/event-venue", "Artists For Humanity EpiCenter event venue"),
 "armory_cafe.html": ("https://artsatthearmory.org/spaces/cafe/", "Arts at the Armory — ROOTED Café space page"),
 "armory_faq.html": ("https://artsatthearmory.org/venue-rental/rental-faqs/", "Armory rental FAQ (capacity, food, alcohol, AV)"),
 "armory_getting_here.html": ("https://artsatthearmory.org/contact-us/getting-here/", "Armory Getting Here (Davis Square, Magoun Square)"),
 "armory_mezzanine.html": ("https://artsatthearmory.org/venue-rental/mezzanine/", "Armory Mezzanine page"),
 "armory_performance.html": ("https://artsatthearmory.org/venue-rental/performance-hall/", "Armory Performance Hall page"),
 "armory_private.html": ("https://artsatthearmory.org/venue-rental/private-rentals/", "Armory private rentals page"),
 "armory_rental.html": ("https://artsatthearmory.org/venue-rental/", "Armory venue rental landing page"),
 "bpl_community_rooms_jina.txt": ("https://www.bpl.org/community-rooms/", "BPL community rooms (r.jina.ai reader capture; bpl.org blocks curl with an AWS WAF challenge)"),
 "bpl_central_location_jina.txt": ("https://www.bpl.org/locations/central/", "BPL Central Library location and hours (reader capture)"),
 "bpl_conference_rooms_jina.txt": ("https://www.bpl.org/conference-room-rentals/", "BPL conference room rentals (reader capture)"),
 "bpl_private_events_jina.txt": ("https://www.bpl.org/private-event-space-rental/", "BPL private event space rental (reader capture)"),
 "bpl_reservable_jina.txt": ("https://www.bpl.org/reservable-community-spaces/", "BPL reservable community spaces (reader capture)"),
 "bpl_pricing_2020.pdf": ("https://d4804za1f1gw.cloudfront.net/wp-content/uploads/sites/30/2020/02/10114843/Conference-Rental-Pricing-January-2020.pdf", "BPL Conference Room Pricing Guide, January 2020"),
 "cambridge_community_space_inventory.pdf": ("https://www.cambridgema.gov/-/media/files/cdd/planning/neighborhoods/communityspaceinventory/communityspaceinventory_20260309.pdf", "Cambridge Public Spaces Inventory (March 2026)"),
 "cambridgefoundry_performance.html": ("https://cambridgefoundry.org/performance-rentals", "The Foundry performance rentals ($75/hr)"),
 "cambridgefoundry_program.html": ("https://cambridgefoundry.org/program-rentals", "The Foundry program rentals and room list"),
 "cambridgefoundry_redmulti.html": ("https://cambridgefoundry.org/rooms/red-multi-room", "The Foundry Red Multi Room (capacity 100, ceiling projector)"),
 "cambridgefoundry_rentals.html": ("https://cambridgefoundry.org/event-rentals", "The Foundry event rentals ($300/hr small events)"),
 "cambridgefoundry_reserve.html": ("https://cambridgefoundry.org/reserve-space", "The Foundry reserve-space page"),
 "camcc_rent.html": ("https://www.cambridgecc.org/rent-space.html", "Cambridge Community Center rent space"),
 "ccae_rentals.html": ("https://ccae.org/about/rentals", "Cambridge Center for Adult Education space rentals"),
 "cic_boston_meeting.html": ("https://cic.com/boston/meeting-rooms/", "CIC Boston 50 Milk Street meeting rooms and event spaces"),
 "cic_cambridge_meeting.html": ("https://cic.com/cambridge/meeting-rooms/", "CIC Cambridge meeting rooms (Kendall Red Line statement)"),
 "cic_cambridge_spaces.html": ("https://cic.com/cambridge/events-spaces/", "CIC Cambridge event spaces (Venture Café, Mosaic, Santo Domingo capacities)"),
 "claim_abcc_special_jina.txt": ("https://www.mass.gov/info-details/apply-for-a-special-license-or-permit-abcc", "Mass.gov ABCC one-day special permit (reader capture; mass.gov returns 403 to curl)"),
 "claim_boston_one_day.html": ("https://www.boston.gov/permitting/permits/special-one-day-alcohol-license", "Boston Special One-Day Alcohol License ($75/$150 per day, three weeks)"),
 "claim_boston_temp_food.pdf": ("https://www.boston.gov/sites/default/files/file/document_files/2018/08/temporary_food_permit.pdf", "Boston Temporary Food Service Application ($30 first day, $5 consecutive)"),
 "cmac_venue.html": ("https://multiculturalartscenter.org/venue", "Multicultural Arts Center venue rental (theater, gallery, rates)"),
 "comm_aitinkerers.html": ("https://boston.aitinkerers.org/", "AI Tinkerers Boston"),
 "comm_bba.html": ("https://bostonblockchain.org/", "Boston Blockchain Association"),
 "comm_bcbb.html": ("https://www.meetup.com/boston-computational-biology-and-bioinformatics-meetup/", "Boston Computational Biology and Bioinformatics Meetup"),
 "comm_bitdevs.html": ("https://bostonbitdevs.org/", "Boston BitDevs"),
 "comm_cambridgebiotech.html": ("https://www.cambridgebiotechclub.org/", "Cambridge Biotech Club"),
 "comm_cryptomondays_luma.html": ("https://luma.com/cmboston", "CryptoMondays Boston Luma calendar"),
 "comm_ffmeetup.html": ("https://bostonffmeetup.com/", "Boston Founder Funder Meetup"),
 "comm_hdsi.html": ("https://datascience.harvard.edu/", "Harvard Data Science Initiative"),
 "comm_lfdt.html": ("https://www.meetup.com/lfdt-boston", "LFDT Boston (Hyperledger) Meetup"),
 "comm_pydata.html": ("https://boston.pydata.org/", "PyData Boston"),
 "comm_sloan.html": ("https://sloangroups.mit.edu/aiml/home/", "MIT Sloan AI and ML Club"),
 "comm_startupbos.html": ("https://www.startupbos.org/", "Startup Boston"),
 "cpub_library_rooms.html": ("https://www.cambridgema.gov/Departments/cambridgepubliclibrary/iwantto/bookaroomatalibrary", "Cambridge Public Library book-a-room rules"),
 "districthall_host.html": ("https://districthallboston.org/host-an-event/", "District Hall booking page (Assembly, bays, Lounge, pricing)"),
 "districthall_meetingbookings.html": ("https://districthallboston.org/meetingbookings/", "District Hall meeting bookings (Lounge, pods, Assembly)"),
 "districthall_eventbookings.html": ("https://districthallboston.org/eventbookings/", "District Hall event bookings"),
 "event_aiweek.html": ("https://aiweek.boston/", "Boston AI Week 2027 dates"),
 "event_animeboston_jina.txt": ("https://www.animeboston.com/", "Anime Boston 2027 (reader capture; the site returns 403 to curl)"),
 "event_emtech_ai.html": ("https://event.technologyreview.com/emtech-ai-2027", "EmTech AI 2027, MIT campus, 11-13 May 2027"),
 "event_hocr.html": ("https://hocr.org/", "Head Of The Charles Regatta, 22-24 October 2027"),
 "event_marathon.html": ("https://www.baa.org/races/boston-marathon/", "Boston Marathon, 19 April 2027"),
 "event_pax.html": ("https://east.paxsite.com/", "PAX East 2027, 22-25 April 2027"),
 "event_fintech.html": ("https://bostonfintechweek.org/", "Boston Fintech Week (2026 dates only; no 2027 day)"),
 "event_emtech.html": ("https://www.technologyreview.com/all-events/", "MIT Technology Review all events"),
 "hampshirehouse_faq.html": ("https://www.hampshirehouse.com/faq/", "Hampshire House private-events FAQ (floor capacities, address)"),
 "hampshirehouse_home.html": ("https://www.hampshirehouse.com/", "Hampshire House home"),
 "impacthub_home.html": ("https://boston.impacthub.net/", "Impact Hub Boston ('New location coming soon!')"),
 "mit_samberg_fees.pdf": ("https://scheduling.mit.edu/static/samberg-use-fees.pdf", "MIT Samberg Conference Center room rates"),
 "msnerd_conference.html": ("https://microsoftnewengland.com/conference-center/", "Microsoft New England conference center (free-use policy)"),
 "npc_home.html": ("https://tsne.org/the-nonprofit-center/", "The NonProfit Center (rooms, rates, South Station)"),
 "somerville_library_room.html": ("https://somervillepubliclibrary.org/how-do-i/reserve-a-room/", "Somerville Public Library reserve-a-room (closures until 19 Jan 2027)"),
 "workbar_event2.html": ("https://www.workbar.com/event-space-rental", "Workbar event space rentals ($250/hr, 20-100 people)"),
 "workbar_backbay.html": ("https://www.workbar.com/locations/back-bay", "Workbar Back Bay address (399 Boylston Street)"),
 "htmltext.py": (None, "Local tool: HTML-to-text converter used to read the saved captures (not a source)"),
 "build_venues.py": (None, "Local tool: builds venues.raw.json from the saved captures (not a source)"),
 "build_sidecars.py": (None, "Local tool: builds photos.raw.json and reviewed-inputs.json (not a source)"),
}

skip_ext = {".err"}
lines = []
lines.append("# Boston 2027 — capture index")
lines.append("")
lines.append(f"Access date for every source: **{ACCESS}**. Files are saved in this directory; "
             "`.txt` files are local plain-text extractions of the sibling `.html` capture, not a second source.")
lines.append("")
lines.append("Direct curl captures used a desktop browser user agent. Pages that returned a WAF challenge "
             "(bpl.org) or HTTP 403 (mass.gov) were read through the r.jina.ai reader; those captures are "
             "named `*_jina.txt` and the reader is recorded in the row.")
lines.append("")
lines.append("## Cited captures")
lines.append("")
lines.append("| file | source URL | what it evidences |")
lines.append("|---|---|---|")

files = sorted(os.listdir(HERE))
cited = []
uncited = []
for name in files:
    if name == "INDEX.md" or name == "geo" or os.path.isdir(os.path.join(HERE, name)):
        continue
    ext = os.path.splitext(name)[1]
    if ext in skip_ext:
        uncited.append(name)
        continue
    if name.endswith(".txt") and name[:-4] + ".html" in files:
        continue
    if name in MAP and MAP[name][0]:
        cited.append(name)
    else:
        uncited.append(name)

for name in cited:
    url, note = MAP[name]
    lines.append(f"| `{name}` | {url} | {note} |")

lines.append("")
lines.append("## Files without a cited source")
lines.append("")
lines.append("Probe, duplicate or blocked-fetch files kept for audit. They are not used as a record's source:")
lines.append("")
for name in uncited:
    lines.append(f"- `{name}`")

lines.append("")
lines.append("## Geocoder responses")
lines.append("")
lines.append("`geo/` holds the US Census Bureau geocoder response for every Boston and Cambridge address "
             "used in `venues.raw.json`, plus the rejected CIC Cambridge queries (`ciccam.json`, `ciccam2.json`) "
             "that resolve to the wrong Broadway and are recorded as a gap. Photon (photon.komoot.io) was "
             "unreachable from this host at access, so the Census geocoder is the coordinate source.")
lines.append("")

with open(os.path.join(HERE, "INDEX.md"), "w") as fh:
    fh.write("\n".join(lines) + "\n")
print("cited", len(cited), "uncited", len(uncited))
