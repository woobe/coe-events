#!/usr/bin/env python3
"""T14: build difc-venues-portal record + district geo attempt."""
import sys, json, os, subprocess, time, urllib.parse, shutil
sys.path.insert(0, '/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
import t14rec

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
PT = 'captures/venues/difc-venues-portal/portal.html'
ALC_Q = "May alcohol be served at a privately-organised community event (which drinks, who may serve, what licence applies)?"

# geo attempt: DIFC district-level
UA = 'coe-events-research/1.0 (venue geo verification)'
lat = lon = None
nres = 'NO_HITS'
url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': 'Dubai International Financial Centre, Dubai', 'format': 'json', 'limit': '3'})
r = subprocess.run(['curl', '-sS', '-A', UA, '--max-time', '30', url], capture_output=True, text=True)
out = f'{ROOT}/captures/geo/difc-venues-portal-nominatim.json'
open(out, 'w').write(r.stdout)
try:
    data = json.loads(r.stdout)
    if data:
        top = data[0]
        lat, lon = top.get('lat'), top.get('lon')
        nres = f"HIT {lat},{lon} '{top.get('name')}' | {top.get('display_name','')[:90]} | type={top.get('type')}"
except Exception:
    pass
print('GEO:', nres)

f = {
    'slug': 'difc-venues-portal',
    'name': 'DIFC Venues portal (venues.difc.com)',
    'category': 'portal-directory',
    'venue_status': 'open',
    'venue_status_note': "Open portal. \"Venue Booking - DIFC\" (venues.difc.com) is captured: \"Discover, Book and Elevate ... Explore our six-step booking journey, designed to help you find and reserve the right venue for your next meeting or event.\" NOTE: this is a PORTAL/DIRECTORY lead, not a single bookable room — the individual DIFC venues behind it are separate deep-dives if the manager wants them.",
    'address': "DIFC (Dubai International Financial Centre), Dubai — the portal carries no single street address; it lists DIFC's \"curated collection of meeting rooms, seminar halls, and event spaces\".",
    'address_note': "District: DIFC itself (the portal is the DIFC venue-booking portal). The portal pages do not publish per-venue street addresses in the captured text; per-venue addresses live behind the venue listings.",
    'address_verified_from': [PT + " (portal home text)"],
    'capacity_comfortable': None,
    'capacity_basis': "unknown — the portal aggregates multiple venues (\"meeting rooms, seminar halls, and event spaces\" with filters \"by size, location, amenities, and purpose\"); no per-venue capacity is in the captured portal text. Capacity must be read per individual venue after filtering (Step 1 of the booking journey).",
    'capacity_note': "Portal copy: \"Browse DIFC's curated collection of meeting rooms, seminar halls, and event spaces. Use filters to find the ideal venue by size, location, amenities, and purpose.\"",
    'capacity_public_stated': [
        {"space": "Portal (aggregate)", "capacity": "\"curated collection of meeting rooms, seminar halls, and event spaces\" with size/location/amenity/purpose filters — no figures in the captured text", "capture": PT, "locator": "Step 1 of the six-step booking journey"},
    ],
    'screen_status': "unknown — the portal offers \"Add services like AV, seating layout, or breakout space usage for catering\" as a booking customisation (Step 3); per-venue AV specs are not in the captured text",
    'wifi_status': "unknown — not stated on the portal pages",
    'catering_policy': "partial — Step 3 of the booking journey includes \"breakout space usage for catering\" as a customisable service; per-venue catering policies are not in the captured text",
    'recording_suitability': "unknown — not stated on the portal pages",
    'technical_facts': {
        "screen": {"status": "unknown", "evidence": "AV offered as a Step-3 customisation service; no specs.", "captures": [PT]},
        "wifi": {"status": "unknown", "evidence": "No Wi-Fi statement on the portal pages.", "captures": [PT]},
        "recording": {"status": "unknown", "evidence": "No recording/streaming statement.", "captures": []},
        "catering": {"status": "partial", "evidence": "\"Add services like AV, seating layout, or breakout space usage for catering\" (Step 3).", "captures": [PT]},
    },
    'estimated_cost_usd': None,
    'cost_basis': "gap — the portal confirms \"payment instructions\" arrive after review (Step 5) but publishes no rates; per-venue pricing lives behind the listings. " + "1 AED = 0.272294 USD (captures/venues/fx-aed-usd-2026-12-07.json, dated 2026-12-07)" + " for any quote.",
    'cost_evidence': {"value": None, "status": "No rates on the portal pages; payment instructions follow review (Step 5).", "capture": PT, "quotes": ["Once reviewed by our team, you'll receive a confirmation with payment instructions"]},
    'booking_url': "https://venues.difc.com/",
    'booking_path': {
        "official": {"route": "Six-step portal journey: Step 1 Explore Available Venues (filters) -> Step 2 Select Date & Time (real-time availability) -> Step 3 Customize Your Booking (AV, seating layout, breakout space, catering — optional) -> Step 4 Provide Booking Details & Submit Request (event purpose, number of guests) -> Step 5 Get Confirmation & Payment Details -> Step 6 Host. Support: difc.academy@difc.ae; +971 4 4019325 / +971 4 4019326 / +971 4 4019327.", "capture": PT, "quotes": ["Explore our six - step booking journey", "difc.academy@difc.ae", "+971 4 4019325"]},
        "agency": {"route": None, "captures": []},
    },
    'opening_hours': "Not published in the capture.",
    'closing_time': None,
    'max_booking_hours': None,
    'event_window_status': "unknown",
    'event_window_evidence': None,
    'event_window': {"supports_09_17_day": "unknown — the portal shows real-time availability per venue (Step 2) but publishes no access windows.",
                     "note": "Question for the venue: what are the access hours on a booked event day (09:00-21:00 preferred, 09:00-17:00 acceptable)?",
                     "capture": PT},
    'latitude': float(lat) if lat else None,
    'longitude': float(lon) if lon else None,
    'geo': {
        "method": "Nominatim geocode after address verification — DISTRICT-LEVEL only: the portal carries no single street address, so the pin (if hit) represents the DIFC district, not a bookable room. " + nres,
        "address_verified_from": PT + " (portal home text; no street address)",
        "nominatim_result": nres,
        "capture": "captures/geo/difc-venues-portal-nominatim.json",
        "source_capture": PT,
        "failed_lookups": [] if lat else ["no DIFC-specific hit"],
    },
    'photos': {
        "operator_gallery": {"source": None, "count": 0, "files": [], "rights": None, "captures": [],
                             "note": "Portal home text carries no image URLs; per-venue galleries live behind the listings (photo card #217 decides allowlist)."},
        "wikimedia": None,
        "withheld": [],
    },
    'food_drink_checks': {
        "venue_catering": {"status": "partial", "detail": "Catering is a bookable customisation (Step 3: \"breakout space usage for catering\"); per-venue catering policies are not in the captured text.", "capture": PT, "question": "Which DIFC venue on the portal fits 50 pax, and what are its catering options and 2027 rates?"},
        "delivery_allowed": {"status": "unknown", "detail": "Not stated on the portal pages.", "question": "Are catering deliveries and self-arranged outside caterers allowed for a booked event, and until what time?", "captures": [PT]},
        "alcohol_allowed": {"status": "unknown_event_licence_question", "detail": "Not stated on the portal pages; depends on the individual DIFC venue.", "capture": PT, "question": ALC_Q},
    },
    'transit': {"status": "likely_not_stated_by_venue",
                "detail": "No metro/station statement on the portal pages. T13's candidates.json notes Financial Centre as a metro-adjacent station for DIFC leads, but \"distances are NOT verified in captures\".",
                "question": "Which Dubai Metro station serves the chosen DIFC venue, what is the walking connection, and what is the last-train time on the event day?",
                "captures": [PT, 'captures/discovery/dubai-metro-wikipedia.html']},
    'source_url': "https://venues.difc.com/",
    'source_title': "Venue Booking - DIFC",
    'source_title_note': "The DIFC 'host an event' pages (difc.com) returned a Vercel Security Checkpoint at T13/T14 — two attempts captured; the portal (venues.difc.com) is the working route.",
    'accessed_on': "2026-12-07",
    'candidate_source': {
        "name": "DIFC Venues portal (venues.difc.com)",
        "source_url": "https://venues.difc.com/",
        "accessed_on": "2026-12-07",
        "capture": PT,
        "capacity_public": "T13 lead (portal); no per-venue capacities in the captured portal text.",
        "fit_reason": "T13 lead 19 (portal-directory, DIFC); deep-dived per the card — recorded as a portal lead, not a single venue.",
    },
    'sources': [
        {"url": "https://venues.difc.com/", "title": "Venue Booking - DIFC (T13 capture)", "http_code": "200", "accessed_on": "2026-12-07", "capture": PT,
         "role": "primary: portal home + six-step booking journey + support contacts (difc.academy@difc.ae, +971 4 4019325-26-27)"},
        {"url": "https://www.difc.com/host-an-event", "title": "DIFC — host an event (T13 capture; Vercel Security Checkpoint)", "http_code": "200", "accessed_on": "2026-12-07", "capture": "captures/discovery/difc-host-an-event.html",
         "role": "blocked route: Vercel Security Checkpoint page captured twice (difc-host-an-event.html, difc-host-an-event3.html) — recorded, not re-invented"},
        {"url": "https://nominatim.openstreetmap.org", "title": "Nominatim geo (T14)", "http_code": "200", "accessed_on": "2026-12-07", "capture": "captures/geo/difc-venues-portal-nominatim.json",
         "role": "district-level pin attempt (portal has no single address)"},
    ],
    'needs_human_verify': True,
    'verification_questions': [
        "Which specific DIFC venue on the portal fits 50 pax (filter by size in Step 1), and what are its 2027 rates?",
        "What catering options exist at that venue, and are outside caterers/deliveries allowed?",
        "May alcohol be served at a privately-organised event (which drinks, who may serve, what licence)?",
        "Is Wi-Fi available in the venue's spaces, and what screen/AV spec is included (AV is a Step-3 customisation)?",
        "May we record/stream our session?",
        "What event access hours are available on a booked day (09:00-21:00 preferred, 09:00-17:00 acceptable)?",
        "Which Dubai Metro station serves the venue and what is the walking distance/last train?",
        "If the manager wants individual DIFC venues as separate records, spawn child cards per venue from the portal listings.",
    ],
    'verification_question_kinds': ["cost_unknown", "capacity_confirm", "catering_policy", "delivery", "alcohol_licence", "screen", "wifi", "recording", "availability", "location"],
    'access_issues': [
        "difc.com 'host an event' pages returned a Vercel Security Checkpoint at both T13 and T14 (two captures kept as evidence).",
        "The portal is a directory: per-venue capacities/rates/addresses live behind the Step-1 listings and are not in the captured portal text.",
    ],
    'notes': [
        "This lead is a PORTAL, not a single venue — recorded as category 'portal-directory' with the six-step booking journey and support contacts. Individual DIFC venues can be spawned as child cards if the manager wants per-venue records.",
        "Portal copy: \"...courses and events hosted at our venues since 2022. Plan with Ease. Book with Confidence.\"",
    ],
}
rec = t14rec.build(f)
print("WROTE", t14rec.write_rec(rec, 'difc-venues-portal'), "keys:", len(rec))