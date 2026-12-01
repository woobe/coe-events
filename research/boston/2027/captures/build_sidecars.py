#!/usr/bin/env python3
"""Legacy build script for photos.raw.json and reviewed-inputs.json for Boston 2027.

Retained for provenance of the first pass; reviewed-inputs.json in the bundle is the
authoritative artifact. The gap text and counts below were corrected on the 2026-12-01
fix pass so a reader does not meet two different sets of numbers.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ACCESS = "2026-12-01"

venues = json.load(open(os.path.join(ROOT, "venues.raw.json")))
names = [v["name"] for v in venues]

IMG = {
    "NonProfit Center — Jonathan Spack Conference Center East": [
        {
            "url": "https://tsne.org/wp-content/uploads/2026/03/NonProfitCenter_Conf-East-Class-3-X3.jpg",
            "source_page": "https://tsne.org/the-nonprofit-center/",
            "alt": None,
            "alt_basis": "operator page filename names the Conference Center East room",
            "view_kind": "interior",
            "view_kind_basis": "keyword classification of the filename, not a visual inspection",
            "hotlink_ok": True,
            "verified": {"status": 200, "content_type": "image/jpeg", "checked_on": ACCESS},
            "rights": "Operator-published image; hotlinked from the operator page that offers this room, not copied into the repository and no further licence claimed",
            "rights_basis": "operator_page",
        }
    ],
    "NonProfit Center — Jonathan Spack Conference Center West": [
        {
            "url": "https://tsne.org/wp-content/uploads/2026/02/NonProfitCenter_Conf-Center-1.jpg",
            "source_page": "https://tsne.org/the-nonprofit-center/",
            "alt": None,
            "alt_basis": "operator page filename names the Conference Center",
            "view_kind": "interior",
            "view_kind_basis": "keyword classification of the filename, not a visual inspection",
            "hotlink_ok": True,
            "verified": {"status": 200, "content_type": "image/jpeg", "checked_on": ACCESS},
            "rights": "Operator-published image; hotlinked from the operator page that offers this room, not copied into the repository and no further licence claimed",
            "rights_basis": "operator_page",
        }
    ],
    "Arts at the Armory — ROOTED Café": [
        {
            "url": "https://artsatthearmory.org/wp-content/uploads/2024/01/rooted-cafe-dining-room-1024x576.webp",
            "source_page": "https://artsatthearmory.org/venue-rental/rental-faqs/",
            "alt": None,
            "alt_basis": "operator page filename names the ROOTED Café dining room",
            "view_kind": "interior",
            "view_kind_basis": "keyword classification of the filename, not a visual inspection",
            "hotlink_ok": True,
            "verified": {"status": 200, "content_type": "image/webp", "checked_on": ACCESS},
            "rights": "Operator-published image; hotlinked from the operator page that offers this room, not copied into the repository and no further licence claimed",
            "rights_basis": "operator_page",
        }
    ],
    "Microsoft New England (NERD) Conference Center": [
        {
            "url": "https://i0.wp.com/microsoftnewengland.com/wp-content/uploads/2025/06/Conference-Center.webp?resize=1024%2C683&ssl=1",
            "source_page": "https://microsoftnewengland.com/conference-center/",
            "alt": None,
            "alt_basis": "operator page filename names the conference centre",
            "view_kind": "interior",
            "view_kind_basis": "keyword classification of the filename, not a visual inspection",
            "hotlink_ok": True,
            "verified": {"status": 200, "content_type": "image/jpeg", "checked_on": ACCESS},
            "rights": "Operator-published image; hotlinked from the operator page that offers this room, not copied into the repository and no further licence claimed",
            "rights_basis": "operator_page",
        }
    ],
}

photos = {
    "generated_on": ACCESS,
    "note": ("Boston photo inventory from captured operator pages. An image is kept only when its "
             "filename or alt text names the venue, the building or the room, so view_kind is a "
             "keyword classification and never a visual inspection. Every kept URL was checked for "
             "an HTTP 200 image response on 2026-12-01."),
    "venues": IMG,
    "rooms_without_image": [n for n in names if n not in IMG],
}

with open(os.path.join(ROOT, "photos.raw.json"), "w") as fh:
    json.dump(photos, fh, indent=1, ensure_ascii=False)
    fh.write("\n")

coords = {}
for v in venues:
    if v["latitude"] is not None:
        coords[v["name"]] = {
            "latitude": v["latitude"],
            "longitude": v["longitude"],
            "tier": v["evidence"].get("geo_tier", "building"),
            "geo_source": v["evidence"]["geo"],
        }

DECLARED_GAPS = [
    "No 2027 availability, hold or quote exists anywhere in this package; every venue carries an availability question.",
    "Thirteen of 28 rooms publish no price at all (CIC Cambridge x3, CIC Boston, Cambridge Community Center, Somerville Library, Artists for Humanity, Armory x3, CMAC Gallery, CCAE, Hampshire House); five more are 8-hour estimates from a printed hourly rate (Foundry, Workbar, District Hall x3). Their cost is unknown or estimated, not zero.",
    "Transit is sourced only where an operator page names a station: CIC Cambridge (Kendall), CCAE (Harvard Square), the NonProfit Center (South Station), Arts at the Armory (Davis Square / Magoun Square), The Foundry (Kendall/MIT, Lechmere) and Workbar Back Bay (Arlington). For the other 16 rooms the nearest station is an explicit unknown with a location question, and every one of those rooms is therefore a lead. The Foundry remains a lead on its alcohol question, not on transit.",
    "Coordinates are Census-geocoder building pins for 25 rooms. CIC Cambridge's three rooms are at One Broadway, which the Census geocoder resolves to the wrong Broadway (1 Broadway Court, Cambridge 02138), so their latitude and longitude are deliberately null and carry the map_location_unknown flag instead of a wrong pin.",
    "The MIT Samberg seat count (125) is not printed on the fee schedule; the schedule prints square footage and rates only, so the capacity is carried as a venue claim with a capacity question.",
    "The Boston Public Library conference-room prices come from a pricing guide dated January 2020; they are published rates, not current quotes, and every BPL record carries a final_quote question.",
    "Microsoft NERD publishes a free-use policy for qualifying AI/data events but only a whole-centre capacity of 430 people across four rooms; no per-room capacity is printed, so it cannot be graded against a 50-person brief without an assignment.",
    "The NonProfit Center's Saturday window is 08:00-16:00 and weekend technical support is explicitly unavailable, so a 09:00-17:00 Saturday hire does not fit; the duration flag is recorded rather than resolved.",
    "Food-delivery rules are unanswered on 28 of 28 records. Catering is answered where the operator prints it: The Foundry and the Armory allow outside professional catering, MIT Samberg runs catering through the conference centre with printed F&B minimums, the BPL has an in-house caterer (The Catered Affair) available in McKim B and the Orientation Room, District Hall has an exclusive Briar Events partnership, and Hampshire House is a staffed in-house venue.",
    "Alcohol is an event-licence question at every room. The Massachusetts route is a one-day special permit from the Boston Licensing Board ($75 or $150 per day, apply at least three weeks ahead; all-alcohol permits only for non-profits). Only the Armory (beer and wine licence, no outside alcohol), Hampshire House and District Hall (in-house bar service) print a venue-level route; the other 21 rooms are unknown.",
    "Photographs are thin: four verified operator images across four rooms; 24 rooms have no image that names the room. The BPL community-rooms capture returned placeholder cards only.",
    "The calendar has six organiser-dated 2027 rows. Boston Fintech Week 2027 prints only 'September' and Boston Blockchain Week prints only a 2026 edition (Quincy), so no 2027 Web3 or fintech date is asserted; both are declared gaps rather than inferred.",
    "Two organiser pages disagree with themselves on their own 2027 dates: PAX East prints 'Apr 21, 2027' in navigation and 'Apr 22 - 25, 2027' in the show block; Anime Boston's page title prints 'May 27-29, 2027' while its body prints 'May 28-30, 2027'. Both conflicts are recorded, not silently resolved.",
    "The Boston AI Week 2027 page dates the festival (16 September - 28 October 2027, core week 24 September - 1 October) but names no single 2027 venue; it runs across Massachusetts.",
    "The holiday registry's BPS school layer attests 2027-01-01..2027-06-30 only; the 2027-28 BPS calendar is not published, so the summer recess and all SY27-28 breaks from 2027-07-01 are unknown. The US-MA public layer covers the full year, and Evacuation Day (17 March) and Bunker Hill Day (17 June) are Suffolk County days only.",
    "no_aggregator_evidence",
]

reviewed = {
    "schema_version": "city-reviewed-inputs/1",
    "city_slug": "boston-ma-us",
    "event_context": {
        "attendance": 50,
        "duration_hours": 8,
        "preferred_duration_hours": 12,
        "soft_budget_usd": 5000.0,
        "start_local": "09:00",
    },
    "holiday_registry": {
        "host_jurisdiction_id": "US-MA:bps",
        "public_jurisdiction_id": "US-MA",
        "edition_note": (
            "plan-event holiday registry edition 05197ef1 (sha256 of references/school_holidays.json "
            "at access, 2026-12-01), read-only; US federal, US-MA state and US-MA:bps school rows. "
            "The US-MA public coverage attests 2027-01-01..2028-01-07 in one row. The BPS school "
            "coverage attests 2027-01-01..2027-06-30 from the SY26-27 calendar and marks the "
            "2027-07-01..2028-06-30 span pending because no 2027-28 calendar is posted; the summer "
            "recess is declared unknown. Evacuation Day (2027-03-17) and Bunker Hill Day "
            "(2027-06-17) are Suffolk County days only."),
    },
    "local_requirements": {
        "alcohol": {
            "check_status": "checked",
            "checked_on": ACCESS,
            "language": "en",
            "needs_human_verify": True,
            "quote": "For a One Day Special Permit you must contact the Local Licensing Authority of the city or town the event is held in. The Local Licensing Authorities may issue special licenses for the sale of wines and/or malt beverages to any enterprise however, special licenses for the sale of all alcoholic beverages may be issued to non-profit organizations only. The license is to be utilized for a single day.",
            "source_locator": "Mass.gov, 'Apply for a Special License or Permit (ABCC)', section 'One Day Special Permit'; captured at captures/claim_abcc_special_jina.txt",
            "source_title": "Apply for a Special License or Permit (ABCC) — Mass.gov (fetched 2026-12-01)",
            "source_url": "https://www.mass.gov/info-details/apply-for-a-special-license-or-permit-abcc",
            "value": {
                "authority": "Massachusetts Alcoholic Beverages Control Commission (ABCC), with the Boston Licensing Board as the local licensing authority",
                "licensing_route": "A one-day special permit is issued by the local licensing authority for the city or town where the event is held. Wine and malt beverages may be licensed to any enterprise; all-alcoholic-beverages permits only to non-profit organisations. Boston's own page prints 'Apply at least three weeks before your event' and fees of '$75 or $150 per day, depending on what you plan to serve.'",
                "event_implication": "Alcohol at a rented room is an event-licence question, never a property of the room. A hotel bar, restaurant or brewery inside the venue is not a licensed permission for the rented space.",
                "state": "route_only",
                "unknown": "Who holds the licence for each room and whether the venue or the organiser files the one-day application with the Boston Licensing Board.",
                "venue_level": "Unknown on 21 of 28 records; a venue route on 7 (the Armory's beer-and-wine house licence with no outside alcohol, Hampshire House's in-house bar, District Hall's in-house bar service on three rooms).",
                "source_locator_fee": "Boston.gov, 'Special One-Day Alcohol License', 'Fees' and 'Apply at least three weeks before your event'; captured at captures/claim_boston_one_day.txt",
            },
        },
        "food": {
            "check_status": "checked",
            "checked_on": ACCESS,
            "language": "en",
            "needs_human_verify": True,
            "quote": "FEES ARE AS FOLLOWS: 1 DAY EVENT - $30 ... $30 FOR FIRST AND $5 FOR EACH CONSECUTIVE DAY UP TO 14 DAYS ... ONLY NO TRANS FAT FOODS CAN BE SERVED ... PHF'S (POTENTIALLY HAZARDOUS FOOD PRODUCTS) ALWAYS REQUIRES A HEALTH INSPECTOR ON SITE.",
            "source_locator": "Boston Inspectional Services Department, Division of Health Inspections, 'Temporary Food Service Application', fee and food-safety blocks; captured at captures/claim_boston_temp_food.pdf",
            "source_title": "Temporary Food Service Application — Boston Inspectional Services (fetched 2026-12-01)",
            "source_url": "https://www.boston.gov/sites/default/files/file/document_files/2018/08/temporary_food_permit.pdf",
            "value": {
                "authority": "Boston Inspectional Services Department, Division of Health Inspections (the food-permitting authority for the city of Boston)",
                "observed_rule": "A temporary food service application is filed for an event; the printed fee is $30 for a one-day event and $5 for each consecutive day up to 14 days. Only no-trans-fat foods may be served, and potentially hazardous food products require a health inspector on site.",
                "event_implication": "Outside food and delivery remain per-venue questions; a temporary food service application is the city route when food is served at the event.",
                "state": "route_only",
                "unknown": "Whether the venue's in-house caterer files the temporary food application or the organiser does, and whether a Cambridge venue follows this Boston form or the Cambridge Inspectional Services route.",
                "venue_level": "No captured venue page states an outside-food or delivery rule except the Foundry and the Armory (outside professional catering allowed) and the venues with in-house catering.",
            },
        },
    },
    "declared_gaps": [g for g in DECLARED_GAPS if g != "no_aggregator_evidence"],
    "notes": (
        "Run A evidence package for Boston 2027. Research only: no store, no page, no render, no "
        "publish, no git, no memory-bank edit. Every source was fetched on 2026-12-01 with curl -L "
        "and a desktop browser user agent, or through the r.jina.ai reader for pages that blocked "
        "direct fetches (bpl.org, mass.gov); the reader captures are marked in captures/INDEX.md. "
        "Aggregator listings (Peerspace, Eventective, Tagvenue, The Vendry) were opened for "
        "discovery only and never used as a record's source_url."),
    "photos": IMG,
    "venue_coordinates": coords,
    "sources": [],
}

# source manifest
urls = {}
for v in venues:
    urls[v["source_url"]] = v["source_title"]
urls.pop("https://geocoding.geo.census.gov/geocoder/locations/onelineaddress", None)
extra = {
    "https://www.cambridgema.gov/-/media/files/cdd/planning/neighborhoods/communityspaceinventory/communityspaceinventory_20260309.pdf": "Cambridge Public Spaces Inventory, Cambridge Community Development Department (published March 2026, fetched 2026-12-01)",
    "https://www.bpl.org/community-rooms/": "Community Rooms — Boston Public Library (fetched 2026-12-01)",
    "https://d4804za1f1gw.cloudfront.net/wp-content/uploads/sites/30/2020/02/10114843/Conference-Rental-Pricing-January-2020.pdf": "Conference Room Pricing Guide — Boston Public Library (January 2020, fetched 2026-12-01)",
    "https://artsatthearmory.org/contact-us/getting-here/": "Getting Here — Arts at the Armory (fetched 2026-12-01)",
    "https://www.workbar.com/locations/back-bay": "Workbar Back Bay location (fetched 2026-12-01)",
    "https://www.mass.gov/info-details/apply-for-a-special-license-or-permit-abcc": "Apply for a Special License or Permit (ABCC) — Mass.gov (fetched 2026-12-01)",
    "https://www.boston.gov/permitting/permits/special-one-day-alcohol-license": "Special One-Day Alcohol License — Boston.gov (fetched 2026-12-01)",
    "https://www.boston.gov/sites/default/files/file/document_files/2018/08/temporary_food_permit.pdf": "Temporary Food Service Application — Boston Inspectional Services (fetched 2026-12-01)",
    "https://aiweek.boston/": "Boston AI Week 2027 Dates (fetched 2026-12-01)",
    "https://event.technologyreview.com/emtech-ai-2027": "EmTech AI 2027 in Cambridge, MA (fetched 2026-12-01)",
    "https://www.baa.org/races/boston-marathon/": "Boston Marathon — Boston Athletic Association (fetched 2026-12-01)",
    "https://east.paxsite.com/": "PAX East — official show site (fetched 2026-12-01)",
    "https://hocr.org/": "Head Of The Charles Regatta — official site (fetched 2026-12-01)",
    "https://www.animeboston.com/": "Anime Boston 2027 — New England Anime Society (fetched 2026-12-01)",
    "https://boston.aitinkerers.org/": "AI Tinkerers Boston (fetched 2026-12-01)",
    "https://boston.pydata.org/": "PyData Boston (fetched 2026-12-01)",
    "https://www.meetup.com/boston-computational-biology-and-bioinformatics-meetup/": "Boston Computational Biology and Bioinformatics Meetup (fetched 2026-12-01)",
    "https://www.cambridgebiotechclub.org/": "Cambridge Biotech Club (fetched 2026-12-01)",
    "https://luma.com/cmboston": "CryptoMondays Boston (fetched 2026-12-01)",
    "https://www.meetup.com/lfdt-boston": "LFDT Boston — Meetup (fetched 2026-12-01)",
    "https://bostonblockchain.org/": "Boston Blockchain Association (fetched 2026-12-01)",
    "https://bostonbitdevs.org/": "Boston Bitcoin Devs (fetched 2026-12-01)",
    "https://bostonffmeetup.com/": "Boston Founder Funder Meetup (fetched 2026-12-01)",
    "https://www.startupbos.org/": "Startup Boston (fetched 2026-12-01)",
    "https://datascience.harvard.edu/": "Harvard Data Science Initiative (fetched 2026-12-01)",
    "https://sloangroups.mit.edu/aiml/home/": "AI and Machine Learning Club — MIT Sloan (fetched 2026-12-01)",
    "https://geocoding.geo.census.gov/geocoder/locations/onelineaddress": "US Census Bureau Geocoder (address queries saved under captures/geo/)",
}
urls.update(extra)
reviewed["sources"] = [{"url": u, "title": t, "accessed_on": ACCESS} for u, t in sorted(urls.items())]

with open(os.path.join(ROOT, "reviewed-inputs.json"), "w") as fh:
    json.dump(reviewed, fh, indent=1, ensure_ascii=False)
    fh.write("\n")

print("photos:", len(IMG), "images;", len(photos["rooms_without_image"]), "rooms without")
print("coords:", len(coords), "of", len(venues))
print("sources:", len(reviewed["sources"]))
