#!/usr/bin/env python3
"""T14 build: Alserkal Avenue + The Fridge Warehouse (Al Quoz batch part 1)."""
import sys, os, json
sys.path.insert(0, '/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
from t14rec import build, write_rec, load_candidates

CANDS = {c['name']: c for c in load_candidates()['candidates']}
PHOTOS = json.load(open('.photos_cache.json'))
GEN = '2026-12-07'
FX_NOTE = ("AED->USD reference rate 0.272294 (1 AED = 0.272294 USD), captured 2026-12-07 "
           "(open.er-api.com daily feed, time_last_update_utc Mon, 07 Dec 2026 00:02:31 +0000); "
           "capture: captures/venues/fx-aed-usd-2026-12-07.json. Used only for orientation — "
           "venue quotes remain in AED and must be re-quoted for 2027.")

def cand(name):
    c = CANDS[name]
    return {"name": c['name'], "source_url": c['source_url'], "accessed_on": c['accessed_on'],
            "capture": c['capture'], "capacity_public": c.get('capacity_published'),
            "fit_reason": c.get('fit_reason')}

# ---------------- Alserkal Avenue ----------------
alserkal_spaces = [
    {"space": "Warehouse 46", "capacity": "Size: 360sqm; 'Up to 300 pax'",
     "capture": "captures/venues/alserkal-avenue/venue-warehouse-46.html",
     "locator": "'Shell & core; natural light with mezzanine floor / Size: 360sqm / CAPACITY / Up to 300 pax'"},
    {"space": "A1 Space", "capacity": "Size: 520sqm; 'Up to 300 pax'",
     "capture": "captures/venues/alserkal-avenue/venue-a1-space.html",
     "locator": "'Size: 520sqm / CAPACITY / Up to 300 pax'"},
    {"space": "Jossa Space", "capacity": "Size: 320sqm; capacity figure NOT stated on the page",
     "capture": "captures/venues/alserkal-avenue/venue-jossa-space.html",
     "locator": "'Natural light with mezzanine floor and subdivided into small rooms / Size: 320sqm / CAPACITY' (no figure follows)"},
    {"space": "The Yard", "capacity": "Size: 369sqm of usable space; 'Up to 2,000 pax standing; 600 pax seated'",
     "capture": "captures/venues/alserkal-avenue/venue-the-yard.html",
     "locator": "'Size: 369sqm of usable space / CAPACITY / Up to 2,000 pax standing; 600 pax seated'"},
    {"space": "Concrete", "capacity": "600sqm of usable space; 'Up to 600 pax standing; 300 pax seated'",
     "capture": "captures/venues/alserkal-avenue/venue-concrete.html",
     "locator": "'600sqm of usable space / CAPACITY / Up to 600 pax standing; 300 pax seated'"},
]

ph = {}
for space, key in [('Warehouse 46', 'warehouse-46'), ('A1 Space', 'a1-space'), ('Jossa Space', 'jossa-space'),
                   ('The Yard', 'the-yard'), ('Concrete', 'concrete')]:
    e = PHOTOS['alserkal'][key]
    ph[space] = {"file": e['file'], "url": e['url'], "http_status": e.get('http_status'),
                 "verified_on": GEN, "capture": f"captures/venues/alserkal-avenue/venue-{key}.html",
                 "view_kind": "venue-view (filename/alt-derived; not visually verified) — space-specific hero image"}

rec_a = build({
    "slug": "alserkal-avenue",
    "name": "Alserkal Avenue",
    "category": "arts-district-event-spaces",
    "venue_status_note": "Open. Alserkal Avenue is an arts and culture district in Al Quoz whose Events team facilitates private events across five bookable spaces (Warehouse 46, A1 Space, Jossa Space, The Yard, Concrete). Venue pages live and reachable (HTTP 200, captured 2026-12-07).",
    "address": "Alserkal Avenue, Al Quoz 1, Dubai (three entrances: 17th Street, 6A Street and First Al Khail Street)",
    "address_note": "District resolved at deep-dive: 'Alserkal Avenue is located in the Al Quoz industrial area of Dubai' (venue's own plan-your-visit page); Nominatim places Al Serkal Street in 'Al Quoz Industrial Area 1'. No street number published for the avenue itself.",
    "address_verified_from": [
        "captures/venues/alserkal-avenue/plan-your-visit.html ('Alserkal Avenue is located in the Al Quoz industrial area of Dubai. The Avenue is served by three entrances - on 17th Street, 6A Street and First Al Khail Street in Al Quoz 1.')",
        "captures/venues/alserkal-avenue/contact-us.html (contact block for Alserkal Avenue LLC)",
    ],
    "capacity_comfortable": 300,
    "capacity_basis": "venue_claim — smallest published per-space figure ('Up to 300 pax', Warehouse 46 and A1 Space); the smallest space (Jossa Space, 320sqm) publishes no capacity figure. A 50-attendee event fits every published space with large margin.",
    "capacity_note": "Five bookable spaces, one Events team, one enquiry route (T13 dedup kept them as ONE row). Per-space figures: Warehouse 46 'Up to 300 pax' (360sqm); A1 Space 'Up to 300 pax' (520sqm); Jossa Space capacity not stated (320sqm); The Yard 'Up to 2,000 pax standing; 600 pax seated' (369sqm usable); Concrete 'Up to 600 pax standing; 300 pax seated' (600sqm usable). Avenue-wide the venues page says spaces range 'from 320 to 1,400 square meters'.",
    "capacity_public_stated": alserkal_spaces + [
        {"space": "Avenue-wide (venues page)", "capacity": "'versatile spaces ranging from 320 to 1,400 square meters'",
         "capture": "captures/venues/alserkal-avenue/venues-page.html",
         "locator": "'facilitated a diverse range of events ... in versatile spaces ranging from 320 to 1,400 square'"},
    ],
    "screen_status": "unknown — no screen/projector/LED specification on any captured page (the Concrete page mentions 'museum-grade adjustable lighting, ambient surround sound system' but no screen).",
    "wifi_status": "confirmed — per-space amenities dropdown lists 'WiFi 150 MBps' (Warehouse 46, A1 Space, Jossa Space) and 'WiFi 300 MBps' (Concrete); The Yard page lists the same dropdown pattern.",
    "catering_policy": "unknown — no catering policy stated on any captured page. Concrete's amenity list includes 'kitchen and pantry' (a space fact, not a policy).",
    "recording_suitability": "unknown — no recording/streaming statement on any captured page.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "No screen/projector specification on the five venue pages or the venues page.", "captures": ["captures/venues/alserkal-avenue/venues-page.html"]},
        "wifi": {"status": "confirmed", "evidence": "Amenity dropdowns per space: Warehouse 46 'WiFi 150 MBps'; A1 Space '1 pantry, 2 restrooms, WiFi 150 MBps'; Jossa Space '1 pantry, 1 restroom, WiFi 150 MBps'; Concrete 'WiFi 300 MBps'.", "captures": ["captures/venues/alserkal-avenue/venue-warehouse-46.html", "captures/venues/alserkal-avenue/venue-a1-space.html", "captures/venues/alserkal-avenue/venue-jossa-space.html", "captures/venues/alserkal-avenue/venue-concrete.html"]},
        "recording": {"status": "unknown", "evidence": "No recording/streaming statement captured.", "captures": []},
        "catering": {"status": "unknown", "evidence": "Concrete amenity list includes 'kitchen and pantry'; no catering policy stated anywhere captured.", "captures": ["captures/venues/alserkal-avenue/venue-concrete.html"]},
    },
    "estimated_cost_usd": None,
    "cost_basis": "unknown — no rental rate published on any captured page (venues page + five venue pages + contact page, checked 2026-12-07). Enquiry-based via the Alserkal Avenue Events team. cost_unknown question raised.",
    "cost_evidence": {"value": None,
                      "status": "No priced terms published on any captured page. The venues page routes enquiries to the Events team ('Email address' block); contact-us gives info@alserkal.online / +971 4 333 3464. No AED figures appear on any captured Alserkal page (aed=0 count in survey).",
                      "capture": "captures/venues/alserkal-avenue/venues-page.html", "quotes": ["info@alserkal.online", "+971 4 333 3464"]},
    "booking_url": "https://alserkal.online/contact-us",
    "booking_path": {
        "official": {"route": "Enquiry-based via the Alserkal Avenue Events team: contact-us page carries an 'Email address' block (info@alserkal.online, +971 4 333 3464).",
                     "capture": "captures/venues/alserkal-avenue/contact-us.html",
                     "quotes": ["info@alserkal.online", "+971 4 333 3464"]},
        "agency": {"route": None, "captures": []},
    },
    "opening_hours": "Avenue public hours: 'The Avenue is open every day and our general timings are listed above' (opening-hours page; the timings themselves are not rendered as text in the capture). Event-day access hours: not published.",
    "event_window_status": "unknown",
    "event_window": {
        "supports_09_17_day": "unknown — no event access hours or booking windows published on any captured page.",
        "note": "Question for the venue: what are the access hours on a booked event day (09:00-21:00 preferred, 09:00-17:00 acceptable), and what are the load-in/out rules?",
        "capture": "captures/venues/alserkal-avenue/opening-hours.html",
    },
    "latitude": 25.1418676,
    "longitude": 55.2255782,
    "geo": {
        "method": "Nominatim geocode of the avenue location AFTER address verification ('Al Quoz industrial area ... Al Quoz 1', venue's own plan-your-visit page). Top hit is a service-road node on Al Serkal Street — street-level precision, the most precise node OSM carries for the avenue. Arabic display name 'شارع السركال' = 'Al Serkal Street' (rule #168 translation); 'القوز الصناعية 1' = 'Al Quoz Industrial Area 1'.",
        "address_verified_from": "captures/venues/alserkal-avenue/plan-your-visit.html ('Alserkal Avenue is located in the Al Quoz industrial area of Dubai')",
        "nominatim_result": "Successful street-level query: service node 'شارع السركال (Al Serkal Street), Al Quoz Industrial Area, القوز الصناعية 1 (Al Quoz Industrial Area 1)' at 25.1418676, 55.2255782.",
        "capture": "captures/geo/alserkal-avenue-nominatim.json",
        "source_capture": "captures/venues/alserkal-avenue/plan-your-visit.html",
        "failed_lookups": [],
    },
    "photos": {
        "operator_gallery": {
            "source": "Alserkal venue pages (Webflow CDN): one space-specific hero image per venue page; each page additionally lists 4 shared site-wide images (same URLs across pages) — only the space-specific heroes are recorded here.",
            "count": 5,
            "files": [ph[s] for s in ['Warehouse 46', 'A1 Space', 'Jossa Space', 'The Yard', 'Concrete']],
            "rights": "Alserkal Avenue's own site (cdn.prod.website-files.com Webflow CDN); no image-licence statement in the capture — rights recorded as operator-owned, reuse terms unknown.",
            "captures": ["captures/venues/alserkal-avenue/venue-warehouse-46.html", "captures/venues/alserkal-avenue/venue-a1-space.html", "captures/venues/alserkal-avenue/venue-jossa-space.html", "captures/venues/alserkal-avenue/venue-the-yard.html", "captures/venues/alserkal-avenue/venue-concrete.html"],
            "note": "view kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane). Allowlist + visual verification belong to the photo card (#217). All 5 hero URLs returned HTTP 200 on HEAD check 2026-12-07.",
        },
        "wikimedia": "Not used — the operator's own gallery depicts the bookable spaces (rule: Wikimedia only where it depicts the room).",
        "withheld": [],
    },
    "food_drink_checks": {
        "venue_catering": {"status": "unknown", "detail": "No catering policy stated on any captured page. Concrete's amenity list includes 'kitchen and pantry' (space fact). The venues page describes events 'from live performances and dinners, fashion presentations to launches, symposiums, and film premieres' but names no catering route.", "capture": "captures/venues/alserkal-avenue/venues-page.html", "question": "Can a privately-organised event bring its own caterers, or is Alserkal catering (or a preferred vendor) required? Any kitchen/pantry access rules (Concrete has 'kitchen and pantry')?"},
        "delivery_allowed": {"status": "unknown", "detail": "Not stated on any captured page.", "question": "Are catering deliveries and self-arranged outside caterers allowed for a booked event, and until what time?", "captures": []},
        "alcohol_allowed": {"status": "unknown_event_licence_question", "detail": "No captured page states whether alcohol may be served at private events. Alcohol is an event-licence question — never assumed yes; a hotel bar is never a yes by default (and no bar is described here at all).", "capture": "captures/venues/alserkal-avenue/venues-page.html", "question": "May alcohol be served at a privately-organised community event (which drinks, who may serve, what licence applies)?"},
    },
    "transit": {
        "status": "confirmed",
        "detail": "Venue's own plan-your-visit page: 'The closest metro station to Alserkal Avenue is Onpassive Metro Station (Previously known as Al Safa Metro Station), which is serviced by the M1 line. It's a 5-minute taxi ride, a 10 min bus ride or a 30-minute walk'. Bus 110 runs 'every 12 minutes from Al Safa Bus Terminus next to Onpassive Metro Station to Alserkal Avenue'; bus lines 10/12/15/96/98E stop within a 7-10 minute walk; RTA parking: 'in excess of 500 RTA parking spaces in the immediate vi[cinity]' with parking restricted inside the Avenue (code 364C). Cross-reference: the T13 discovery capture captures/discovery/dubai-metro-wikipedia.html lists Onpassive among Dubai Metro stations (its mention is a historical 2024 flood-closure note, not a current closure).",
        "question": "Confirm with Alserkal that Onpassive (ex Al Safa) M1 station is the current nearest station for event attendees in 2027, and the last-train time on the event day.",
        "captures": ["captures/venues/alserkal-avenue/plan-your-visit.html", "captures/discovery/dubai-metro-wikipedia.html"],
    },
    "source_url": "https://alserkal.online/venues",
    "source_title": "A Stage for the Unexpected (Alserkal Avenue venues page)",
    "accessed_on": GEN,
    "candidate_source": cand("Alserkal Avenue event spaces (Warehouse 46, A1 Space, Jossa, The Yard, Concrete)"),
    "sources": [
        {"url": "https://alserkal.online/venues", "title": "A Stage for the Unexpected", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/alserkal-avenue/venues-page.html", "role": "candidate source: avenue description, five-space range, Events-team enquiry route"},
        {"url": "https://alserkal.online/contact-us", "title": "Contact Us — Alserkal Avenue", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/alserkal-avenue/contact-us.html", "role": "contact block: info@alserkal.online, +971 4 333 3464"},
        {"url": "https://alserkal.online/opening-hours", "title": "Opening Hours — Alserkal Avenue", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/alserkal-avenue/opening-hours.html", "role": "public opening hours context (timings not text-rendered)"},
        {"url": "https://alserkal.online/plan-your-visit", "title": "Alserkal: How to get here", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/alserkal-avenue/plan-your-visit.html", "role": "transit: Onpassive Metro Station (ex Al Safa, M1), bus 110, parking; district = Al Quoz industrial area"},
        {"url": "https://alserkal.online/venue/warehouse-46", "title": "Warehouse 46 — Alserkal Avenue", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/alserkal-avenue/venue-warehouse-46.html", "role": "space facts: 360sqm, up to 300 pax, WiFi 150 MBps"},
        {"url": "https://alserkal.online/venue/a1-space", "title": "A1 Space — Alserkal Avenue", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/alserkal-avenue/venue-a1-space.html", "role": "space facts: 520sqm, up to 300 pax, WiFi 150 MBps"},
        {"url": "https://alserkal.online/venue/jossa-space", "title": "Jossa Space — Alserkal Avenue", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/alserkal-avenue/venue-jossa-space.html", "role": "space facts: 320sqm, capacity not stated, WiFi 150 MBps"},
        {"url": "https://alserkal.online/venue/the-yard", "title": "The Yard — Alserkal Avenue", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/alserkal-avenue/venue-the-yard.html", "role": "space facts: 369sqm usable, 2,000 standing / 600 seated"},
        {"url": "https://alserkal.online/venue/concrete", "title": "Concrete — Alserkal Avenue", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/alserkal-avenue/venue-concrete.html", "role": "space facts: 600sqm usable, 600 standing / 300 seated, movable sound-proof walls, 12 configurations, kitchen and pantry, WiFi 300 MBps"},
        {"url": "captures/geo/alserkal-avenue-nominatim.json", "title": "Nominatim geocode — Alserkal Avenue", "http_code": "200", "accessed_on": GEN, "capture": "captures/geo/alserkal-avenue-nominatim.json", "role": "street-level pin 25.1418676, 55.2255782 (Al Serkal Street / شارع السركال, Al Quoz Industrial Area 1)"},
    ],
    "needs_human_verify": True,
    "verification_questions": [
        "Cost: no published rental rate. Request a written quote per space (Warehouse 46 / A1 / Jossa / The Yard / Concrete) for a 50-person 09:00-17:00 day in 2027, including AV and any service charges; AED quotes carry the dated FX note in this record.",
        "Catering: can a privately-organised event bring its own caterers, or is Alserkal/preferred catering required? Kitchen/pantry access rules (Concrete has 'kitchen and pantry')?",
        "Delivery: are catering deliveries and self-arranged caterers allowed, and until what time?",
        "Alcohol: may alcohol be served at a privately-organised community event (event-licence question — never assumed)?",
        "Recording: is recording/streaming of a community event permitted, and is in-house AV support bookable?",
        "Screen: what screen/projection/LED options exist per space (none specified on any captured page)?",
        "Availability: event-day access hours (09:00-21:00 preferred, 09:00-17:00 acceptable) and 2027 booking calendar.",
        "Capacity: Jossa Space (320sqm) publishes no capacity figure — what is its safe capacity for a seated 50-person session?",
        "Transit: confirm Onpassive (ex Al Safa) M1 station remains the nearest station for 2027 event attendees, plus last-train time.",
    ],
    "verification_question_kinds": ["cost_unknown", "catering_policy", "delivery", "alcohol_licence", "recording", "screen", "availability", "capacity_confirm", "location"],
    "access_issues": [
        "No Street-by-street address or unit number published for the avenue itself (three entrances named instead); geo pin is street-level (Al Serkal Street), not building-level.",
        "Opening-hours page states 'general timings are listed above' but the timings are not text-rendered in the capture (likely an image).",
    ],
    "notes": [
        "Rule #168: 'Alserkal' is the name of the founding Al Serkal family (avenue named after it); Arabic-script forms in the geo capture are translated: 'شارع السركال' = 'Al Serkal Street', 'القوز الصناعية 1' = 'Al Quoz Industrial Area 1', 'مجتمع القوز' = 'Al Quoz community', 'دبي' = 'Dubai', 'الإمارات العربية المتحدة' = 'United Arab Emirates'.",
        "District resolved at deep-dive: T13 flagged the avenue's district from the Fridge Warehouse and Junction captures; the avenue's own plan-your-visit page now states 'Al Quoz industrial area' directly (captures/venues/alserkal-avenue/plan-your-visit.html).",
        "T13's two closed-venue attempts (The Plot, BOCA) are documented in candidates.json dispositions — referenced, not re-invented here.",
        "AED quotes for this lane carry the dated FX note: " + FX_NOTE,
    ],
})
p = write_rec(rec_a, 'alserkal-avenue')
print('wrote', p)

# ---------------- The Fridge Warehouse ----------------
fridge_photos = []
for e in PHOTOS['fridge']:
    vk = "industrial-space (filename-derived; not visually verified)" if 'warehouse' in e['file'].lower() else "venue-view (filename/alt-derived; not visually verified)"
    fridge_photos.append({"file": e['file'], "url": e['url'], "http_status": e.get('http_status'),
                          "verified_on": GEN, "capture": "captures/venues/the-fridge-warehouse/fridge-me-warehouse.html",
                          "view_kind": vk})

rec_f = build({
    "slug": "the-fridge-warehouse",
    "name": "The Fridge Warehouse",
    "category": "industrial-event-warehouse",
    "venue_status_note": "Open. Live venue site (thefridge.me/warehouse, HTTP 200 captured 2026-12-07) advertising quote-based hire with in-house production team. The T13 candidate URL thefridgewarehouse.com is a broken shell site (see access_issues).",
    "address": "Warehouse #5, Alserkal Avenue, Al Quoz 1, Dubai, United Arab Emirates",
    "address_note": "Single authoritative statement on the venue's own site (footer + body). Sits inside Alserkal Avenue — same street-level geo pin as the avenue.",
    "address_verified_from": [
        "captures/venues/the-fridge-warehouse/fridge-me-warehouse.html ('The Fridge Warehouse Dubai sits at Warehouse #5, Alserkal Avenue, in Al Quoz 1.' + footer 'Warehouse #5, Alserkal Avenue, Al Quoz 1, Dubai, United Arab Emirates')",
    ],
    "capacity_comfortable": 300,
    "capacity_basis": "standing — '300 guests / Standing capacity' (venue's own stat block); flexible layouts for 'seated dinners, theatre-style talks, or open-floor activations' but no seated figure published.",
    "capacity_note": "'2,800 sq ft / Flexible floor plan'; 'Up to 300 guests standing, with flexible layouts for seated dinners, theatre-style talks, or open-floor activations.' Seated capacity not stated — capacity_confirm question raised.",
    "capacity_public_stated": [
        {"space": "Main warehouse", "capacity": "'300 guests' standing capacity; '2,800 sq ft' flexible floor plan",
         "capture": "captures/venues/the-fridge-warehouse/fridge-me-warehouse.html",
         "locator": "'2,800 sq ft / Flexible floor plan / 300 guests / Standing capacity'"},
    ],
    "screen_status": "unknown — the page states 'cutting-edge AV and lighting' and a 'professional stage' but never names a screen/projector/LED specification.",
    "wifi_status": "unknown — no Wi-Fi statement on any captured page.",
    "catering_policy": "unknown — no catering policy stated; the venue includes 'premium coffee service' and a 'Non-Alcoholic Bar Area' as part of the offer, but external-caterer rules are not published.",
    "recording_suitability": "unknown — no recording/streaming statement on any captured page.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "'cutting-edge AV and lighting that adapts to whatever you're looking to create' + 'a professional stage' — AV is stated, screen is not specified.", "captures": ["captures/venues/the-fridge-warehouse/fridge-me-warehouse.html"]},
        "wifi": {"status": "unknown", "evidence": "No Wi-Fi statement captured.", "captures": []},
        "recording": {"status": "unknown", "evidence": "No recording statement captured.", "captures": []},
        "catering": {"status": "in_house_elements_stated", "evidence": "'Our 2,800 sq. ft. venue features a professional stage, non-alcoholic bar and premium coffee service' — coffee service and a non-alcoholic bar area are part of the venue; full catering policy not published.", "captures": ["captures/venues/the-fridge-warehouse/fridge-me-warehouse.html"]},
    },
    "estimated_cost_usd": None,
    "cost_basis": "unknown — quote-based hire ('Get a quote' CTA); no rate published on any captured page. cost_unknown question raised.",
    "cost_evidence": {"value": None,
                      "status": "No priced terms published. The venue's offer is enquiry-based: 'Get a quote' CTA repeated; in-house production team 'handle AV, lighting, and permits as part of the package'.",
                      "capture": "captures/venues/the-fridge-warehouse/fridge-me-warehouse.html",
                      "quotes": ["Get a quote", "+971 4 347 7793"]},
    "booking_url": "https://thefridge.me/warehouse",
    "booking_path": {
        "official": {"route": "Enquiry-based: 'Get a quote' CTA on the warehouse page; phone +971 4 347 7793 in the footer.",
                     "capture": "captures/venues/the-fridge-warehouse/fridge-me-warehouse.html",
                     "quotes": ["Get a quote", "+971 4 347 7793"]},
        "agency": {"route": None, "captures": []},
    },
    "opening_hours": "unknown — no opening/access hours published on any captured page.",
    "event_window_status": "unknown",
    "event_window": {
        "supports_09_17_day": "unknown — no access hours or booking windows published on any captured page.",
        "note": "Question for the venue: what are the access hours on a booked event day (09:00-21:00 preferred, 09:00-17:00 acceptable), and are evenings available?",
        "capture": "captures/venues/the-fridge-warehouse/fridge-me-warehouse.html",
    },
    "latitude": 25.1418676,
    "longitude": 55.2255782,
    "geo": {
        "method": "Nominatim geocode of the verified address AFTER address verification ('Warehouse #5, Alserkal Avenue, Al Quoz 1, Dubai'). OSM carries no Warehouse #5 node; the top hit is the street-level service node on Al Serkal Street — the same street Alserkal Avenue sits on. Street-level precision, recorded honestly.",
        "address_verified_from": "captures/venues/the-fridge-warehouse/fridge-me-warehouse.html ('Warehouse #5, Alserkal Avenue, Al Quoz 1, Dubai, United Arab Emirates')",
        "nominatim_result": "Successful street-level query: service node 'شارع السركال (Al Serkal Street), Al Quoz Industrial Area, القوز الصناعية 1 (Al Quoz Industrial Area 1)' at 25.1418676, 55.2255782.",
        "capture": "captures/geo/the-fridge-warehouse-nominatim.json",
        "source_capture": "captures/venues/the-fridge-warehouse/fridge-me-warehouse.html",
        "failed_lookups": ["No building-level OSM node for 'Warehouse #5' exists — street-level pin used instead (recorded, not fabricated)."],
    },
    "photos": {
        "operator_gallery": {
            "source": "thefridge.me/warehouse image gallery (Firebase Storage, the-fridge-2026 bucket).",
            "count": len(fridge_photos),
            "files": fridge_photos,
            "rights": "The Fridge Warehouse's own site (firebasestorage.googleapis.com); no image-licence statement in the capture — rights recorded as operator-owned, reuse terms unknown.",
            "captures": ["captures/venues/the-fridge-warehouse/fridge-me-warehouse.html"],
            "note": "view kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane); alt text is empty on all 14 images, so only filename hints ('warehouse', 'the-fridge-wa', 'chatgpt-image') inform the kind. Allowlist + visual verification belong to the photo card (#217). All 14 URLs returned HTTP 200 on HEAD check 2026-12-07.",
        },
        "wikimedia": "Not used — the operator's own gallery depicts the venue (rule: Wikimedia only where it depicts the room).",
        "withheld": [],
    },
    "food_drink_checks": {
        "venue_catering": {"status": "in_house_elements_stated", "detail": "'Our 2,800 sq. ft. venue features a professional stage, non-alcoholic bar and premium coffee service' — coffee service and a non-alcoholic bar area are stated in-house elements; whether external caterers may operate is not published.", "capture": "captures/venues/the-fridge-warehouse/fridge-me-warehouse.html", "question": "May a privately-organised event bring its own caterers (or must catering run through the venue)? What does 'premium coffee service' include?"},
        "delivery_allowed": {"status": "unknown", "detail": "Not stated on any captured page.", "question": "Are catering deliveries and self-arranged outside caterers allowed for a booked event, and until what time?", "captures": []},
        "alcohol_allowed": {"status": "unknown_event_licence_question", "detail": "The venue describes a 'Non-Alcoholic Bar Area' — a fact that suggests alcohol is not part of the standard offer, but no captured page states whether alcohol may be served at private events or what licence applies. Never assumed either way.", "capture": "captures/venues/the-fridge-warehouse/fridge-me-warehouse.html", "question": "May alcohol be served at a privately-organised community event (which drinks, who may serve, what licence applies), given the venue's 'Non-Alcoholic Bar Area' description?"},
    },
    "transit": {
        "status": "unknown",
        "detail": "No Dubai Metro station or transit directions stated on any captured page. The venue is in Al Quoz 1 inside Alserkal Avenue; the avenue's own plan-your-visit page names Onpassive Metro Station (ex Al Safa, M1 line) as the closest station, but that statement is about the avenue, not this warehouse — recorded as context, not as this venue's confirmed transit.",
        "question": "Which Dubai Metro station do event attendees use for Warehouse #5, Alserkal Avenue, and what is the last-train time on the event day? (Alserkal's page says Onpassive/ex Al Safa M1 is the avenue's closest station — confirm for this warehouse.)",
        "captures": ["captures/discovery/dubai-metro-wikipedia.html"],
    },
    "source_url": "https://www.thefridgewarehouse.com/",
    "source_title": "The Fridge Warehouse",
    "source_title_note": "T13 candidate URL thefridgewarehouse.com is a broken shell site ('There are no pages in this Index.'); the live venue content is at https://thefridge.me/warehouse (HTTP 200, captured 2026-12-07). Both are recorded in sources.",
    "accessed_on": GEN,
    "candidate_source": cand("The Fridge Warehouse"),
    "sources": [
        {"url": "https://www.thefridgewarehouse.com/", "title": "The Fridge Warehouse", "http_code": "200 (shell site — no page content)", "accessed_on": GEN, "capture": "captures/venues/the-fridge-warehouse/home.html", "role": "candidate source URL; captured to document the broken-shell state (text: 'There are no pages in this Index.')"},
        {"url": "https://thefridge.me/warehouse", "title": "Event Venue Dubai, Alserkal Avenue — The Fridge Warehouse", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/the-fridge-warehouse/fridge-me-warehouse.html", "role": "primary venue page: capacity (300 standing / 2,800 sq ft), address (Warehouse #5, Alserkal Avenue, Al Quoz 1), AV/production-team offer, non-alcoholic bar + coffee service, quote route, phone"},
        {"url": "https://www.thefridgewarehouse.com/contact", "title": "The Fridge Warehouse — contact", "http_code": "200", "accessed_on": GEN, "capture": "captures/venues/the-fridge-warehouse/home-contact.html", "role": "contact-page probe (same shell site — no content)"},
        {"url": "captures/discovery/fridge-warehouse-me.html", "title": "T13 discovery capture of thefridge.me/warehouse", "http_code": "200", "accessed_on": "2026-12-07", "capture": "captures/discovery/fridge-warehouse-me.html", "role": "T13 discovery capture referenced by the candidate row"},
        {"url": "captures/geo/the-fridge-warehouse-nominatim.json", "title": "Nominatim geocode — The Fridge Warehouse", "http_code": "200", "accessed_on": GEN, "capture": "captures/geo/the-fridge-warehouse-nominatim.json", "role": "street-level pin 25.1418676, 55.2255782 (Al Serkal Street / شارع السركال, Al Quoz Industrial Area 1)"},
    ],
    "needs_human_verify": True,
    "verification_questions": [
        "Cost: no published rental rate. Request a written quote for the warehouse (300 standing) for a 50-person 09:00-17:00 day in 2027, including the in-house production team, AV, lighting and permits; AED quotes carry the dated FX note in this record.",
        "Catering: may the event bring its own caterers, or does catering run through the venue ('premium coffee service' is stated in-house)?",
        "Delivery: are catering deliveries and self-arranged caterers allowed, and until what time?",
        "Alcohol: may alcohol be served (event-licence question), given the venue's 'Non-Alcoholic Bar Area' description?",
        "Recording: is recording/streaming permitted, and what AV support is included ('cutting-edge AV and lighting' stated, specifics not published)?",
        "Screen: is a screen/projector/LED part of the AV package (never named on the page)?",
        "Capacity: seated configuration figure for the 2,800 sq ft floor (only the 300 standing figure is published).",
        "Availability: event-day access hours (09:00-21:00 preferred, 09:00-17:00 acceptable) and 2027 booking calendar.",
        "Transit: nearest Dubai Metro station + last-train time for Warehouse #5 (avenue-level context says Onpassive/ex Al Safa M1).",
    ],
    "verification_question_kinds": ["cost_unknown", "catering_policy", "delivery", "alcohol_licence", "recording", "screen", "capacity_confirm", "availability", "location"],
    "access_issues": [
        "thefridgewarehouse.com (the T13 candidate URL) is a broken shell site — 'There are no pages in this Index.' All venue content was captured from thefridge.me/warehouse instead.",
        "No opening/access hours published; no Wi-Fi, screen, or recording specification published.",
    ],
    "notes": [
        "Rule #168: no Arabic-script venue names appeared in the captures; the geo capture's Arabic forms are translated in geo.method ('شارع السركال' = 'Al Serkal Street', 'القوز الصناعية 1' = 'Al Quoz Industrial Area 1').",
        "The venue's own FAQ states hire 'includes access to our in-house production team who handle AV, lighting, and permits as part of the package' — a useful scope fact for the cost quote.",
        "AED quotes for this lane carry the dated FX note: " + FX_NOTE,
    ],
})
p = write_rec(rec_f, 'the-fridge-warehouse')
print('wrote', p)