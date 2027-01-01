#!/usr/bin/env python3
"""T14 build: Warehouse Four, WH6, Soulful, eventspace (Al Quoz batch part 3)."""
import sys, os, json, subprocess
sys.path.insert(0, '/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
from t14rec import build, write_rec, load_candidates

CANDS = {c['name']: c for c in load_candidates()['candidates']}
ALLP = json.load(open('.photos_all.json'))
GEN = '2026-12-07'
FX = ("AED->USD reference rate 0.272294 (1 AED = 0.272294 USD), captured 2026-12-07 "
      "(open.er-api.com daily feed, time_last_update_utc Mon, 07 Dec 2026 00:02:31 +0000); "
      "capture: captures/venues/fx-aed-usd-2026-12-07.json. Used only for orientation only — "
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

def head_status(url):
    r = subprocess.run(['curl', '-sS', '-I', '-A', 'coe-events-research/1.0 (venue deep-dive research)',
                        '--max-time', '15', '-o', '/dev/null', '-w', '%{http_code}', url],
                       capture_output=True, text=True)
    return r.stdout.strip()[-3:] or 'FAIL'

# ---------------- Warehouse Four ----------------
rec = build({
    "slug": "warehouse-four",
    "name": "Warehouse Four",
    "category": "industrial-event-warehouse",
    "venue_status_note": "Open. Live venue site (HTTP 200, captured 2026-12-07): 'Warehouse Four was established in 2016 as an exciting and dynamic alternative event space to the traditional hotel ballroom.' Part of the Warehouse Four group (Poddworx Dubai podcast studio is 'part of the Warehouse Four group of companies').",
    "address": "Al Manara Street, just off Sheikh Zayed Road (Exit 42), Dubai — no street number or district label published",
    "address_note": "District NOT resolved: the venue's own location page gives directions ('just off sheikh zayed road, Exit 42, al manara street, just around the corner from the popular cafe bistro, Tom & Serg's') but never names a district or a street number. Al Manara Street runs through the Al Quoz area, but the venue does not state this — district honestly stays unknown; location question raised.",
    "address_verified_from": [
        "captures/venues/warehouse-four/location.html ('Finding us is pretty easy. We're just off sheikh zayed road, Exit 42, al manara street, just around the corner from the popular cafe bistro, Tom & Serg's.')",
    ],
    "capacity_comfortable": None,
    "capacity_basis": "unknown — no guest counts published on any captured page.",
    "capacity_note": "Space figures published: '4,000sq ft of space to play with, including a cafe area, green room and mezzanine'; room cards: main space 'Length 22m | Width 16.5m | Height 6m'; 'At 2,500sq ft, the main floor is perfect for any type of conference'; cafe area '10m | 4.5m | 2.5m'; Green Room '6m | 4.5m | 2.5m'; Mezzanine '22m | 4.5m | 2.5m'. Audience-size hint only: 'workshops for thirty people to major product launches and regional conferences for audiences in their hundreds'. Capacity question raised.",
    "capacity_public_stated": [
        {"space": "Whole venue", "capacity": "'4,000sq ft of space to play with, including a cafe area, green room and mezzanine'; main floor 'At 2,500sq ft'",
         "capture": "captures/venues/warehouse-four/home.html",
         "locator": "'Warehouse Four offers clients 4,000sq ft of space to play with, including a cafe area, green room and mezzanine.' + 'At 2,500sq ft, the main floor is perfect for any type of conference'"},
    ],
    "screen_status": "unknown — no screen/projector specification published. AV context: the Mezzanine 'is also an ideal location from which your AV and support team can manage your event'; 'AV Equipment | Sound & Light' appear in the Additional Services list (partner-provided).",
    "wifi_status": "confirmed (cafe area) — cafe-area card: '...a number of free standing coffee tables and chairs, and of course, WiFi.' Venue-wide coverage not stated.",
    "catering_policy": "partners_and_zero_exclusivity — Additional Services include 'Catering'; the cafe area 'provides a natural focal point for your event's catering requirements'; and 'for those clients with their own production partners, no problem, we have a zero exclusivity policy in place.'",
    "recording_suitability": "recording_listed_as_service_use — 'We help companies, agencies and event organisers create podcastS and podcast-led content' (Poddworx Dubai, part of the Warehouse Four group); 'Photography | Film & Video' in Additional Services; 'film & video production' listed among venue uses.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "No screen specification published; AV Equipment/Sound & Light are partner services; Mezzanine is 'an ideal location from which your AV and support team can manage your event'.", "captures": ["captures/venues/warehouse-four/home.html"]},
        "wifi": {"status": "confirmed_cafe_area", "evidence": "Cafe-area card: 'two service counters, a Chesterfield sofa and arm chairs, a number of free standing coffee tables and chairs, and of course, WiFi.'", "captures": ["captures/venues/warehouse-four/home.html"]},
        "recording": {"status": "listed_use", "evidence": "Poddworx podcast production (Warehouse Four group); 'Photography | Film & Video' additional service; film & video production listed among functions.", "captures": ["captures/venues/warehouse-four/home.html"]},
        "catering": {"status": "partners_and_zero_exclusivity", "evidence": "'Catering' in Additional Services; cafe area 'provides a natural focal point for your event's catering requirements'; 'zero exclusivity policy' for clients' own production partners.", "captures": ["captures/venues/warehouse-four/home.html"]},
    },
    "estimated_cost_usd": None,
    "cost_basis": "unknown — no rate published on any captured page (home + location, checked 2026-12-07). Enquiry-based ('to discuss your event requirements'). cost_unknown question raised.",
    "cost_evidence": {"value": None,
                      "status": "No priced terms published. Booking route: website contact/enquiry ('to discuss your event requirements'); no email/phone rendered in the captured text (user@domain.com is template placeholder text only).",
                      "capture": "captures/venues/warehouse-four/home.html",
                      "quotes": ["to discuss your event requirements"]},
    "booking_url": "https://www.warehousefour.com/",
    "booking_path": {
        "official": {"route": "Website enquiry (contact section: 'to discuss your event requirements'); no phone/email rendered in the captured text.",
                     "capture": "captures/venues/warehouse-four/home.html",
                     "quotes": ["to discuss your event requirements"]},
        "agency": {"route": None, "captures": []},
    },
    "opening_hours": "unknown — no opening/access hours published on any captured page.",
    "event_window_status": "unknown",
    "event_window": {
        "supports_09_17_day": "unknown — no access hours or booking windows published on any captured page.",
        "note": "Question for the venue: what are the access hours on a booked event day (09:00-21:00 preferred, 09:00-17:00 acceptable)?",
        "capture": "captures/venues/warehouse-four/home.html",
    },
    "latitude": None,
    "longitude": None,
    "geo": {
        "method": "Nominatim geocode attempted AFTER address verification; no usable hit — the venue publishes only directions (SZR Exit 42, Al Manara Street, near Tom & Serg's), not a street number, and OSM carries no node for 'Warehouse Four'. Coordinates left UNKNOWN (no pin fabricated).",
        "address_verified_from": "captures/venues/warehouse-four/location.html (directions only — no street number)",
        "nominatim_result": "No usable hits (see failed_lookups).",
        "capture": "captures/geo/warehouse-four-nominatim.json",
        "source_capture": "captures/venues/warehouse-four/location.html",
        "failed_lookups": [
            "Query 'Warehouse Four, Al Manara Street, Dubai' -> NO_HITS",
            "Query 'Warehouse 4, Al Quoz, Dubai' -> FALSE POSITIVE: hit was 'Nepex Cargo Warehouse, Al quooz 4, شارع 27 (Street 27), Al Quoz Industrial Area 4' — a different business (cargo wholesale), REJECTED, not used",
            "Query 'Warehouse Four Dubai' -> NO_HITS",
        ],
    },
    "photos": {
        "operator_gallery": {
            "source": "Venue homepage image set (room cards: main floor, cafe area, Green Room, Mezzanine + promo).",
            "count": len(photo_files('warehouse-four/home.html')),
            "files": photo_files('warehouse-four/home.html'),
            "rights": "Warehouse Four's own site; no image-licence statement in the capture — rights recorded as operator-owned, reuse terms unknown.",
            "captures": ["captures/venues/warehouse-four/home.html"],
            "note": "view kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane). Allowlist + visual verification belong to the photo card (#217).",
        },
        "wikimedia": "Not used — the operator's own gallery depicts the venue (rule: Wikimedia only where it depicts the room).",
        "withheld": [],
    },
    "food_drink_checks": {
        "venue_catering": {"status": "partners_and_zero_exclusivity", "detail": "'Catering' is an Additional Service (selected partners); the cafe area 'provides a natural focal point for your event's catering requirements'; 'zero exclusivity policy' for clients' own production partners. No in-house kitchen statement.", "capture": "captures/venues/warehouse-four/home.html", "question": "May the event bring its own caterers under the zero-exclusivity policy, or is a selected partner required? What are the cafe area's service-counter rules?"},
        "delivery_allowed": {"status": "unknown", "detail": "Not stated on any captured page; the zero-exclusivity policy implies outside vendors are welcome but delivery logistics are not published.", "question": "Are catering deliveries and self-arranged outside caterers allowed for a booked event, and until what time?", "captures": ["captures/venues/warehouse-four/home.html"]},
        "alcohol_allowed": {"status": "unknown_event_licence_question", "detail": "No captured page states whether alcohol may be served at private events. Alcohol is an event-licence question — never assumed yes; no bar is described.", "capture": "captures/venues/warehouse-four/home.html", "question": "May alcohol be served at a privately-organised community event (which drinks, who may serve, what licence applies)?"},
    },
    "transit": {
        "status": "unknown",
        "detail": "No Dubai Metro station stated on any captured page. The location page gives road directions only ('just off sheikh zayed road, Exit 42, al manara street'). Parking is documented: 'adjacent to an RTA metered car park good for 90-100 cars. An overflow sandy area is also available accommodating a further 40 cars. For larger events, we have a valet partner available on request.'",
        "question": "Which Dubai Metro station do event attendees use for the Al Manara Street (SZR Exit 42) location, and what is the last-train time on the event day?",
        "captures": ["captures/venues/warehouse-four/location.html", "captures/discovery/dubai-metro-wikipedia.html"],
    },
    "source_url": "https://www.warehousefour.com/",
    "source_title": "Corporate Event Venues in Dubai | Training Room & Meeting Venue for Rent",
    "accessed_on": GEN,
    "candidate_source": cand("Warehouse Four"),
    "sources": [
        {"url": "https://www.warehousefour.com/", "title": "Corporate Event Venues in Dubai | Training Room & Meeting Venue for Rent", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/warehouse-four/home.html", "role": "primary venue page: 4,000sqft + room cards (main floor 2,500sqft, cafe, Green Room, Mezzanine with dimensions), zero-exclusivity policy, Additional Services list (AV, Catering, Valet...), podcast/Poddworx link, RTA parking 90-100 cars + 40 overflow"},
        {"url": "https://www.warehousefour.com/location", "title": "Location — Warehouse Four", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/warehouse-four/location.html", "role": "directions: 'just off sheikh zayed road, Exit 42, al manara street, just around the corner from the popular cafe bistro, Tom & Serg's'"},
        {"url": "captures/geo/warehouse-four-nominatim.json", "title": "Nominatim geocode — Warehouse Four", "http_code": "200", "accessed_on": GEN, "capture": "captures/geo/warehouse-four-nominatim.json", "role": "failed-lookup record (2 NO_HITS + 1 rejected false positive); coordinates unknown"},
    ],
    "needs_human_verify": True,
    "verification_questions": [
        "Cost: no published rental rate. Request a written quote for the 4,000sqft venue (or the 2,500sqft main floor) for a 50-person 09:00-17:00 day in 2027; AED quotes carry the dated FX note in this record.",
        "Capacity: no guest counts published — confirm comfortable seated/standing capacity for 50 attendees across the main floor / cafe / mezzanine configurations.",
        "Address + district: no street number and no district label published (directions only: SZR Exit 42, Al Manara Street) — confirm the exact address and district for 2027 bookings and for geo verification.",
        "Catering: confirm zero-exclusivity covers outside caterers; cafe-area service rules.",
        "Delivery: are catering deliveries and self-arranged caterers allowed, and until what time?",
        "Alcohol: may alcohol be served at a privately-organised community event (event-licence question)?",
        "Recording: confirm recording/streaming of a community event is permitted (podcast/film services are offered).",
        "Screen: what AV/screen equipment is available (partner-supplied 'AV Equipment | Sound & Light'?).",
        "Availability: event-day access hours (09:00-21:00 preferred, 09:00-17:00 acceptable).",
        "Transit: nearest Dubai Metro station (none published).",
    ],
    "verification_question_kinds": ["cost_unknown", "capacity_confirm", "address_conflict", "catering_policy", "delivery", "alcohol_licence", "recording", "screen", "availability", "location"],
    "access_issues": [
        "No street number, district label, or geo pin — OSM carries no node for the venue; three Nominatim queries failed or returned a rejected false positive. Coordinates unknown, not fabricated.",
        "No phone/email rendered in the captured homepage text (contact is a form); template placeholder text ('user@domain.com.') ignored.",
    ],
    "notes": [
        "Rule #168: the rejected false-positive hit's Arabic form 'شارع 27' = 'Street 27' (Al Quoz Industrial Area 4) — a different business, not this venue.",
        "T13's candidate row flagged 'district label not stated in capture' — confirmed at deep-dive: the location page also states no district; honestly stays unknown.",
        "AED quotes for this lane carry the dated FX note: " + FX,
    ],
})
print('wrote', write_rec(rec, 'warehouse-four'))

# ---------------- WH6 (Warehouse 6) ----------------
rec = build({
    "slug": "wh6",
    "name": "WH6 (Warehouse 6)",
    "category": "immersive-projection-event-arena",
    "venue_status_note": "Open. Live venue site (HTTP 200, captured 2026-12-07): 'A transformable immersive event venue: 1,215 m² of arena, 360° projection across every surface, up to 800 guests.' © 2026 Warehouse 6. The venue 'operates from the Active Games venue' (add-on experiences: electric karts, immersive combat arena, arcade, Titanic VR journey).",
    "address": "Warehouse No.6, DM Unit 1-1, Al Quoz, Dubai, UAE",
    "address_note": "Footer statement: 'Warehouse No.6, DM Unit 1-1, Al Quoz, Dubai, UAE'. 'DM Unit 1-1' is the venue's own unit label; no street name published.",
    "address_verified_from": ["captures/venues/wh6/home.html ('Warehouse No.6, DM Unit 1-1, Al Quoz, Dubai, UAE')"],
    "capacity_comfortable": 800,
    "capacity_basis": "venue_claim — 'up to 800 guests' / '800 guests at full capacity' (1,215 m² arena). Full-venue scale: a 50-attendee event is a small fraction of the room — proposal-based hire, confirm minimum spend/buyout terms.",
    "capacity_note": "'1,215 m² of arena' / '800 guests at full capacity'. Brochure promised: 'The WH6 brochure — The venue, what it becomes, formats and capacities' (PDF, not captured as text).",
    "capacity_public_stated": [
        {"space": "Arena (full venue)", "capacity": "'up to 800 guests' / '800 guests at full capacity' / '1,215 m² of arena'",
         "capture": "captures/venues/wh6/home.html",
         "locator": "'A transformable immersive event venue: 1,215 m² of arena, 360° projection across every surface, up to 800 guests.'"},
    ],
    "screen_status": "confirmed (projection) — the venue IS the screen: '360° projection across every surface', 'Wall projections: Every wall becomes a canvas', 'Floor projections', 'laser projectors', 'Technical production: Projection, rigging, show control and crew, handled in-house', spec sheet covers 'Dimensions, projection, media server, audio and lighting'. Note the venue's own framing: 'Warehouse 6 is not a ballroom with a screen in it.'",
    "wifi_status": "unknown — no Wi-Fi statement on any captured page.",
    "catering_policy": "catering_arranged_via_events_team — 'Catering and full food-and-beverage service can also be arranged through our events team as part of your proposal.' External-caterer rules not published.",
    "recording_suitability": "unknown — no recording/streaming statement on any captured page.",
    "technical_facts": {
        "screen": {"status": "confirmed_projection", "evidence": "'360° projection across every surface'; wall + floor projections; laser projectors; in-house 'Projection, rigging, show control and crew'; spec sheet: 'Dimensions, projection, media server, audio and lighting'.", "captures": ["captures/venues/wh6/home.html"]},
        "wifi": {"status": "unknown", "evidence": "No Wi-Fi statement captured.", "captures": []},
        "recording": {"status": "unknown", "evidence": "No recording statement captured.", "captures": []},
        "catering": {"status": "arranged_via_events_team", "evidence": "'Catering and full food-and-beverage service can also be arranged through our events team as part of your proposal.'", "captures": ["captures/venues/wh6/home.html"]},
    },
    "estimated_cost_usd": None,
    "cost_basis": "unknown — proposal-based: 'tell us about your event and we'll respond with a tailored proposal within one business day'; no rate published on any captured page. cost_unknown question raised.",
    "cost_evidence": {"value": None,
                      "status": "No priced terms published. 'Request a Proposal' CTA; tour booking CTA; phone +971 54 586 9986; WhatsApp/SMS option on the enquiry form.",
                      "capture": "captures/venues/wh6/home.html",
                      "quotes": ["+971 54 586 9986", "we'll respond with a tailored proposal within one business day"]},
    "booking_url": "https://www.wh6.ae/",
    "booking_path": {
        "official": {"route": "Enquiry form on the venue site (event type, expected guests, preferred/alternative tour date) + 'Book an Immersive Venue Tour' + phone +971 54 586 9986; WhatsApp/SMS reply option offered.",
                     "capture": "captures/venues/wh6/home.html",
                     "quotes": ["+971 54 586 9986"]},
        "agency": {"route": None, "captures": []},
    },
    "opening_hours": "unknown — no opening/access hours published on any captured page.",
    "event_window_status": "unknown",
    "event_window": {
        "supports_09_17_day": "unknown — no access hours or booking windows published on any captured page.",
        "note": "Question for the venue: what are the access hours on a booked event day (09:00-21:00 preferred, 09:00-17:00 acceptable)?",
        "capture": "captures/venues/wh6/home.html",
    },
    "latitude": None,
    "longitude": None,
    "geo": {
        "method": "Nominatim geocode attempted AFTER address verification; no hits — 'Warehouse No.6, DM Unit 1-1, Al Quoz' is not carried in OSM. Coordinates left UNKNOWN (no pin fabricated).",
        "address_verified_from": "captures/venues/wh6/home.html ('Warehouse No.6, DM Unit 1-1, Al Quoz, Dubai, UAE')",
        "nominatim_result": "No hits (see failed_lookups).",
        "capture": "captures/geo/wh6-nominatim.json",
        "source_capture": "captures/venues/wh6/home.html",
        "failed_lookups": ["Query 'Warehouse No.6, DM Unit 1-1, Al Quoz, Dubai' -> NO_HITS"],
    },
    "photos": {
        "operator_gallery": {
            "source": "Venue homepage image set + brochure/spec-sheet CTAs (PDFs not captured as images).",
            "count": len(photo_files('wh6/home.html')),
            "files": photo_files('wh6/home.html'),
            "rights": "Warehouse 6's own site; no image-licence statement in the capture — rights recorded as operator-owned, reuse terms unknown.",
            "captures": ["captures/venues/wh6/home.html"],
            "note": "view kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane). Allowlist + visual verification belong to the photo card (#217).",
        },
        "wikimedia": "Not used — the operator's own gallery depicts the venue (rule: Wikimedia only where it depicts the room).",
        "withheld": [],
    },
    "food_drink_checks": {
        "venue_catering": {"status": "catering_arranged_via_events_team", "detail": "'Catering and full food-and-beverage service can also be arranged through our events team as part of your proposal.' No external-caterer statement.", "capture": "captures/venues/wh6/home.html", "question": "Is catering mandatory through the events team, or may a privately-organised event bring its own caterers?"},
        "delivery_allowed": {"status": "unknown", "detail": "Not stated on any captured page.", "question": "Are catering deliveries and self-arranged outside caterers allowed for a booked event, and until what time?", "captures": []},
        "alcohol_allowed": {"status": "unknown_event_licence_question", "detail": "No captured page states whether alcohol may be served at private events ('full food-and-beverage service' is offered but alcohol is never named). Never assumed.", "capture": "captures/venues/wh6/home.html", "question": "May alcohol be served at a privately-organised community event (which drinks, who may serve, what licence applies)?"},
    },
    "transit": {
        "status": "unknown",
        "detail": "No Dubai Metro station or transit directions stated on any captured page. The venue is 'Warehouse No.6, DM Unit 1-1, Al Quoz'.",
        "question": "Which Dubai Metro station do event attendees use for Warehouse No.6, DM Unit 1-1, Al Quoz, and what is the last-train time on the event day?",
        "captures": ["captures/discovery/dubai-metro-wikipedia.html"],
    },
    "source_url": "https://www.wh6.ae/",
    "source_title": "WH6 - Warehouse 6 | Transformable Immersive Event Venue in Dubai",
    "accessed_on": GEN,
    "candidate_source": cand("WH6 (Warehouse 6)"),
    "sources": [
        {"url": "https://www.wh6.ae/", "title": "WH6 - Warehouse 6 | Transformable Immersive Event Venue in Dubai", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/wh6/home.html", "role": "primary venue page: 1,215 m² / 800 guests / 360° projection, address footer (Warehouse No.6, DM Unit 1-1, Al Quoz), catering via events team, proposal route, phone +971 54 586 9986, Active Games add-ons, brochure + spec-sheet CTAs"},
        {"url": "captures/geo/wh6-nominatim.json", "title": "Nominatim geocode — WH6", "http_code": "200", "accessed_on": GEN, "capture": "captures/geo/wh6-nominatim.json", "role": "failed-lookup record (NO_HITS); coordinates unknown"},
    ],
    "needs_human_verify": True,
    "verification_questions": [
        "Cost: proposal-based, no published rate. Request a written proposal for a 50-person 09:00-17:00 day in 2027 — the venue is an 800-guest/1,215 m² arena, so confirm minimum spend/buyout terms against the USD 5,000 soft budget; AED quotes carry the dated FX note in this record.",
        "Catering: is catering mandatory through the events team, or may outside caterers operate?",
        "Delivery: are catering deliveries and self-arranged caterers allowed, and until what time?",
        "Alcohol: may alcohol be served at a privately-organised community event (event-licence question)?",
        "Recording: is recording/streaming of a community event permitted?",
        "Capacity: formats and capacities brochure ('The venue, what it becomes, formats and capacities') — confirm configurations for a 50-person session.",
        "Availability: event-day access hours (09:00-21:00 preferred, 09:00-17:00 acceptable).",
        "Transit + location: nearest Dubai Metro station (none published; OSM has no pin for DM Unit 1-1).",
    ],
    "verification_question_kinds": ["cost_unknown", "catering_policy", "delivery", "alcohol_licence", "recording", "capacity_confirm", "availability", "location"],
    "access_issues": [
        "No geo pin in OSM (NO_HITS) — coordinates unknown, not fabricated.",
        "No opening hours, Wi-Fi, or recording specification published.",
        "Brochure and technical spec sheet are PDF downloads — not captured as text in this lane.",
    ],
    "notes": [
        "Rule #168: no Arabic-script venue names in the captures used.",
        "Scale flag (not a recommendation): 800-guest full-venue arena vs a 50-attendee brief — the proposal route should clarify whether partial hire is possible.",
        "AED quotes for this lane carry the dated FX note: " + FX,
    ],
})
print('wrote', write_rec(rec, 'wh6'))

# ---------------- Soulful Industrial Warehouse ----------------
soul_jsonld_images = [
    "https://d1ih9tlfsfrtid.cloudfront.net/Gxe1XaUQq6hQStDbmoAQ_IMG_9840.jpg",
    "https://d1ih9tlfsfrtid.cloudfront.net/6IRmZdPSBmw1LhdZYBff_8J1A1393.jpg",
    "https://d1ih9tlfsfrtid.cloudfront.net/D0XotW9cTgCDYMCIUB3F_39435_03.jpg",
    "https://d1ih9tlfsfrtid.cloudfront.net/tczZycOZSmi1ul2bsYCh_39435_03.jpg",
    "https://d1ih9tlfsfrtid.cloudfront.net/YtrCqEqiSZy4vwtDE5kn_IMG_2944.jpg",
    "https://d1ih9tlfsfrtid.cloudfront.net/PpvfVrhRLSHa3GhEHRvw_39435_06.jpg",
    "https://d1ih9tlfsfrtid.cloudfront.net/755rNcAQFCCOSMm5vh2Q_39435_06.jpg",
    "https://d1ih9tlfsfrtid.cloudfront.net/xOZuUtTKROOOEkxV25zV_39435_09.jpg",
    "https://d1ih9tlfsfrtid.cloudfront.net/7z2AKmwQkGDE2QJxwUG0_39435_08.jpg",
    "https://d1ih9tlfsfrtid.cloudfront.net/eWQIbNB2RHW6SezCcl4v_IMG_9849.jpg",
]
soul_files = [{"file": u.rsplit('/', 1)[-1], "url": u, "http_status": head_status(u),
               "verified_on": GEN, "capture": "captures/venues/soulful-industrial-warehouse/storefront-listing.html",
               "view_kind": "venue-view (filename/alt-derived; not visually verified) — venue image from the listing's JSON-LD image array"}
              for u in soul_jsonld_images]
soul_usd = round(4800 * 0.272294, 2)  # 1307.01
rec = build({
    "slug": "soulful-industrial-warehouse",
    "name": "Soulful Industrial Warehouse",
    "category": "industrial-event-warehouse-marketplace",
    "venue_status_note": "Open per listing. Documented ONLY via the Storefront marketplace listing (thestorefront.com, HTTP 200 captured 2026-12-07); no venue-own website was found or captured in this lane. Listing JSON-LD LocalBusiness describes: 'A Soulful, Story-Driven Warehouse Venue in the Heart of Al Quoz, Dubai, UAE ... Nestled in a 3,500 sqft industrial warehouse in Al Quoz ... With a built-in café, artisanal decor'.",
    "address": "Al Quoz, Dubai (city-level only — no street address published)",
    "address_note": "The listing publishes city-level address only (JSON-LD PostalAddress: addressLocality Dubai, addressRegion Dubai, addressCountry AE). District: 'Al Quoz' per the listing title and body; NO sub-district is stated for this venue in the captured text. Conflict flag: T13's candidate row says 'Al Quoz 3, Dubai (per the listing)' — the only 'Al Quoz 3' text in the capture belongs to a RELATED-space card ('Spacious Event and Photo Studio in Al Quoz 3 Dubai / منطقة القوز الصناعية 3, دبي · 305 m²' = 'Al Quoz Industrial Area 3, Dubai · 305 m²'), not to this venue; T13's sub-district attribution appears to have picked up that card — recorded, not resolved.",
    "address_verified_from": [
        "captures/venues/soulful-industrial-warehouse/storefront-listing.html (JSON-LD LocalBusiness address: Dubai; body: 'in the Heart of Al Quoz, Dubai, UAE')",
    ],
    "capacity_comfortable": None,
    "capacity_basis": "unknown — the listing's embedded data states capacity null ('capacity\":null,\"standing_capacity\":null'); no guest figure in the visible text.",
    "capacity_note": "Size figure: '3,500 sqft industrial warehouse' (listing body; JSON-LD description truncated at the same figure). Capacity question raised. (The '305 m²' figure in the capture belongs to a related-space card, not this venue.)",
    "capacity_public_stated": [
        {"space": "Warehouse", "capacity": "'3,500 sqft industrial warehouse' (size only; capacity figures not published — listing data capacity:null)",
         "capture": "captures/venues/soulful-industrial-warehouse/storefront-listing.html",
         "locator": "'Nestled in a 3,500 sqft industrial warehouse in Al Quoz' + JSON-LD LocalBusiness description"},
    ],
    "screen_status": "unknown — no AV/screen statement on the listing.",
    "wifi_status": "unknown — no Wi-Fi statement on the listing (visible amenities: 'Handicap Accessible, Air Conditioning, Security System'; the full amenity list is behind a JS 'Show all amenities' control that did not render in the capture).",
    "catering_policy": "unknown — 'With a built-in café' is a stated space feature, but no catering policy (in-house / partners / external) is published.",
    "recording_suitability": "unknown — no recording statement on the listing.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "No AV/screen statement on the listing.", "captures": []},
        "wifi": {"status": "unknown", "evidence": "No Wi-Fi statement; full amenity list behind a JS control.", "captures": []},
        "recording": {"status": "unknown", "evidence": "No recording statement.", "captures": []},
        "catering": {"status": "unknown", "evidence": "'built-in café' stated as a space feature; no catering policy.", "captures": ["captures/venues/soulful-industrial-warehouse/storefront-listing.html"]},
    },
    "estimated_cost_usd": soul_usd,
    "cost_basis": "Storefront listing JSON-LD priceRange: 'from 4.800AED / day' (= from 4,800 AED/day). Listing body adds: 'Rates vary by date' and 'VAT is not included. It will be added to your final quote.' Orientation only: 1 day at the from-price; confirm 2027 pricing with the owner.",
    "cost_local_amount": 4800,
    "cost_local_currency": "AED",
    "hourly_rate_usd": None,
    "estimated_hours": None,
    "rate_estimate_note": "Published from-price 4,800 AED/day (JSON-LD priceRange 'from 4.800AED / day'), VAT excluded, rates vary by date. USD conversion at the dated FX note below is orientation only: 4,800 AED ≈ 1,307.01 USD/day (within the USD 5,000 soft budget before VAT). No hourly rate published.",
    "hourly_rate_local": None,
    "rate_currency": "AED",
    "cost_rate_unit": "day",
    "cost_evidence": {"value": "from 4.800AED / day",
                      "status": "Published from-price in the listing's JSON-LD LocalBusiness priceRange; listing body: 'Price available upon request', 'Rates vary by date', 'VAT is not included. It will be added to your final quote.'",
                      "capture": "captures/venues/soulful-industrial-warehouse/storefront-listing.html",
                      "quotes": ["from 4.800AED / day", "VAT is not included. It will be added to your final quote.", "Rates vary by date"]},
    "booking_url": "https://www.thestorefront.com/spaces/united-arab-emirates/dubai/dubai/59501-soulful-industrial-warehouse-venue",
    "booking_path": {
        "official": {"route": "Storefront marketplace enquiry: 'Send a request to the owner with no commitment to pay.' / 'Ask questions and visit the space.' / 'Book the space as easily as a hotel room.' No venue-own contact details published in the capture.",
                     "capture": "captures/venues/soulful-industrial-warehouse/storefront-listing.html",
                     "quotes": ["Send a request to the owner with no commitment to pay.", "Book the space as easily as a hotel room."]},
        "agency": {"route": "The listing itself IS the marketplace channel (Storefront / PopUp Immo, Inc., EAA Licence Number: C-075131 per footer).", "captures": ["captures/venues/soulful-industrial-warehouse/storefront-listing.html"]},
    },
    "opening_hours": "Listing 'Operating hours: 12:00 AM – 11:00 PM' (00:00-23:00).",
    "event_window_status": "likely",
    "event_window": {
        "supports_09_17_day": "likely — the listing publishes operating hours 12:00 AM – 11:00 PM (00:00-23:00), which covers a 09:00-21:00 day; marketplace listing only — confirm with the owner.",
        "note": "Question for the owner: confirm event-day access hours (09:00-21:00 preferred, 09:00-17:00 acceptable) and any curfew (hours end 23:00).",
        "capture": "captures/venues/soulful-industrial-warehouse/storefront-listing.html",
    },
    "latitude": 25.1293815311848,
    "longitude": 55.2329155360424,
    "geo": {
        "method": "Operator-published pin: the listing's JSON-LD LocalBusiness carries GeoCoordinates (latitude 25.1293815311848, longitude 55.2329155360424) — recorded as the venue's own published coordinates. Address is city-level only (Dubai), so no Nominatim address geocode was possible; a Nominatim name query also returned NO_HITS (recorded). The pin is NOT independently address-verified — flagged.",
        "address_verified_from": "captures/venues/soulful-industrial-warehouse/storefront-listing.html (JSON-LD GeoCoordinates + city-level PostalAddress only)",
        "nominatim_result": "No hits on the name query (see failed_lookups).",
        "capture": "captures/geo/soulful-industrial-warehouse-nominatim.json",
        "source_capture": "captures/venues/soulful-industrial-warehouse/storefront-listing.html (JSON-LD GeoCoordinates)",
        "failed_lookups": ["Query 'Soulful Industrial Warehouse, Al Quoz, Dubai' -> NO_HITS", "No street address published, so an address-level geocode was not possible."],
    },
    "photos": {
        "operator_gallery": {
            "source": "Listing's JSON-LD LocalBusiness image array (10 venue photos on Cloudfront) — the venue's own uploaded images as published by the owner through Storefront. Page-scan candidates additionally include RELATED-space cards (excluded here to avoid cross-listing contamination).",
            "count": len(soul_files),
            "files": soul_files,
            "rights": "Uploaded by the venue owner through Storefront (PopUp Immo, Inc.); no image-licence statement in the capture — reuse terms unknown.",
            "captures": ["captures/venues/soulful-industrial-warehouse/storefront-listing.html"],
            "note": "view kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane); filenames carry no descriptive hints (IMG_xxxx patterns). Allowlist + visual verification belong to the photo card (#217).",
        },
        "wikimedia": "Not used — the operator's own images are on the listing (rule: Wikimedia only where it depicts the room).",
        "withheld": [],
    },
    "food_drink_checks": {
        "venue_catering": {"status": "unknown", "detail": "'With a built-in café' is a stated space feature; no catering policy (in-house / partners / external) published.", "capture": "captures/venues/soulful-industrial-warehouse/storefront-listing.html", "question": "Does the built-in café operate for events? May the owner's event bring its own caterers?"},
        "delivery_allowed": {"status": "unknown", "detail": "Not stated on the listing.", "question": "Are catering deliveries and self-arranged outside caterers allowed for a booked event, and until what time?", "captures": []},
        "alcohol_allowed": {"status": "unknown_event_licence_question", "detail": "No captured text states whether alcohol may be served at private events. Never assumed.", "capture": "captures/venues/soulful-industrial-warehouse/storefront-listing.html", "question": "May alcohol be served at a privately-organised community event (which drinks, who may serve, what licence applies)?"},
    },
    "transit": {
        "status": "unknown",
        "detail": "No Dubai Metro station or transit directions stated on the listing. The venue is in Al Quoz (sub-district not stated).",
        "question": "Which Dubai Metro station do event attendees use, and what is the last-train time on the event day? (Also confirm the venue's exact street address — the listing publishes city-level only.)",
        "captures": ["captures/discovery/dubai-metro-wikipedia.html"],
    },
    "source_url": "https://www.thestorefront.com/spaces/united-arab-emirates/dubai/dubai/59501-soulful-industrial-warehouse-venue",
    "source_title": "Soulful Industrial Warehouse Venue in Al Quoz — Perfect for Creative Events & Brand Activations | Storefront",
    "accessed_on": GEN,
    "candidate_source": cand("Soulful Industrial Warehouse (Storefront listing)"),
    "sources": [
        {"url": "https://www.thestorefront.com/spaces/united-arab-emirates/dubai/dubai/59501-soulful-industrial-warehouse-venue", "title": "Soulful Industrial Warehouse Venue in Al Quoz — Perfect for Creative Events & Brand Activations | Storefront", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/soulful-industrial-warehouse/storefront-listing.html", "role": "sole source in this lane: 3,500 sqft warehouse + built-in café, amenities (Handicap Accessible, Air Conditioning, Security System), operating hours 12:00 AM – 11:00 PM, rental duration 1 day – 3 months, JSON-LD LocalBusiness (geo 25.1293815311848/55.2329155360424, priceRange 'from 4.800AED / day', capacity null), marketplace booking flow, VAT/rates notes"},
        {"url": "captures/geo/soulful-industrial-warehouse-nominatim.json", "title": "Nominatim geocode — Soulful Industrial Warehouse", "http_code": "200", "accessed_on": GEN, "capture": "captures/geo/soulful-industrial-warehouse-nominatim.json", "role": "failed-lookup record (NO_HITS); pin taken from operator-published JSON-LD GeoCoordinates instead"},
    ],
    "needs_human_verify": True,
    "verification_questions": [
        "Cost: confirm 2027 pricing — only published figure is the listing from-price 'from 4.800AED / day' (VAT excluded, rates vary by date); request a written owner quote for a 50-person 09:00-17:00 day. AED quotes carry the dated FX note in this record.",
        "Address: no street address published (city-level only) — confirm the exact street address and district (T13's 'Al Quoz 3' attribution appears to come from a related-space card, not this venue).",
        "Capacity: listing data states capacity null — confirm comfortable capacity for 50 attendees (3,500 sqft warehouse).",
        "Catering: does the built-in café operate for events; may outside caterers operate?",
        "Delivery: are catering deliveries and self-arranged caterers allowed, and until what time?",
        "Alcohol: may alcohol be served at a privately-organised community event (event-licence question)?",
        "Recording: is recording/streaming permitted (any AV/screen on site?).",
        "Availability: confirm access hours against the listed 12:00 AM – 11:00 PM window.",
        "Transit: nearest Dubai Metro station (none published).",
    ],
    "verification_question_kinds": ["cost_unknown", "address_conflict", "capacity_confirm", "catering_policy", "delivery", "alcohol_licence", "recording", "availability", "location"],
    "access_issues": [
        "Marketplace-only documentation: no venue-own website found or captured in this lane; all facts come from the Storefront listing.",
        "Full amenity list behind a JS 'Show all amenities' control that did not render — amenities recorded as the visible three only.",
        "No street address → no address-level geo verification; pin is operator-published JSON-LD coordinates, not independently verified.",
        "No geo pin in OSM (name query NO_HITS).",
    ],
    "notes": [
        "Rule #168: Arabic forms in the capture belong to a RELATED-space card and are translated there: 'منطقة القوز الصناعية 3, دبي' = 'Al Quoz Industrial Area 3, Dubai'. The venue's own text is English.",
        "Storefront footer licence: 'EAA Licence Number: C-075131' (PopUp Immo, Inc.) — platform context, not venue context.",
        "Listing published_at data: '2025-08-14' (listing freshness context).",
        "AED quotes for this lane carry the dated FX note: " + FX,
    ],
})
print('wrote', write_rec(rec, 'soulful-industrial-warehouse'))

# ---------------- eventspace.ae ----------------
rec = build({
    "slug": "eventspace-warehouse",
    "name": "eventspace.ae warehouse",
    "category": "blank-canvas-warehouse-event-space",
    "venue_status_note": "Open per venue site (HTTP 200, captured 2026-12-07): 'eventspace.ae is a blank-canvas warehouse venue in Al Quoz, Dubai: an alternative to the hotel ballroom for brands, producers and planners who want room to build their own show.'",
    "address": "Al Quoz, Dubai (no street address published on the venue site)",
    "address_note": "The homepage names the district ('Al Quoz, Dubai') but publishes no street address; booking runs through WhatsApp. Address question raised; geo left unknown (no address to verify, name query NO_HITS).",
    "address_verified_from": ["captures/venues/eventspace-warehouse/home.html ('Warehouse event space for rent in Al Quoz, Dubai' / 'blank-canvas warehouse venue in Al Quoz, Dubai')"],
    "capacity_comfortable": None,
    "capacity_basis": "unknown — no guest counts or floor area published on any captured page.",
    "capacity_note": "Space layout published qualitatively: 'The main hall opens onto a mezzanine level, with a reception, lounge, changing rooms, catering kitchen and restrooms all on site.' Enquiry flow asks for 'event type, date and guest count' — the venue expects guest counts at enquiry. Capacity question raised.",
    "capacity_public_stated": [],
    "screen_status": "unknown — AV is partner-supplied ('work with our partners for AV, staging and [more]'); no in-house screen specification published.",
    "wifi_status": "unknown — no Wi-Fi statement on any captured page.",
    "catering_policy": "outside_caterers_allowed — 'Catering kitchen: A prep kitchen for your caterer to plate and serve on site.' The venue explicitly supports bringing your own caterer.",
    "recording_suitability": "recording_listed_as_category — 'Photography & Film Productions' is a listed event category; whether recording of a privately-organised community event is permitted needs confirmation.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "'Bring your own suppliers or work with our partners for AV, staging and [more]' — partner-supplied AV; no in-house specification.", "captures": ["captures/venues/eventspace-warehouse/home.html"]},
        "wifi": {"status": "unknown", "evidence": "No Wi-Fi statement captured.", "captures": []},
        "recording": {"status": "listed_use", "evidence": "'Photography & Film Productions' listed among event categories.", "captures": ["captures/venues/eventspace-warehouse/home.html"]},
        "catering": {"status": "outside_caterers_allowed", "evidence": "'Catering kitchen: A prep kitchen for your caterer to plate and serve on site.'", "captures": ["captures/venues/eventspace-warehouse/home.html"]},
    },
    "estimated_cost_usd": None,
    "cost_basis": "unknown — quote via WhatsApp: 'Message us on WhatsApp with your event type, date and guest count, and we'll reply with availability and a venue quote.' No rate published. cost_unknown question raised.",
    "cost_evidence": {"value": None,
                      "status": "No priced terms published on any captured page. WhatsApp enquiry route only (+971 54 308 2957).",
                      "capture": "captures/venues/eventspace-warehouse/home.html",
                      "quotes": ["+971 54 308 2957", "we'll reply with availability and a venue quote"]},
    "booking_url": "https://eventspace.ae/",
    "booking_path": {
        "official": {"route": "WhatsApp enquiry: 'Check availability on WhatsApp' / 'Message us on WhatsApp with your event type, date and guest count, and we'll reply with availability and a venue quote.' Phone +971 54 308 2957.",
                     "capture": "captures/venues/eventspace-warehouse/home.html",
                     "quotes": ["+971 54 308 2957"]},
        "agency": {"route": None, "captures": []},
    },
    "opening_hours": "unknown — no opening/access hours published on any captured page.",
    "event_window_status": "unknown",
    "event_window": {
        "supports_09_17_day": "unknown — no access hours or booking windows published on any captured page.",
        "note": "Question for the venue: what are the access hours on a booked event day (09:00-21:00 preferred, 09:00-17:00 acceptable)?",
        "capture": "captures/venues/eventspace-warehouse/home.html",
    },
    "latitude": None,
    "longitude": None,
    "geo": {
        "method": "Nominatim geocode attempted AFTER address verification; no address exists to verify (district only) and the name query returned NO_HITS. Coordinates left UNKNOWN (no pin fabricated).",
        "address_verified_from": "captures/venues/eventspace-warehouse/home.html (district 'Al Quoz, Dubai' only — no street address)",
        "nominatim_result": "No hits (see failed_lookups).",
        "capture": "captures/geo/eventspace-warehouse-nominatim.json",
        "source_capture": "captures/venues/eventspace-warehouse/home.html",
        "failed_lookups": ["Query 'eventspace.ae warehouse Al Quoz Dubai' -> NO_HITS"],
    },
    "photos": {
        "operator_gallery": {
            "source": "Venue homepage gallery ('The main hall, the floor and the mezzanine. Select a photo to view it full size.').",
            "count": len(photo_files('eventspace-warehouse/home.html')),
            "files": photo_files('eventspace-warehouse/home.html'),
            "rights": "eventspace.ae's own site; no image-licence statement in the capture — rights recorded as operator-owned, reuse terms unknown.",
            "captures": ["captures/venues/eventspace-warehouse/home.html"],
            "note": "view kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane). Allowlist + visual verification belong to the photo card (#217).",
        },
        "wikimedia": "Not used — the operator's own gallery depicts the venue (rule: Wikimedia only where it depicts the room).",
        "withheld": [],
    },
    "food_drink_checks": {
        "venue_catering": {"status": "outside_caterers_allowed", "detail": "'Catering kitchen: A prep kitchen for your caterer to plate and serve on site.' The venue explicitly supports the event's own caterer.", "capture": "captures/venues/eventspace-warehouse/home.html", "question": "Confirm prep-kitchen access rules for an outside caterer (hours, equipment, cleanup)."},
        "delivery_allowed": {"status": "likely_allowed_not_stated", "detail": "'Bring your own suppliers' is stated for AV/staging; the prep-kitchen-for-your-caterer offer implies outside food supply is welcome, but delivery logistics/timing are not published.", "question": "Are catering deliveries and self-arranged outside caterers allowed for a booked event, and until what time?", "captures": ["captures/venues/eventspace-warehouse/home.html"]},
        "alcohol_allowed": {"status": "unknown_event_licence_question", "detail": "No captured page states whether alcohol may be served at private events. Never assumed.", "capture": "captures/venues/eventspace-warehouse/home.html", "question": "May alcohol be served at a privately-organised community event (which drinks, who may serve, what licence applies)?"},
    },
    "transit": {
        "status": "unknown",
        "detail": "No Dubai Metro station or transit directions stated on any captured page. The venue is in Al Quoz (no street address published).",
        "question": "Which Dubai Metro station do event attendees use for the venue, and what is the last-train time on the event day? (Also confirm the street address — the site publishes district only.)",
        "captures": ["captures/discovery/dubai-metro-wikipedia.html"],
    },
    "source_url": "https://eventspace.ae/",
    "source_title": "Warehouse Event Space for Rent in Al Quoz, Dubai | eventspace.ae",
    "accessed_on": GEN,
    "candidate_source": cand("eventspace.ae warehouse"),
    "sources": [
        {"url": "https://eventspace.ae/", "title": "Warehouse Event Space for Rent in Al Quoz, Dubai | eventspace.ae", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/eventspace-warehouse/home.html", "role": "primary venue page: blank-canvas offer, hall + mezzanine + reception/lounge/changing rooms/catering kitchen/restrooms, 'Bring your own suppliers', 'A prep kitchen for your caterer to plate and serve on site', event categories (incl. Photography & Film Productions), WhatsApp booking +971 54 308 2957"},
        {"url": "captures/geo/eventspace-warehouse-nominatim.json", "title": "Nominatim geocode — eventspace.ae warehouse", "http_code": "200", "accessed_on": GEN, "capture": "captures/geo/eventspace-warehouse-nominatim.json", "role": "failed-lookup record (NO_HITS); coordinates unknown"},
    ],
    "needs_human_verify": True,
    "verification_questions": [
        "Cost: no published rate. Request a venue quote via WhatsApp for a 50-person 09:00-17:00 day in 2027; AED quotes carry the dated FX note in this record.",
        "Address: no street address published (district only) — confirm the exact address for 2027 bookings and geo verification.",
        "Capacity: no guest counts or floor area published — confirm comfortable capacity for 50 attendees (main hall + mezzanine).",
        "Catering: confirm prep-kitchen rules for an outside caterer (hours, equipment, cleanup).",
        "Delivery: are catering deliveries and self-arranged caterers allowed, and until what time?",
        "Alcohol: may alcohol be served at a privately-organised community event (event-licence question)?",
        "Recording: confirm recording/streaming of a community event is permitted ('Photography & Film Productions' is a listed category).",
        "Screen: what AV/screen options do partners supply (none in-house published)?",
        "Availability: event-day access hours (09:00-21:00 preferred, 09:00-17:00 acceptable).",
        "Transit: nearest Dubai Metro station (none published).",
    ],
    "verification_question_kinds": ["cost_unknown", "address_conflict", "capacity_confirm", "catering_policy", "delivery", "alcohol_licence", "recording", "screen", "availability", "location"],
    "access_issues": [
        "No street address published — geo unknown, name query NO_HITS.",
        "No opening hours, Wi-Fi, or capacity published.",
        "Booking runs through WhatsApp only (no email/website form captured).",
    ],
    "notes": [
        "Rule #168: no Arabic-script venue names in the captures used.",
        "AED quotes for this lane carry the dated FX note: " + FX,
    ],
})
print('wrote', write_rec(rec, 'eventspace-warehouse'))