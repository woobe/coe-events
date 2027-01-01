#!/usr/bin/env python3
"""T14 build: dwtc-meeting-rooms, etihad-museum, the-executive-centre-dubai, unbox-community-bay-square."""
import sys
sys.path.insert(0, '/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
import t14rec

FX = "1 AED = 0.272294 USD (captures/venues/fx-aed-usd-2026-12-07.json, dated 2026-12-07)"
AUC = 0.272294
ALC_Q = "May alcohol be served at a privately-organised community event (which drinks, who may serve, what licence applies)?"

# ================= 16. DWTC meeting rooms =================
MR = 'captures/venues/dwtc-meeting-rooms/meeting-rooms.html'
VE = 'captures/discovery/dwtc-venue-explorer.html'
f = {
    'slug': 'dwtc-meeting-rooms',
    'name': 'Dubai World Trade Centre (DWTC) meeting rooms',
    'category': 'mixed',
    'venue_status': 'open',
    'venue_status_note': "Open. The venue's own meetings-rooms page is live and states its meetings-room range: \"Hosting anywhere between 20 to 200 guests, our meetings rooms are not just for supporting events.\" (T14 capture).",
    'address': "Sheikh Zayed Road, Trade Centre 2 area, Dubai (DWTC complex)",
    'address_note': "District verified from captures: the T13 venue-explorer capture places DWTC on Sheikh Zayed Road with the Trade Centre 2 / centreCode DWTC labels; the Nominatim display name reads \"مركز دبي التجاري العالمي (English: Dubai World Trade Centre), مركز التجاري 2 (English: Trade Centre 2), المركز التجاري, دبي\". No street-number line is published on the captured pages.",
    'address_verified_from': [VE + " (T13: 'DWTC, Sheikh Zayed Road — 800 delegates, 10 rooms')", "captures/geo/dwtc-meeting-rooms-nominatim.json (display_name)"],
    'capacity_comfortable': 200,
    'capacity_basis': "venue_claim — the venue's own page states: \"Hosting anywhere between 20 to 200 guests, our meetings rooms are not just for supporting events.\" The 50-attendee target sits inside the published range; 200 is the top of the meetings-room range, not a hall figure. The larger hall inventory (venue-explorer: \"800 delegates, 10 rooms available for hire\"; hall names incl. \"TRADE CENTRE ARENA\", \"The Pavilion\", \"ZA'abeel Halls\", \"SHEIKH MAKT... HALL\" [T13 locator: 'probably Sheikh Maktoom'], \"Sheikh Saeed Halls\", \"Sheikh Rashid Hall\", \"Halls 1-8\") serves bigger formats. Per-room capacities for a 50-pax booking are not published on the captured pages.",
    'capacity_note': "T13 candidates.json: \"10 rooms, 20-800 delegates\". The 800 figure belongs to the hall inventory (Trade Centre Arena etc.), not to the meetings-room range.",
    'capacity_public_stated': [
        {"space": "Meetings rooms (range)", "capacity": "\"Hosting anywhere between 20 to 200 guests\"", "capture": MR, "locator": "meetings-rooms page body text"},
        {"space": "Hall inventory (aggregate)", "capacity": "\"800 delegates, 10 rooms available for hire\"; hall names: Za'abeel Halls 1-3/4-6, Sheikh Saeed Halls 1-3, Sheikh Maktoom Hall, Sheikh Rashid Hall, Trade Centre Arena, The Pavilion, Halls 1-8", "capture": VE, "locator": "T13 venue-explorer listing"},
    ],
    'screen_status': "unknown — no AV inventory on the captured pages",
    'wifi_status': "unknown — not stated on the captured pages",
    'catering_policy': "unknown — no catering statement on either captured page",
    'recording_suitability': "unknown — no recording/streaming statement on the captured pages",
    'technical_facts': {
        "screen": {"status": "unknown", "evidence": "No AV inventory in either capture.", "captures": [MR, VE]},
        "wifi": {"status": "unknown", "evidence": "No Wi-Fi statement in either capture.", "captures": [MR, VE]},
        "recording": {"status": "unknown", "evidence": "No recording/streaming statement in either capture.", "captures": []},
        "catering": {"status": "unknown", "evidence": "No catering statement in either capture.", "captures": [MR, VE]},
    },
    'estimated_cost_usd': None,
    'cost_basis': "gap — no priced terms on the captured pages; quote via the 'Register Your Interest' / 'Register Interest' sales routes on both pages. " + FX + " for any quote.",
    'cost_evidence': {"value": None, "status": "No priced terms on the captured pages.", "capture": MR, "quotes": []},
    'booking_url': None,
    'booking_path': {
        "official": {"route": "'Register Your Interest — Contact our sales team' / 'Register Interest' routes on the captured DWTC pages.", "capture": MR, "quotes": ["Register Your Interest", "Contact our sales team"]},
        "agency": {"route": None, "captures": []},
    },
    'opening_hours': "Not published in the captures.",
    'closing_time': None,
    'max_booking_hours': None,
    'event_window_status': "unknown",
    'event_window_evidence': None,
    'event_window': {"supports_09_17_day": "unknown — no access hours or booking windows published on the captured pages.",
                     "note": "Question for the venue: what are the access hours on a booked event day (09:00-21:00 preferred, 09:00-17:00 acceptable)?",
                     "capture": MR},
    'latitude': 25.2238026,
    'longitude': 55.2877222,
    'geo': {
        "method": "Nominatim geocode after address verification. q1 'Dubai World Trade Centre, Sheikh Zayed Road, Dubai' returned the neighbouring Sheikh Rashid Tower (25.2276160,55.2887932); q2 'Dubai World Trade Centre' returned OSM entries 'مركز دبي التجاري العالمي (English: Dubai World Trade Centre)' — the first (25.2238026,55.2877222) is recorded here; a second OSM entry sits at 25.2241700,55.2864906. Complex-level pin.",
        "address_verified_from": VE + " + Nominatim display_name",
        "nominatim_result": "HIT 25.2238026,55.2877222 'مركز دبي التجاري العالمي (English: Dubai World Trade Centre), مركز التجاري 2 (English: Trade Centre 2), المركز التجاري, دبي' type=venue",
        "capture": "captures/geo/dwtc-meeting-rooms-nominatim.json",
        "source_capture": VE,
        "failed_lookups": ["q1 top hit was Sheikh Rashid Tower (25.2276160,55.2887932) — preserved as -attempt1.json; q2 alternative OSM entry 25.2241700,55.2864906 not promoted"],
    },
    'photos': {
        "operator_gallery": {"source": None, "count": 0, "files": [], "rights": None, "captures": [],
                             "note": "No image URLs in the saved text of either capture; a gallery capture is needed (photo card #217 decides allowlist)."},
        "wikimedia": None,
        "withheld": [],
    },
    'food_drink_checks': {
        "venue_catering": {"status": "unknown", "detail": "No catering statement on the captured pages.", "capture": MR, "question": "What catering options exist for a 50-pax meeting-room booking?"},
        "delivery_allowed": {"status": "unknown", "detail": "Not stated.", "question": "Are catering deliveries and self-arranged outside caterers allowed for a booked event, and until what time?", "captures": [MR, VE]},
        "alcohol_allowed": {"status": "unknown_event_licence_question", "detail": "Not stated on the captured pages.", "capture": MR, "question": ALC_Q},
    },
    'transit': {"status": "likely_not_stated_by_venue",
                "detail": "No metro/station statement on the captured pages. DWTC sits on Sheikh Zayed Road at Trade Centre 2; T13's Dubai Metro Wikipedia capture lists Red Line stations but names no DWTC stop.",
                "question": "Which Dubai Metro station do event attendees use for DWTC, what is the walking connection, and what is the last-train time on the event day?",
                "captures": [MR, VE, 'captures/discovery/dubai-metro-wikipedia.html']},
    'source_url': "https://www.dwtc.com/meetings-rooms",
    'source_title': "DWTC meetings rooms",
    'source_title_note': None,
    'accessed_on': "2026-12-07",
    'candidate_source': {
        "name": "Dubai World Trade Centre (DWTC) meeting rooms",
        "source_url": "https://www.dwtc.com/meetings-rooms",
        "accessed_on": "2026-12-07",
        "capture": MR,
        "capacity_public": "T13: '10 rooms, 20-800 delegates'; T14 verified the venue's own range statement '20 to 200 guests'",
        "fit_reason": "T13 lead 15 (mixed venue, Sheikh Zayed Road / DWTC complex); deep-dived per the card.",
    },
    'sources': [
        {"url": "https://www.dwtc.com/meetings-rooms", "title": "DWTC meetings rooms (T14 capture)", "http_code": "200", "accessed_on": "2026-12-07", "capture": MR,
         "role": "primary: 'Hosting anywhere between 20 to 200 guests ...' + Register Your Interest route"},
        {"url": "https://www.dwtc.com/venue-explorer", "title": "DWTC venue explorer (T13 discovery capture)", "http_code": "200", "accessed_on": "2026-12-07", "capture": VE,
         "role": "hall inventory: '800 delegates, 10 rooms available for hire'; hall names incl. Trade Centre Arena, The Pavilion, Za'abeel Halls, Sheikh Maktoom/Sheikh Saeed/Sheikh Rashid Halls"},
        {"url": "https://nominatim.openstreetmap.org", "title": "Nominatim geo (T14)", "http_code": "200", "accessed_on": "2026-12-07", "capture": "captures/geo/dwtc-meeting-rooms-nominatim.json",
         "role": "geo pin + Trade Centre 2 district label"},
    ],
    'needs_human_verify': True,
    'verification_questions': [
        "Which specific room/hall fits 50 pax for a working session and what does it cost (quote via Register Your Interest)?",
        "What are the 2027 venue-hire rates for a 50-pax meeting-room booking?",
        "What catering options exist, and are outside caterers/deliveries allowed?",
        "May alcohol be served at a privately-organised event (which drinks, who may serve, what licence)?",
        "Is Wi-Fi available in the meeting rooms, and what screen/projector spec is included?",
        "May we record/stream our session?",
        "What event access hours are available on a booked day (09:00-21:00 preferred, 09:00-17:00 acceptable)?",
        "Which Dubai Metro station do attendees use and what is the walking distance/last train?",
    ],
    'verification_question_kinds': ["cost_unknown", "capacity_confirm", "catering_policy", "delivery", "alcohol_licence", "screen", "wifi", "recording", "availability", "location"],
    'access_issues': [
        "Per-room capacity tables are not on the captured pages (the meetings-rooms page carries a range statement + contact form only).",
    ],
    'notes': [
        "Hall name 'SHEIKH MAKT...' is truncated in the T13 venue-explorer listing; T13's locator glosses it as 'probably Sheikh Maktoom' — recorded as such, not asserted.",
        "Rule #168 glosses: مركز دبي التجاري العالمي = Dubai World Trade Centre; مركز التجاري 2 = Trade Centre 2.",
    ],
}
rec = t14rec.build(f)
print("WROTE", t14rec.write_rec(rec, 'dwtc-meeting-rooms'), "keys:", len(rec))

# ================= 17. Etihad Museum =================
CV = 'captures/venues/etihad-museum/cvent-venue.html'
WB = 'captures/discovery/etihad-wayback.html'
usd3000 = round(3000 * AUC, 2)
f = {
    'slug': 'etihad-museum',
    'name': 'Etihad Museum',
    'category': 'museum',
    'venue_status': 'open',
    'venue_status_note': "Open. The Wayback capture of the museum's own booking form (archived 2025-05-15 of etihadmuseum.ae/en/plan-your-visit/booking-form/) publishes room names, AED prices, sizes and PAX; the Cvent venue listing is active.",
    'address': "Cross of 2nd December St, Dubai (Cvent venue listing); Nominatim: متحف الاتحاد (English: Etihad Museum), شارع جميرا (English: Jumeirah Street), مدينة دبي الملاحية (English: Dubai Maritime City), الميناء (English: The Port / Mina), دبي",
    'address_note': "DISTRICT-UNKNOWN RESOLVED: T13 carried this venue as district-unknown. The Cvent listing gives 'Cross of 2nd December St, Dubai, United Arab Emirates'; the Nominatim hit for 'Etihad Museum, Dubai' is OSM 'متحف الاتحاد' (English: 'Etihad Museum'), type=museum, with display-name district labels 'مدينة دبي الملاحية (English: Dubai Maritime City)' and 'الميناء (English: The Port / Mina)' along شارع جميرا (Jumeirah Street).",
    'address_verified_from': [CV + " (Cvent venue listing address line)", "captures/geo/etihad-museum-nominatim.json (OSM name + display_name)"],
    'capacity_comfortable': 50,
    'capacity_basis': "venue_claim — the museum's own booking form publishes the exact fit: \"Classrooms 1 and 2 3000 AED Etihad Museum 140 sq.m 50 PAX\" (Wayback capture) — 50 PAX published for the classroom spaces. Larger rooms exist (Upper pavilion 160 PAX; Auditorium 110 PAX; Multipurpose hall 80 PAX; Flagpole/Outside Area 300 PAX). Cvent listing: \"Meeting rooms 6\", \"Standing capacity 300\", \"Seating capacity 110\", \"Total meeting space 26,996 sq. ft.\".",
    'capacity_note': "T13's candidates.json already recorded the Classrooms row ('Classrooms 1 and 2: 3000 AED, 140 sq.m, 50 PAX'); the Wayback capture additionally yields 'Upper pavilion 12000 AED ... 406 sq.m 160 PAX' — a room T13 did not list.",
    'capacity_public_stated': [
        {"space": "Classrooms 1 and 2", "capacity": "\"3000 AED Etihad Museum 140 sq.m 50 PAX\"", "capture": WB, "locator": "Wayback booking-form rows"},
        {"space": "Upper pavilion", "capacity": "\"12000 AED Etihad Museum 406 sq.m 160 PAX\"", "capture": WB, "locator": "Wayback booking-form rows"},
        {"space": "Auditorium", "capacity": "\"15000 AED Etihad Museum 252 sq.m 110 PAX\"", "capture": WB, "locator": "Wayback booking-form rows"},
        {"space": "Multipurpose hall", "capacity": "\"6000 AED Etihad Museum 169 sq.m 80 PAX\"", "capture": WB, "locator": "Wayback booking-form rows"},
        {"space": "Flagpole area", "capacity": "\"Flagpole starting from 100 thousand dirhams ... 121 meters * 26 meters = 3218 square meters 300 PAX\"", "capture": WB, "locator": "Wayback booking-form rows"},
        {"space": "Outside Area", "capacity": "\"20000 AED Etihad Museum 1500 sq.m 300 PAX\"", "capture": WB, "locator": "Wayback booking-form rows"},
        {"space": "Cvent aggregate", "capacity": "\"Meeting rooms 6\"; \"Standing capacity 300\"; \"Seating capacity 110\"; \"Total meeting space 26,996 sq. ft.\"; \"Space (outdoor) 16,146 sq. ft.\"", "capture": CV, "locator": "Cvent venue listing facts"},
    ],
    'estimated_cost_usd': usd3000,
    'cost_basis': f"Classrooms 1 and 2 at 3000 AED x {AUC} USD/AED = {usd3000:.2f} USD at the dated FX ({FX}). Period NOT stated on the form (per-day assumed — question); additional charges (catering, A/V, service) not stated.",
    'cost_local_amount': 3000,
    'cost_local_currency': 'AED',
    'cost_rate_unit': "per booking period — unstated on the form (assumed per-day; confirm)",
    'cost_evidence': {"value": "3000 AED (Classrooms 1 and 2, 140 sq.m, 50 PAX)", "status": "priced terms published on the museum's own booking form (Wayback); USD conversion via dated FX capture.", "capture": WB, "quotes": ["Classrooms 1 and 2 3000 AED Etihad Museum 140 sq.m 50 PAX"]},
    'booking_url': None,
    'booking_path': {
        "official": {"route": "The museum's own booking form (etihadmuseum.ae/en/plan-your-visit/booking-form/, via Wayback capture) — live form URL not re-fetched at T14 (the live page was not captured this run).", "capture": WB, "quotes": []},
        "agency": {"route": "Cvent venue listing (etihadmuseum.ae Cvent profile) — active listing.", "captures": [CV]},
    },
    'opening_hours': "Not published in the captures (museum opening hours are not event-booking hours).",
    'closing_time': None,
    'max_booking_hours': None,
    'event_window_status': "unknown",
    'event_window_evidence': None,
    'event_window': {"supports_09_17_day": "unknown — the booking form does not state event access hours.",
                     "note": "Question for the venue: what are the access hours on a booked event day (09:00-21:00 preferred, 09:00-17:00 acceptable)?",
                     "capture": WB},
    'latitude': 25.2414327,
    'longitude': 55.2693310,
    'geo': {
        "method": "Nominatim geocode after address verification. q1 'Etihad Museum, Dubai' hit OSM 'متحف الاتحاد' (English: 'Etihad Museum'), type=museum — name match.",
        "address_verified_from": CV + " (Cvent address) + Nominatim display_name",
        "nominatim_result": "HIT 25.2414327,55.2693310 'متحف الاتحاد (English: Etihad Museum), شارع جميرا (English: Jumeirah Street), مدينة دبي الملاحية (English: Dubai Maritime City), الميناء (English: The Port / Mina), دبي' type=museum",
        "capture": "captures/geo/etihad-museum-nominatim.json",
        "source_capture": CV,
        "failed_lookups": [],
    },
    'photos': {
        "operator_gallery": {"source": "Cvent venue listing images.", "count": 2,
                             "files": [
                                 {"file": "062609e1-e161-4f13-bf42-f11b97398c89_large.jpg", "url": "https://cdn.cvent.com/venues/dubai/venues/15126/images/062609e1-e161-4f13-bf42-f11b97398c89_large.jpg", "alt": "", "view_kind": "venue exterior (URL-derived; not visually verified)"},
                                 {"file": "c0921689-c45a-4a53-958c-649995781d93_large.jpg", "url": "https://cdn.cvent.com/venues/dubai/venues/15126/images/c0921689-c45a-4a53-958c-649995781d93_large.jpg", "alt": "", "view_kind": "venue interior/event space (URL-derived; not visually verified)"},
                             ],
                             "rights": "Cvent CDN (cdn.cvent.com) — rights to confirm at the photo card (#217).",
                             "captures": [CV],
                             "note": "view kinds are URL/filename-derived, NOT visually verified. Allowlist decisions belong to the photo card (#217)."},
        "wikimedia": None,
        "withheld": [],
    },
    'food_drink_checks': {
        "venue_catering": {"status": "unknown", "detail": "No catering statement in the booking-form capture or the Cvent listing capture.", "capture": WB, "question": "What catering options exist for a classroom/auditorium booking (menu, cost, minimum spend)?"},
        "delivery_allowed": {"status": "unknown", "detail": "Not stated.", "question": "Are catering deliveries and self-arranged outside caterers allowed for a booked event, and until what time?", "captures": [WB, CV]},
        "alcohol_allowed": {"status": "unknown_event_licence_question", "detail": "Not stated (museum grounds).", "capture": CV, "question": ALC_Q},
    },
    'transit': {"status": "likely_not_stated_by_venue",
                "detail": "No metro/station statement in the captures. The address is along Jumeirah Street at the cross of 2nd December Street (Cvent listing + Nominatim); T13's Dubai Metro Wikipedia capture names no station for this location.",
                "question": "Which Dubai Metro station do event attendees use for Etihad Museum, what is the walking connection, and what is the last-train time on the event day?",
                "captures": [CV, WB, 'captures/discovery/dubai-metro-wikipedia.html']},
    'source_url': "https://etihadmuseum.ae/en/plan-your-visit/booking-form/",
    'source_title': "Etihad Museum — booking form (Wayback archive of 2025-05-15)",
    'source_title_note': "Live page not re-fetched at T14; the Wayback archive is the pricing evidence.",
    'accessed_on': "2026-12-07",
    'candidate_source': {
        "name": "Etihad Museum",
        "source_url": "https://web.archive.org/web/20250515*/etihadmuseum.ae/en/plan-your-visit/booking-form/",
        "accessed_on": "2026-12-07",
        "capture": WB,
        "capacity_public": "T13: 'Wayback booking form lists rooms with prices in AED; Classrooms 1 and 2: 3000 AED, 140 sq.m, 50 PAX' — verified in the saved capture; T14 additionally found the Upper pavilion row.",
        "fit_reason": "T13 lead 16 (museum, district-unknown); deep-dive resolved the district from Nominatim + the Cvent address line.",
    },
    'sources': [
        {"url": "https://web.archive.org/web/2025/https://etihadmuseum.ae/en/plan-your-visit/booking-form/", "title": "Etihad Museum booking form (Wayback 2025-05-15)", "http_code": "200", "accessed_on": "2026-12-07", "capture": WB,
         "role": "primary: room names + AED prices + sq.m + PAX (Classrooms 1 and 2 at 3000 AED / 50 PAX; Upper pavilion; Auditorium; Multipurpose hall; Flagpole; Outside Area)"},
        {"url": "https://www.cvent.com/venues/dubai/venue/etihad-museum/venue-15126", "title": "Etihad Museum | Cvent (T14 capture)", "http_code": "200", "accessed_on": "2026-12-07", "capture": CV,
         "role": "address line ('Cross of 2nd December St'), aggregates (6 meeting rooms; standing 300 / seating 110; total 26,996 sq. ft.), venue images"},
        {"url": "https://nominatim.openstreetmap.org", "title": "Nominatim geo (T14)", "http_code": "200", "accessed_on": "2026-12-07", "capture": "captures/geo/etihad-museum-nominatim.json",
         "role": "geo pin + district labels (Jumeirah Street / Dubai Maritime City / Mina)"},
    ],
    'needs_human_verify': True,
    'verification_questions': [
        "Is the 3000 AED classroom rate per day or per booking, and what do 2027 rates look like?",
        "What additional charges apply (catering, A/V, service, museum opening/closing)?",
        "What catering options exist for a 50-pax classroom booking?",
        "Are outside caterers/deliveries allowed, and until what time?",
        "May alcohol be served at a privately-organised event on museum grounds (which drinks, who may serve, what licence)?",
        "Is Wi-Fi available in the classrooms, and what screen/projector spec is included?",
        "May we record/stream our session?",
        "What event access hours are available on a booked day (09:00-21:00 preferred, 09:00-17:00 acceptable)?",
        "Which Dubai Metro station do attendees use and what is the walking distance/last train?",
    ],
    'verification_question_kinds': ["cost_unknown", "catering_policy", "delivery", "alcohol_licence", "screen", "wifi", "recording", "availability", "location"],
    'access_issues': [
        "The live booking-form page was not re-fetched at T14; pricing rests on the T13 Wayback archive (2025-05-15) — 2027 rates must be confirmed with the museum.",
    ],
    'notes': [
        "Rule #168 glosses: متحف الاتحاد = Etihad Museum; شارع جميرا = Jumeirah Street; مدينة دبي الملاحية = Dubai Maritime City; الميناء = The Port (Mina district label).",
        "'Flagpole' and 'Classrooms 1 and 2' are the museum's own room labels on the booking form; 'Perfume House (Perfume Workshop)' and 'Community Hall' appear as gallery items in the same capture.",
        "USD conversions in this record use the dated FX capture (1 AED = 0.272294 USD).",
    ],
}
rec = t14rec.build(f)
print("WROTE", t14rec.write_rec(rec, 'etihad-museum'), "keys:", len(rec))