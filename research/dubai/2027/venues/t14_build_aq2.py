#!/usr/bin/env python3
"""T14 build: Junction, SLATE, Warehouse Four, WH6, Soulful, eventspace (Al Quoz batch part 2)."""
import sys, os, json
sys.path.insert(0, '/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
from t14rec import build, write_rec, load_candidates

CANDS = {c['name']: c for c in load_candidates()['candidates']}
ALLP = json.load(open('.photos_all.json'))
GEN = '2026-12-07'
FX = ("AED->USD reference rate 0.272294 (1 AED = 0.272294 USD), captured 2026-12-07 "
      "(open.er-api.com daily feed, time_last_update_utc Mon, 07 Dec 2026 00:02:31 +0000); "
      "capture: captures/venues/fx-aed-usd-2026-12-07.json. Used only for orientation — "
      "venue quotes remain in AED and must be re-quoted for 2027.")

def cand(name):
    c = CANDS[name]
    return {"name": c['name'], "source_url": c['source_url'], "accessed_on": c['accessed_on'],
            "capture": c['capture'], "capacity_public": c.get('capacity_published'),
            "fit_reason": c.get('fit_reason')}

def photo_files(rel, limit=None):
    files = []
    for e in ALLP.get(rel, []):
        files.append({"file": e['file'], "url": e['url'], "http_status": e.get('http_status'),
                      "verified_on": GEN, "capture": f"captures/venues/{rel}",
                      "view_kind": e['view_kind']})
        if limit and len(files) >= limit:
            break
    return files

# ---------------- The Junction Dubai ----------------
rec = build({
    "slug": "the-junction-dubai",
    "name": "The Junction Dubai",
    "category": "black-box-theatre",
    "venue_status_note": "Open. Live venue-hire page (HTTP 200, captured 2026-12-07): 'A 177-seat black-box theatre in Alserkal Avenue, Dubai. Fully equipped, renovated in 2023, and home to local theatre since 2015.' Operating entity: Theatre Junction Events LLC (footer ©️2026).",
    "address": "Unit H72, Alserkal Avenue, Al Quoz, Dubai",
    "address_note": "Single authoritative statement: the venue-hire page footer 'Unit H72, Alserkal Avenue, Al Quoz, Dubai'. Inside Alserkal Avenue — same street-level geo pin as the avenue.",
    "address_verified_from": ["captures/venues/the-junction-dubai/venue-hire.html ('Unit H72, Alserkal Avenue, Al Quoz, Dubai')"],
    "capacity_comfortable": 177,
    "capacity_basis": "seated (theatre) — 'An intimate black box with 177 seats'; T13 candidate row: '177 modern theatre seats' (177-Seat Black Box Theatre).",
    "capacity_note": "Theatre seating 177. The page's stat blocks: '177 modern theatre seats', 'staging local work since [2015]', 'fully renovated [2023]'. No separate standing figure published.",
    "capacity_public_stated": [
        {"space": "Black-box theatre", "capacity": "'177 seats' / 'An intimate black box with 177 seats'",
         "capture": "captures/venues/the-junction-dubai/venue-hire.html",
         "locator": "'A 177-seat black-box theatre in Alserkal Avenue' + 'An intimate black box with 177 seats, a full lighting and sound rig'"},
    ],
    "screen_status": "unknown — no screen/projector specification on the page. Stated AV: 'a full lighting and sound rig' + 'House lighting and sound rig'. A black-box theatre may carry projection, but nothing is published — confirm.",
    "wifi_status": "unknown — no Wi-Fi statement on any captured page.",
    "catering_policy": "catering_listed_as_service — 'Bar, catering and social promotion' appears in the venue's services list (alongside 'Additional technician hours', 'Extra equipment hire'); details (in-house vs partners, pricing, external-caterer rules) not published.",
    "recording_suitability": "recording_listed_as_hire_use — 'Rehearsals and filming: Daytime rehearsals, shoots and recordings' is a listed hire category. Whether recording of a privately-organised community event is permitted (and any restrictions) still needs confirmation.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "'a full lighting and sound rig' + 'House lighting and sound rig' stated; no screen/projector/LED specification published.", "captures": ["captures/venues/the-junction-dubai/venue-hire.html"]},
        "wifi": {"status": "unknown", "evidence": "No Wi-Fi statement captured.", "captures": []},
        "recording": {"status": "listed_use", "evidence": "'Daytime rehearsals, shoots and recordings' listed under WHO HIRES THE JUNCTION.", "captures": ["captures/venues/the-junction-dubai/venue-hire.html"]},
        "catering": {"status": "listed_service", "evidence": "'Bar, catering and social promotion' listed among services/add-ons.", "captures": ["captures/venues/the-junction-dubai/venue-hire.html"]},
    },
    "estimated_cost_usd": None,
    "cost_basis": "unknown — quote-based: 'Availability and price within 2 working days'; no rate published on any captured page. cost_unknown question raised.",
    "cost_evidence": {"value": None,
                      "status": "No priced terms published. Booking flow: 'Send an enquiry' → 'Permit and tickets: DET permit, tickets via licensed partners like Platinumlist' → 'Availability and price within 2 working days' → 'Hold your dates: With a 50% deposit'.",
                      "capture": "captures/venues/the-junction-dubai/venue-hire.html",
                      "quotes": ["Availability and price within 2 working days", "With a 50% deposit"]},
    "booking_url": "https://www.thejunctiondubai.com/venue-hire",
    "booking_path": {
        "official": {"route": "Enquiry-based: 'CHECK AVAILABILITY' form ('Tell us your dates and what you are planning. We reply within 2 working days.'); site visits on request 'through email, WhatsApp or phone call'; contacts info@thejunctiondubai.com · +971 52 252 5603.",
                     "capture": "captures/venues/the-junction-dubai/venue-hire.html",
                     "quotes": ["info@thejunctiondubai.com · +971 52 252 5603", "Ask for a site visit through email, WhatsApp or phone call."]},
        "agency": {"route": "Ticketed shows route through 'licensed partners such as Platinumlist, under DET event permit' — a ticketing route, not a booking agency for venue hire.", "captures": ["captures/venues/the-junction-dubai/venue-hire.html"]},
    },
    "opening_hours": "unknown — no opening/access hours published on any captured page.",
    "event_window_status": "unknown",
    "event_window": {
        "supports_09_17_day": "unknown — no access hours or booking windows published on any captured page.",
        "note": "Question for the venue: what are the access hours on a booked event day (09:00-21:00 preferred, 09:00-17:00 acceptable)? 'Extra rehearsal or get in time' is a listed add-on, suggesting get-in time is bookable.",
        "capture": "captures/venues/the-junction-dubai/venue-hire.html",
    },
    "latitude": 25.1418676,
    "longitude": 55.2255782,
    "geo": {
        "method": "Nominatim geocode AFTER address verification ('Unit H72, Alserkal Avenue, Al Quoz, Dubai'). First query with the full unit address returned NO_HITS (recorded below); avenue-level retry resolved to a street-level service node on Al Serkal Street — the street Alserkal Avenue sits on. Street-level precision, recorded honestly. Arabic forms translated per rule #168: 'شارع السركال' = 'Al Serkal Street', 'القوز الصناعية 1' = 'Al Quoz Industrial Area 1'.",
        "address_verified_from": "captures/venues/the-junction-dubai/venue-hire.html ('Unit H72, Alserkal Avenue, Al Quoz, Dubai')",
        "nominatim_result": "Successful street-level query: service node 'شارع السركال (Al Serkal Street), Al Quoz Industrial Area, القوز الصناعية 1 (Al Quoz Industrial Area 1)' at 25.1418676, 55.2255782.",
        "capture": "captures/geo/the-junction-dubai-nominatim.json",
        "source_capture": "captures/venues/the-junction-dubai/venue-hire.html",
        "failed_lookups": ["Query 'Unit H72, Alserkal Avenue, Al Quoz, Dubai' -> NO_HITS (no unit-level OSM node); avenue-level retry used.", "Cross-reference only (not used as the pin): the Wix site config embedded in the page carries lat 25.1424726, lon 55.2243306 — site-configured coordinates, consistent with the Alserkal Avenue area."],
    },
    "photos": {
        "operator_gallery": {
            "source": "Venue-hire page image gallery (Wix/Corvid image set).",
            "count": len(photo_files('the-junction-dubai/venue-hire.html')),
            "files": photo_files('the-junction-dubai/venue-hire.html'),
            "rights": "The Junction's own site; no image-licence statement in the capture — rights recorded as operator-owned, reuse terms unknown.",
            "captures": ["captures/venues/the-junction-dubai/venue-hire.html"],
            "note": "view kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane). Allowlist + visual verification belong to the photo card (#217).",
        },
        "wikimedia": "Not used — the operator's own gallery depicts the venue (rule: Wikimedia only where it depicts the room).",
        "withheld": [],
    },
    "food_drink_checks": {
        "venue_catering": {"status": "catering_listed_as_service", "detail": "'Bar, catering and social promotion' is listed among the venue's services/add-ons. In-house vs partner catering, pricing and external-caterer rules are not published.", "capture": "captures/venues/the-junction-dubai/venue-hire.html", "question": "What does the 'Bar, catering and social promotion' service include? May a privately-organised event bring its own caterers?"},
        "delivery_allowed": {"status": "unknown", "detail": "Not stated on any captured page.", "question": "Are catering deliveries and self-arranged outside caterers allowed for a booked event, and until what time?", "captures": []},
        "alcohol_allowed": {"status": "unknown_event_licence_question", "detail": "'Bar' is listed as a service category, but no captured page states whether alcohol may be served at private events or what event licence applies. Alcohol is an event-licence question — a venue bar is never a yes by default.", "capture": "captures/venues/the-junction-dubai/venue-hire.html", "question": "May alcohol be served at a privately-organised community event (which drinks, who may serve, what licence applies)?"},
    },
    "transit": {
        "status": "unknown",
        "detail": "No Dubai Metro station or transit directions stated on the venue-hire page. The venue is Unit H72 inside Alserkal Avenue; the avenue's own plan-your-visit page (captures/venues/alserkal-avenue/plan-your-visit.html) names Onpassive Metro Station (ex Al Safa, M1 line) as the avenue's closest station — recorded as context, not as this venue's confirmed transit.",
        "question": "Which Dubai Metro station do event attendees use for Unit H72, Alserkal Avenue, and what is the last-train time on the event day? (Alserkal's page says Onpassive/ex Al Safa M1 is the avenue's closest station — confirm for The Junction.)",
        "captures": ["captures/discovery/dubai-metro-wikipedia.html"],
    },
    "source_url": "https://www.thejunctiondubai.com/venue-hire",
    "source_title": "Venue Hire Dubai | 177-Seat Black Box Theatre | The Junction",
    "accessed_on": GEN,
    "candidate_source": cand("The Junction Dubai"),
    "sources": [
        {"url": "https://www.thejunctiondubai.com/venue-hire", "title": "Venue Hire Dubai | 177-Seat Black Box Theatre | The Junction", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/the-junction-dubai/venue-hire.html", "role": "primary venue page: 177-seat black box, address Unit H72 Alserkal Avenue, services/add-ons list, booking flow (enquiry, 2-working-day quote, 50% deposit), FAQ (site visits, ticketing via Platinumlist under DET permit, cancellation one month before), contacts"},
        {"url": "captures/geo/the-junction-dubai-nominatim.json", "title": "Nominatim geocode — The Junction Dubai", "http_code": "200", "accessed_on": GEN, "capture": "captures/geo/the-junction-dubai-nominatim.json", "role": "street-level pin 25.1418676, 55.2255782 (Al Serkal Street / شارع السركال, Al Quoz Industrial Area 1)"},
    ],
    "needs_human_verify": True,
    "verification_questions": [
        "Cost: no published rental rate. Request a written quote for the 177-seat theatre for a 50-person 09:00-17:00 day in 2027 (house lighting/sound rig + technician included?); AED quotes carry the dated FX note in this record.",
        "Catering: what does 'Bar, catering and social promotion' include; may the event bring its own caterers?",
        "Delivery: are catering deliveries and self-arranged caterers allowed, and until what time?",
        "Alcohol: may alcohol be served at a privately-organised community event (event-licence question), given 'Bar' is a listed service?",
        "Recording: confirm recording/streaming of a community event is permitted ('Daytime rehearsals, shoots and recordings' is a listed hire use).",
        "Screen: what screen/projection options exist (none published; 'full lighting and sound rig' only)?",
        "Availability: event-day access hours (09:00-21:00 preferred, 09:00-17:00 acceptable); 'Weekend dates in season fill early. We recommend 6 months for a production run.'",
        "Transit: nearest Dubai Metro station + last-train time for Unit H72 (avenue-level context says Onpassive/ex Al Safa M1).",
    ],
    "verification_question_kinds": ["cost_unknown", "catering_policy", "delivery", "alcohol_licence", "recording", "screen", "availability", "location"],
    "access_issues": [
        "No opening/access hours published; no Wi-Fi or screen specification published.",
        "Unit-level geo lookup failed (NO_HITS for 'Unit H72, Alserkal Avenue'); street-level pin used instead.",
    ],
    "notes": [
        "Rule #168: no Arabic-script venue names in the captures; the geo capture's Arabic forms are translated in geo.method.",
        "DET permit context: 'Ticketed events in Dubai sell through licensed partners such as Platinumlist, under DET event permit' — relevant if the 2027 event sells tickets; a non-ticketed community day may not need it (confirm with the venue).",
        "Cancellation: 'Cancellation is possible one month before the booking date.' Date hold requires 'a 50% deposit'.",
        "AED quotes for this lane carry the dated FX note: " + FX,
    ],
})
print('wrote', write_rec(rec, 'the-junction-dubai'))

# ---------------- SLATE (Goshi City) ----------------
slate_hours_usd = round(1250 * 0.272294, 2)          # 340.37
slate_day_usd = round(1250 * 8 * 0.272294, 2)         # 2722.94
rec = build({
    "slug": "slate-goshi-city",
    "name": "SLATE (Goshi City)",
    "category": "multipurpose-warehouse-event-space",
    "venue_status_note": "Open. Live venue site (HTTP 200, captured 2026-12-07) + live Shuttrd marketplace listing (T13 discovery capture, 2026-12-07). 'Welcome to SLATE, a blank canvas designed to host a variety of events. Located in the heart of Goshi City, Al Quoz, Dubai.'",
    "address": "Goshi Warehouse City, Building 7 Warehouse 62/63, Al Quoz Industrial Area 3, Dubai (unit-number conflict between sources — see address_note)",
    "address_note": "Conflict recorded, not resolved: the venue's own site footer gives 'Goshi Warehouses City, Al Quoz Industrial Area 3' (no unit number in the captured text); the Shuttrd listing gives 'Goshi Warehouse City Building 7 Warehouse 62/63 - Al Quoz Industrial Area 3'; T13's candidate row also cites '52, Goshi Warehouses City' from an official-site capture. Three unit identifiers across sources — location question raised. District (Al Quoz Industrial Area 3) is consistent across all sources.",
    "address_verified_from": [
        "captures/venues/slate-goshi-city/home.html (footer: 'Goshi Warehouses City, / Al Quoz Industrial Area 3,')",
        "captures/discovery/slate-shuttrd.html ('Location Al Quoz Industrial Area 3 Goshi Warehouse City Building 7 Warehouse 62/63 - Al Quoz Industrial Area 3 - Al Quoz - Dubai - United Ar[ab Emirates]')",
    ],
    "capacity_comfortable": 200,
    "capacity_basis": "venue_claim — 'SLATE offers 260 square meters of usable space and can accommodate up to 200 guests depending on the event setup' (venue FAQ); Shuttrd listing: 'Capacity Up to 200 people'.",
    "capacity_note": "260 sqm usable, up to 200 guests depending on setup (venue FAQ). A 50-attendee event fits with large margin.",
    "capacity_public_stated": [
        {"space": "Main space", "capacity": "'260 square meters of usable space and can accommodate up to 200 guests depending on the event setup' (venue FAQ); 'Capacity Up to 200 people' (Shuttrd)",
         "capture": "captures/venues/slate-goshi-city/home.html",
         "locator": "'How big is the space? SLATE offers 260 square meters of usable space and can accommodate up to 200 guests depending on the event setup.'"},
        {"space": "Main space (Shuttrd listing)", "capacity": "'Capacity Up to 200 people'",
         "capture": "captures/discovery/slate-shuttrd.html",
         "locator": "'Space Type Warehouse Capacity Up to 200 people'"},
    ],
    "screen_status": "unknown — the venue FAQ says 'multimedia capabilities' but never names a screen/projector/LED specification; confirm what AV hardware is on site.",
    "wifi_status": "confirmed — venue FAQ amenities: 'Wi-Fi access'; Shuttrd amenities list includes 'Wifi'.",
    "catering_policy": "unknown — a 'dry pantry' is listed among amenities (venue FAQ) and 'Coffee Bar' appears in the Shuttrd amenities list, but no catering policy (in-house, partners, or external) is published.",
    "recording_suitability": "recording_listed_as_event_type — 'Podcast Recordings' appears in the venue's list of event types; 'Media Production' is a Shuttrd use case. Whether recording of a privately-organised community event is permitted needs confirmation.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "'state-of-the-art lighting and sound systems, multimedia capabilities' (venue FAQ) — no screen specification.", "captures": ["captures/venues/slate-goshi-city/home.html"]},
        "wifi": {"status": "confirmed", "evidence": "Venue FAQ: 'Wi-Fi access'; Shuttrd amenities: 'Wifi'.", "captures": ["captures/venues/slate-goshi-city/home.html", "captures/discovery/slate-shuttrd.html"]},
        "recording": {"status": "listed_use", "evidence": "'Podcast Recordings' listed as an event type; 'Media Production' a Shuttrd use case.", "captures": ["captures/venues/slate-goshi-city/home.html", "captures/discovery/slate-shuttrd.html"]},
        "catering": {"status": "unknown", "evidence": "'a dry pantry' (venue FAQ amenities); 'Coffee Bar' (Shuttrd amenities); no catering policy published.", "captures": ["captures/venues/slate-goshi-city/home.html", "captures/discovery/slate-shuttrd.html"]},
    },
    "estimated_cost_usd": slate_day_usd,
    "cost_basis": "Shuttrd marketplace listing published rate: '1,250 AED /Hour + Tax and fees – estimated at checkout. Minimum: 4 hrs. Maximum: 12 hours' (captures/discovery/slate-shuttrd.html). Orientation only: 8h (09:00-17:00) at the published hourly rate; tax and fees extra; confirm 2027 pricing with the venue.",
    "cost_local_amount": 1250,
    "cost_local_currency": "AED",
    "hourly_rate_usd": slate_hours_usd,
    "estimated_hours": 8,
    "rate_estimate_note": "Published marketplace rate 1,250 AED/hour + tax and fees, minimum 4 hours, maximum 12 hours (Shuttrd listing, captured 2026-12-07). USD conversion at the dated FX note below is orientation only; 8h = 10,000 AED ≈ 2,722.94 USD (within the USD 5,000 soft budget before tax/fees). No rate on the venue's own site.",
    "hourly_rate_local": 1250,
    "rate_currency": "AED",
    "cost_rate_unit": "hour",
    "cost_evidence": {"value": "1,250 AED /Hour + Tax and fees – estimated at checkout. Minimum: 4 hrs. Maximum: 12 hours",
                      "status": "Rate published on the Shuttrd marketplace listing (third-party, captured 2026-12-07); the venue's own site publishes no rate ('Book our space for your event!' / 'See available dates and times' booking CTAs).",
                      "capture": "captures/discovery/slate-shuttrd.html",
                      "quotes": ["1,250 AED /Hour + Tax and fees – estimated at checkout", "Minimum: 4 hrs", "Maximum: 12 hours"]},
    "booking_url": "https://www.slatethespace.com/",
    "booking_path": {
        "official": {"route": "Venue site booking CTA: 'Check our availability, request a tour or book your event slot now' / 'See available dates and times, and book what works for you'; contacts info@slatethespace.com, +971 55 444 9062. Booking age rule: 'to make a warehouse booking, you need to be over the age of 18'.",
                     "capture": "captures/venues/slate-goshi-city/home.html",
                     "quotes": ["info@slatethespace.com", "+971 55 444 9062"]},
        "agency": {"route": "Shuttrd marketplace listing offers online booking with the published hourly rate ('1,250 AED /Hour + Tax and fees'); cancellation per listing: 'No free cancellation, except for the 24-hour global grace period... 100% refund [if cancelled within the grace period and start is at least 7 days away]'.", "captures": ["captures/discovery/slate-shuttrd.html"]},
    },
    "opening_hours": "Shuttrd listing: 'Operating hours Monday 24 hours ... Sunday 24 hours' (7-day 24-hour access per the listing). The venue's own site publishes no hours.",
    "event_window_status": "likely",
    "event_window": {
        "supports_09_17_day": "likely — the Shuttrd listing states 24-hour operating hours every day (Monday 24 hours ... Sunday 24 hours), which would cover a 09:00-21:00 day; third-party listing only — confirm access hours with the venue.",
        "note": "Question for the venue: confirm event-day access hours (09:00-21:00 preferred, 09:00-17:00 acceptable) and any curfew.",
        "capture": "captures/discovery/slate-shuttrd.html",
    },
    "latitude": None,
    "longitude": None,
    "geo": {
        "method": "Nominatim geocode attempted AFTER address verification; no hits — the Goshi Warehouse City complex and its warehouses are not carried in OSM. Coordinates left UNKNOWN (no pin fabricated).",
        "address_verified_from": "captures/venues/slate-goshi-city/home.html (footer 'Goshi Warehouses City, Al Quoz Industrial Area 3') + captures/discovery/slate-shuttrd.html ('Goshi Warehouse City Building 7 Warehouse 62/63')",
        "nominatim_result": "No hits on two queries (see failed_lookups).",
        "capture": "captures/geo/slate-goshi-city-nominatim.json",
        "source_capture": "captures/venues/slate-goshi-city/home.html",
        "failed_lookups": ["Query 'Goshi Warehouse City, Al Quoz Industrial Area 3, Dubai' -> NO_HITS", "Retry query 'Goshi Warehouse City, Dubai' -> NO_HITS"],
    },
    "photos": {
        "operator_gallery": {
            "source": "Venue site image gallery (SLATE's own site).",
            "count": len(photo_files('slate-goshi-city/home.html')),
            "files": photo_files('slate-goshi-city/home.html'),
            "rights": "SLATE's own site; no image-licence statement in the capture — rights recorded as operator-owned, reuse terms unknown.",
            "captures": ["captures/venues/slate-goshi-city/home.html"],
            "note": "view kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane). Allowlist + visual verification belong to the photo card (#217).",
        },
        "wikimedia": "Not used — the operator's own gallery depicts the venue (rule: Wikimedia only where it depicts the room).",
        "withheld": [],
    },
    "food_drink_checks": {
        "venue_catering": {"status": "unknown", "detail": "'a dry pantry' listed among venue amenities; 'Coffee Bar' in the Shuttrd amenities list; event types include 'supper clubs and private dinners'. No catering policy (in-house / partners / external) published.", "capture": "captures/venues/slate-goshi-city/home.html", "question": "May a privately-organised event bring its own caterers (dry pantry access?), or is venue/partner catering required?"},
        "delivery_allowed": {"status": "unknown", "detail": "Not stated on any captured page.", "question": "Are catering deliveries and self-arranged outside caterers allowed for a booked event, and until what time?", "captures": []},
        "alcohol_allowed": {"status": "unknown_event_licence_question", "detail": "No captured page states whether alcohol may be served at private events. A 'Coffee Bar' is listed (Shuttrd amenities) — that is a coffee service, not an alcohol yes. Never assumed.", "capture": "captures/venues/slate-goshi-city/home.html", "question": "May alcohol be served at a privately-organised community event (which drinks, who may serve, what licence applies)?"},
    },
    "transit": {
        "status": "unknown",
        "detail": "No Dubai Metro station or transit directions stated on the venue site or the Shuttrd listing. The venue is in Goshi Warehouse City, Al Quoz Industrial Area 3; no metro station is named in any capture for this location.",
        "question": "Which Dubai Metro station do event attendees use for Goshi Warehouse City (Building 7 Warehouse 62/63, Al Quoz Industrial Area 3), and what is the last-train time on the event day?",
        "captures": ["captures/discovery/dubai-metro-wikipedia.html"],
    },
    "source_url": "https://www.slatethespace.com/",
    "source_title": "SLATE — Dubai's Creative Event Space | Private Events, Pop-Ups, Workshops",
    "accessed_on": GEN,
    "candidate_source": cand("SLATE (Goshi City)"),
    "sources": [
        {"url": "https://www.slatethespace.com/", "title": "SLATE — Dubai's Creative Event Space | Private Events, Pop-Ups, Workshops", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/slate-goshi-city/home.html", "role": "primary venue page: FAQ (260sqm / up to 200 guests; amenities incl. Wi-Fi, dry pantry; age rule 18+), event types (incl. Podcast Recordings), location footer (Goshi Warehouses City, Al Quoz Industrial Area 3), contacts"},
        {"url": "https://shuttrd.com/space-details/684fb3e6e0b7c916a4c7c07d", "title": "Blank Warehouse for Events and Workshops in Al Quoz, Dubai — Shuttrd", "http_code": "200", "accessed_on": "2026-12-07", "capture": "captures/discovery/slate-shuttrd.html", "role": "marketplace listing: published rate '1,250 AED /Hour + Tax and fees' (min 4h, max 12h), capacity 'Up to 200 people', amenities (Wifi, Pantry, Coffee Bar, Parking, Valet, Mezzanine...), unit 'Building 7 Warehouse 62/63', 24-hour operating hours, cancellation policy"},
        {"url": "captures/geo/slate-goshi-city-nominatim.json", "title": "Nominatim geocode — SLATE (Goshi City)", "http_code": "200", "accessed_on": GEN, "capture": "captures/geo/slate-goshi-city-nominatim.json", "role": "failed-lookup record (two NO_HITS queries); coordinates left unknown"},
    ],
    "needs_human_verify": True,
    "verification_questions": [
        "Cost: confirm 2027 pricing — the only published rate is the Shuttrd marketplace listing (1,250 AED/hour + tax and fees, min 4h, max 12h); request a written venue quote for a 50-person 09:00-17:00 day. AED quotes carry the dated FX note in this record.",
        "Address: three unit identifiers across sources ('52, Goshi Warehouses City' per T13's official-site capture; 'Building 7 Warehouse 62/63' per Shuttrd; no unit in the current venue-site footer) — confirm the exact unit for 2027 bookings.",
        "Catering: may the event bring its own caterers (dry pantry access?), or is venue/partner catering required?",
        "Delivery: are catering deliveries and self-arranged caterers allowed, and until what time?",
        "Alcohol: may alcohol be served at a privately-organised community event (event-licence question)?",
        "Recording: confirm recording/streaming of a community event is permitted ('Podcast Recordings' is a listed event type).",
        "Screen: what screen/projection/AV hardware is included ('multimedia capabilities' stated, no specifics)?",
        "Availability: confirm event-day access hours — the 24-hour figure comes from the third-party Shuttrd listing, not the venue's own site.",
        "Transit + location: nearest Dubai Metro station for Goshi Warehouse City (no station named in any capture; OSM has no pin for the complex).",
    ],
    "verification_question_kinds": ["cost_unknown", "address_conflict", "catering_policy", "delivery", "alcohol_licence", "recording", "screen", "availability", "location"],
    "access_issues": [
        "No street-level geo pin exists in OSM for Goshi Warehouse City (two NO_HITS queries) — coordinates unknown, not fabricated.",
        "The venue's own site carries Wix-template placeholder text in places (e.g. 'This is a space to share a review...'); only substantive FAQ/footer text was used.",
        "Unit-number conflict between sources recorded above (not resolved).",
    ],
    "notes": [
        "Rule #168: no Arabic-script venue names in the captures used; geo queries returned no hits (nothing to translate).",
        "T13's discovery note stands: the Goshi complex's own site (goshi.ae) was unreachable (connection failed) during T13 — the complex remains only partially documented.",
        "AED quotes for this lane carry the dated FX note: " + FX,
    ],
})
print('wrote', write_rec(rec, 'slate-goshi-city'))