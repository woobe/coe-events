#!/usr/bin/env python3
"""GENEVA V2 venue build: 12 schema-2.4 venue records -> research/geneva/2027/venues.raw.json.

Every claim carries source_url + accessed_on + quoted_span + capture path (field_coverage cells).
Facts only from captures under research/geneva/2027/captures/ (accessed 2026-12-12); unknown
cells carry a verification question, never a fill from another venue/year/city.
"""
import json, os

BASE = os.path.expanduser("~/repo_dev/coe-events/research/geneva/2027")
ACC = "2026-12-12"
FX = 1.159862  # CHF->USD, open.er-api.com/v6/latest/CHF, time_last_update_utc Sat, 12 Dec 2026 00:02:32 +0000
FX_NOTE = ("CHF->USD 1.159862 (open.er-api.com/v6/latest/CHF, time_last_update_utc "
           "'Sat, 12 Dec 2026 00:02:32 +0000', capture captures/venues/fx-chf/page.json)")

def cell_supported(quote, capture, source_url, note=None):
    c = {"status": "supported", "source_url": source_url, "accessed_on": ACC,
         "quote": quote, "capture": capture}
    if note:
        c["note"] = note
    return c

def cell_conditional(quote, capture, source_url, note=None):
    c = {"status": "conditional", "source_url": source_url, "accessed_on": ACC,
         "quote": quote, "capture": capture}
    if note:
        c["note"] = note
    return c

def cell_unknown(question):
    return {"status": "unknown", "question": question}

REC = []

# ---------------------------------------------------------------- 1. Palexpo
SU = "https://www.palexpo.ch/en/meeting-rooms/"
CAP_RM = "captures/venues/palexpo-meeting-rooms/page.txt"
CAP_AO = "captures/venues/palexpo-rooms-alpha-omega/page.txt"
REC.append({
    "name": "Palexpo — conference and meeting rooms (E–L mezzanine, P–X, Alpha–Omega)",
    "city_slug": "geneva-ch",
    "address": "Route François-Peyrot 30, 1218 Le Grand-Saconnex, Geneva",
    "capacity_comfortable": 50,
    "capacity_basis": "seated",
    "screen_status": "unknown",
    "wifi_status": "unknown",
    "catering_policy": "in_house_available",
    "recording_suitability": "unknown",
    "estimated_cost_usd": None,
    "cost_basis": "unknown",
    "booking_url": SU,
    "cost_local_amount": None,
    "cost_local_currency": None,
    "hourly_rate_usd": None,
    "estimated_hours": None,
    "rate_estimate_note": None,
    "hourly_rate_local": None,
    "rate_currency": None,
    "cost_rate_unit": "unknown",
    "opening_hours": None,
    "closing_time": None,
    "max_booking_hours": None,
    "event_window_status": "unknown",
    "event_window_evidence": None,
    "latitude": 46.2352916,
    "longitude": 6.1180137,
    "needs_human_verify": True,
    "source_url": SU,
    "source_title": "Palexpo — Meeting rooms (official palexpo.ch, fetched 2026-12-12); rooms-alpha-to-omega page (fetched 2026-12-12)",
    "accessed_on": ACC,
    "verification_questions": [
        "Cost: Palexpo publishes capacities and data sheets but no rates — booking is 'Request a quote'; request a written quote for a 50-person room (Room Eta, theatre 50) for a 12-hour 2027 booking and confirm whether it stays within the USD 5,000 soft budget.",
        "Room assignment: which of the 29 rooms (E–L, P–X, Alpha–Omega) is available for an external community event on the target date, and what is the minimum booking?",
        "AV/screen inventory per room: the data sheets list dimensions and layout capacities but no AV inventory — confirm projector/screen, PA/microphones, recording and power for the requested room.",
        "Wi-Fi inventory per room: no Wi-Fi statement is published on the captured pages — confirm Wi-Fi coverage for the requested room.",
        "Hire window: the site footer prints '8h00 – 12h00' and '13h00 – 17h00' with no stated referent — confirm what these hours cover and whether a 09:00–21:00 (12-hour) booking with earliest access/latest vacate is possible.",
        "Catering: Palexpo's service list includes catering — confirm in-house catering rules, the approved list, and whether external caterers are allowed.",
        "Alcohol: event-licence question — may alcohol be served at a privately-organised community event, and what is the licence route for this address? (never assumed; the venue's service list is not a licence).",
        "Access: confirm step-free access/lift, parking and loading arrangements for a 50-person event, and public-transit routes (the captured pages publish none).",
    ],
    "verification_question_kinds": [
        "cost_unknown", "room_assignment", "screen", "wifi", "event_window",
        "booking_terms", "other_material", "accessibility",
    ],
    "evidence": {
        "observed_facts": (
            "Official Palexpo meeting-rooms page (palexpo.ch/en/meeting-rooms, fetched 2026-12-12): 'Located on the mezzanine above rooms A, B and C, rooms E, F, G, K and L open onto a spacious 800 m² foyer'; 'Rooms E, F, G can accommodate up to 120 people each in theater format.' Data sheets: Room E/F/G each 130 m² — theater 120, school 72, U style 32, boardroom 40, cabaret 45, banquet round 60, banquet rectangular 72; Room K 240 m² theater 230; Room L 102 m² theater 100. The Alpha–Omega page (palexpo.ch/en/rooms-alpha-to-omega, fetched 2026-12-12) states the November-2023 1,600 m² space has '12 conference rooms in total that can accommodate 20 to 300 people' with theatre capacities: Alpha 205, Beta 180, Gamma 80, Delta 80, Epsilon 22, Zeta 70, Eta 50, Theta 70, Iota 25, Kappa 70, Sigma 70, Omega 22. Rooms P–X: P 216, Q–U 100 each, V 300, W 400, X 400 (theatre). Booking path 'Request a quote'; no rates published. Address/contact: 'Route François-Peyrot 30 1218 Le Grand-Saconnex, Geneva +41 (0)22 761 11 11 info@palexpo.ch'. Footer prints '8h00 – 12h00' / '13h00 – 17h00' (referent not stated). Services list: 'technical services, catering, electricity and sanitation, internet and telecom, layout and furnishings, printing, security, and logistics'."),
        "inference": (
            "Palexpo is the venue of 11 of the 19 dated 2027 Geneva events in the approved R1 pack, and its rentable small-room product (Room Eta, theatre 50 — an exact 50-person seated fit; E/F/G theatre 120) is the 50-person path. Pricing is quote-only, so cost, AV inventory, Wi-Fi, hire window and catering/alcohol rules are verification questions."),
        "geo": "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=Route%20Fran%C3%A7ois-Peyrot%2030%2C%201218%20Le%20Grand-Saconnex%2C%20Switzerland",
        "geo_tier": "address (Nominatim feature 'PALEXPO, 30, Route François-Peyrot, Octagon, Le Grand-Saconnex, Genève, 1218', exhibition_centre; capture captures/geo/palexpo-meeting-rooms-nominatim.json)",
        "transit": "Unknown from the captured pages — the meeting-rooms page publishes no transit line; verification question covers public transport and the airport adjacency.",
        "decision_checks": {
            "catering": {"status": "conditional", "detail": "Palexpo's service list includes 'catering' (tailor-made solutions for organisers); per-room catering inventory and an approved list are not published.", "capture": CAP_RM, "question": "Confirm in-house catering options and whether external caterers are allowed for a 50-person event."},
            "food_delivery": {"status": "unknown", "detail": "No delivery rule printed on the captured pages.", "question": "May catering be delivered by an external provider, and what are the load-in arrangements?"},
            "alcohol": {"status": "unknown", "detail": "No alcohol permission printed; the venue's service list is not an event licence. Route: Palexpo events team (+41 22 761 11 11, info@palexpo.ch); the address's tax-office position is not stated in any capture — verify, never a desk assignment.", "question": "Confirm the event-licence route for alcohol service at a privately-organised community event."},
        },
        "lead_provenance": ("GENEVA R1 2027 event pack lead — Palexpo hosts 11 of the 19 dated 2027 events "
                            "(Geneva AI Summit, AI for Good, Swiss IT Forums, autoXpérience, European Para Championships, "
                            "Art Genève, Salon du livre, EPHJ, GemGenève, SIIG, Watches and Wonders); 2026-q4 Geneva venue pack "
                            "lead 'Palexpo — Meeting Rooms E/F/G' (re-fetched 2026-12-12)."),
        "contact_route": "+41 (0)22 761 11 11 / info@palexpo.ch; 'Request a quote' form on the meeting-rooms page.",
        "open_status": {"status": "open", "evidence": "Site active with a 2026 copyright line and a live agenda; the R1 pack lists 2027 events at Palexpo.", "capture": CAP_RM},
        "photos": "see photo_candidates.json — candidate URLs listed from the operator pages; up to 4 downloaded under captures/photos/palexpo-meeting-rooms/.",
        "field_coverage": {
            "name": cell_supported("Palexpo", CAP_RM, SU),
            "address": cell_supported("Route François-Peyrot 30 1218 Le Grand-Saconnex, Geneva +41 (0)22 761 11 11 info@palexpo.ch", CAP_RM, SU),
            "neighbourhood": cell_conditional("Le Grand-Saconnex", CAP_RM, SU, "Postcode locality from the operator address; the 'Octagon' district name comes from the Nominatim geocode (tier 3), not the operator page."),
            "coordinates": cell_supported("PALEXPO, 30, Route François-Peyrot, Octagon, Le Grand-Saconnex", "captures/geo/palexpo-meeting-rooms-nominatim.json", SU, "Nominatim geocode of the operator-printed address; top result lat 46.2352916 lon 6.1180137 (exhibition_centre)."),
            "website": cell_supported("Meeting rooms - Palexpo", CAP_RM, SU),
            "phone_contact_route": cell_supported("+41 (0)22 761 11 11 info@palexpo.ch", CAP_RM, SU),
            "open_closed_status": cell_supported("Copyright 2026 – Palexpo SA", CAP_RM, SU, "Live site + 2027 event pack listing the venue; treated as open."),
            "rooms_available": cell_supported("There are 12 conference rooms in total that can accommodate 20 to 300 people", CAP_AO, SU, "Also rooms E–L (mezzanine) and P–X per the captured pages; 29 rooms total per the Alpha–Omega page."),
            "capacity_50_seated": cell_supported("Theatre-style room capacity: 50 people", CAP_AO, SU, "Room Eta, exact 50-person seated fit; E/F/G theatre 120 also cover 50."),
            "capacity_50_standing": cell_unknown("No standing-capacity figure is published for any meeting room — ask whether a standing reception for 50 is possible in Room Eta or E/F/G."),
            "capacity_basis": cell_supported("Theatre-style room capacity: 50 people", CAP_AO, SU, "capacity_comfortable refers to the published theatre-style (seated) figure of Room Eta."),
            "minimum_spend_or_numbers": cell_unknown("No minimum spend or minimum number published — quote-only booking path."),
            "published_rates_chf": cell_unknown("No rates published; 'Request a quote' is the only path — record as unpublished with reason."),
            "package_rates": cell_unknown("No packages published on the captured pages."),
            "what_is_included": cell_conditional("technical services, catering, electricity and sanitation, internet and telecom, layout and furnishings, printing, security, and logistics", CAP_AO, SU, "Services list for organisers; what a room quote includes is not itemised."),
            "deposit_cancellation_terms": cell_unknown("No deposit/cancellation terms published on the captured pages."),
            "av_screen": cell_unknown("Data sheets list dimensions/layouts but no AV inventory — confirm screen/projector per room."),
            "pa_microphones": cell_unknown("No PA/microphone inventory published — confirm for the requested room."),
            "recording_streaming": cell_unknown("No recording/streaming policy published — confirm self-run recording."),
            "wifi": cell_unknown("No Wi-Fi statement on the captured pages (the services list mentions 'internet and telecom' generally)."),
            "power": cell_unknown("No power/inlet inventory published (floor load 400 kg/m² is structural, not electrical)."),
            "catering_in_house": cell_conditional("technical services, catering, electricity and sanitation", CAP_AO, SU, "Catering is in Palexpo's service portfolio; in-house terms not published."),
            "catering_approved_list": cell_unknown("No approved caterer list published."),
            "external_catering_allowed": cell_unknown("No external-catering rule published."),
            "bar_beer_rules_licence": cell_unknown("No bar/beer rule or licence basis published — event-licence question for the organiser."),
            "hire_window": cell_unknown("Footer prints '8h00 – 12h00' / '13h00 – 17h00' with no stated referent — confirm earliest access/latest vacate and 12-hour coverage."),
            "transit": cell_unknown("No transit line published on the captured pages."),
            "step_free_lift": cell_unknown("No step-free/lift statement published."),
            "parking_loading": cell_unknown("No parking/loading statement published."),
            "verification_questions_posed": cell_supported("Request a quote", CAP_RM, SU, "7 verification questions recorded in this record; the quote-only booking path is confirmed in public text."),
            "questions_confirmed_in_public_text": cell_conditional("Request a quote", CAP_RM, SU, "Confirmed in public text: address, contact, room capacities and the quote-only booking path. Not confirmed: rates, AV, Wi-Fi, window, catering and alcohol rules."),
        },
    },
})

# ---------------------------------------------------------------- 2. Hilton Geneva
SU2 = "https://www.genevaenterpriseaisummit.com/venue"
CAP_GEAS = "captures/venues/geas-venue-page/page.txt"
CAP_HW = "captures/venues/hilton-events-wayback/page.txt"
CAP_H403 = "captures/venues/hilton-geneva/page.txt"
REC.append({
    "name": "Hilton Geneva Hotel & Conference Centre",
    "city_slug": "geneva-ch",
    "address": "Route François-Peyrot 34, 1218 Le Grand-Saconnex",
    "capacity_comfortable": 0,
    "capacity_basis": "unknown",
    "screen_status": "unknown",
    "wifi_status": "unknown",
    "catering_policy": "unknown",
    "recording_suitability": "unknown",
    "estimated_cost_usd": None,
    "cost_basis": "unknown",
    "booking_url": "https://www.hilton.com/en/hotels/gvacchi-hilton-geneva-hotel-and-conference-centre/events/",
    "cost_local_amount": None,
    "cost_local_currency": None,
    "hourly_rate_usd": None,
    "estimated_hours": None,
    "rate_estimate_note": None,
    "hourly_rate_local": None,
    "rate_currency": None,
    "cost_rate_unit": "unknown",
    "opening_hours": None,
    "closing_time": None,
    "max_booking_hours": None,
    "event_window_status": "unknown",
    "event_window_evidence": None,
    "latitude": 46.2363847,
    "longitude": 6.1190667,
    "needs_human_verify": True,
    "source_url": SU2,
    "source_title": "Venue – Hilton Geneva, 3 min from the Global AI Summit (organiser's official GEAS venue page, fetched 2026-12-12); Hilton events page via Wayback snapshot 2026-01-19 (hilton.com returns HTTP 403 to this box)",
    "accessed_on": ACC,
    "verification_questions": [
        "Room assignment and capacity: the Hilton events page (Wayback, 2026-01-19) confirms '17 Meeting rooms' and conference space for 'up to 1,200 guests' but publishes no per-room capacities — which of the 17 rooms fits a 50-person seated event, and what is its theatre/seated capacity?",
        "Cost: no rates published on any captured page — request a written quote for the 50-person room for a 12-hour 2027 booking; confirm the USD 5,000 soft budget fit.",
        "AV/screen inventory: none published on the captured pages — confirm projector/screen, PA/microphones, recording and power per room.",
        "Wi-Fi: none published on the captured pages — confirm coverage in the hired room.",
        "Catering and alcohol: in-house catering and the event-licence route for alcohol are not published — confirm with the hotel's events team (licence question, never assumed).",
        "Hire window: earliest access/latest vacate and Saturday/evening terms are not published — confirm for a 09:00–21:00 window.",
        "Live access: hilton.com returned HTTP 403 on 2026-12-12 (capture kept as a blocked-source page); the events data is a Wayback snapshot of 2026-01-19 — confirm the current booking route and figures directly with the hotel.",
    ],
    "verification_question_kinds": [
        "capacity", "cost_unknown", "screen", "wifi", "booking_terms", "event_window", "source_support",
    ],
    "evidence": {
        "observed_facts": (
            "Organiser's official GEAS venue page (genevaenterpriseaisummit.com/venue, fetched 2026-12-12): 'Address Hilton Geneva Hotel and Conference Centre, Route François-Peyrot 34, 1218 Le Grand-Saconnex'; 'Hilton Geneva sits next to Palexpo and Geneva Airport – arrive by train or plane and walk'; 'Palexpo main entrance 3 minutes on foot, via the underground walkway'; 'Palexpo parking 1 minute away'; 'Geneva Airport and its train station 10 minutes on foot · 2 minutes by taxi'. Hilton events page via Wayback snapshot 2026-01-19 (hilton.com 403 on 2026-12-12): 'We offer over 35,000 sq. ft. of space with conference rooms for up to 1,200 guests, and one of the largest pillar-free ballrooms in Switzerland'; '17 Meeting rooms'; '2,940 sq. m. Total event space'; 'Find and book meeting space for up to 35 people'; a JS-rendered capacity chart ('Chart displays number of guests per room layout') with no extractable figures. Nominatim geocode of the address resolves the hotel itself (46.2363847, 6.1190667)."),
        "inference": (
            "Hilton Geneva is the 2027 venue of the Geneva Enterprise AI Summit (21–22 June 2027, R1 pack) and a 3-minute underground walk from Palexpo. Identity, address and transit are supported; per-room capacity, rates, AV, catering, alcohol and hire window are unknown pending a direct quote — the hotel's own site is bot-blocked from this box."),
        "geo": "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=Route%20Fran%C3%A7ois-Peyrot%2034%2C%201218%20Le%20Grand-Saconnex%2C%20Switzerland",
        "geo_tier": "address (Nominatim feature 'Hilton Geneva Hotel & Conference Centre, 34, Route François-Peyrot, Octagon, Le Grand-Saconnex', hotel; capture captures/geo/hilton-geneva-nominatim.json)",
        "transit": ("Palexpo main entrance 3 minutes on foot via the underground walkway; Geneva Airport and its train station "
                    "10 minutes on foot / 2 minutes by taxi; Palexpo parking 1 minute away (organiser's GEAS venue page)."),
        "decision_checks": {
            "catering": {"status": "unknown", "detail": "No catering statement on the captured pages (the Hilton press story mentions restaurants/bar but was not captured).", "question": "Confirm in-house catering and whether external caterers are allowed."},
            "food_delivery": {"status": "unknown", "detail": "No delivery rule published.", "question": "May food be delivered by an external provider?"},
            "alcohol": {"status": "unknown", "detail": "No alcohol permission published; a hotel bar is never a yes for a rented room. Route: hotel events team; the address's tax-office position is not stated in any capture — verify, never a desk assignment.", "question": "Confirm the event-licence route for alcohol service."},
        },
        "lead_provenance": ("GENEVA R1 2027 event pack lead — Geneva Enterprise AI Summit 2027 venue "
                            "(21–22 June 2027; geas_official.html capture prints '21–22 June 2027 Hilton Geneva')."),
        "contact_route": ("Booking route: hilton.com events page (HTTP 403 from this box on 2026-12-12); "
                          "organiser GEAS site routes venue enquiries through the summit team."),
        "open_status": {"status": "open", "evidence": "Hotel listed as the 2027 summit venue by the organiser; hilton.com property page live (bot-blocked to this box).", "capture": CAP_GEAS},
        "photos": "6 candidate image URLs listed from the Wayback Hilton events capture; 0 downloaded (archive image redirects failed — reasons in photo_candidates.json).",
        "conflicts": "q4-era and search snippets place the hotel 'opposite' Palexpo/Airport; the captured organiser page says 'next to Palexpo' — the 3-minute underground walkway figure is the organiser's own claim.",
        "field_coverage": {
            "name": cell_supported("Hilton Geneva Hotel and Conference Centre, Route François-Peyrot 34, 1218 Le Grand-Saconnex", CAP_GEAS, SU2),
            "address": cell_supported("Hilton Geneva Hotel and Conference Centre, Route François-Peyrot 34, 1218 Le Grand-Saconnex", CAP_GEAS, SU2),
            "neighbourhood": cell_supported("Le Grand-Saconnex", CAP_GEAS, SU2, "Octagon district per Nominatim geocode (tier 3 corroboration)."),
            "coordinates": cell_supported("Hilton Geneva Hotel & Conference Centre, 34, Route François-Peyrot", "captures/geo/hilton-geneva-nominatim.json", SU2, "Nominatim geocode of the organiser-printed address; top result lat 46.2363847 lon 6.1190667 (hotel)."),
            "website": cell_supported("https://www.hilton.com/en/hotels/gvacchi-hilton-geneva-hotel-and-conference-centre/", CAP_HW, SU2, "hilton.com returned HTTP 403 on 2026-12-12; Wayback snapshot 2026-01-19 used."),
            "phone_contact_route": cell_unknown("No phone/email printed on the captured pages — confirm the hotel events contact route directly."),
            "open_closed_status": cell_supported("Hilton Geneva Hotel and Conference Centre, Route François-Peyrot 34, 1218 Le Grand-Saconnex", CAP_GEAS, SU2, "Operating hotel named as the 2027 summit venue."),
            "rooms_available": cell_supported("17 Meeting rooms", CAP_HW, SU2, "Venue-wide count from the Wayback events page (2026-01-19 snapshot)."),
            "capacity_50_seated": cell_unknown("No per-room capacity published — the events page confirms 'conference rooms for up to 1,200 guests' venue-wide only; ask which room seats 50."),
            "capacity_50_standing": cell_unknown("No standing figure published."),
            "capacity_basis": cell_unknown("No published figure for a 50-person room; capacity_comfortable 0 with basis unknown."),
            "minimum_spend_or_numbers": cell_unknown("No minimum published."),
            "published_rates_chf": cell_unknown("No rates published on any captured page — record as unpublished (quote-only)."),
            "package_rates": cell_unknown("No packages published."),
            "what_is_included": cell_unknown("Not published."),
            "deposit_cancellation_terms": cell_unknown("Not published."),
            "av_screen": cell_unknown("Not published on the captured pages."),
            "pa_microphones": cell_unknown("Not published."),
            "recording_streaming": cell_unknown("Not published."),
            "wifi": cell_unknown("Not published on the captured pages."),
            "power": cell_unknown("Not published."),
            "catering_in_house": cell_unknown("Not published on the captured pages."),
            "catering_approved_list": cell_unknown("Not published."),
            "external_catering_allowed": cell_unknown("Not published."),
            "bar_beer_rules_licence": cell_unknown("Not published — event-licence question."),
            "hire_window": cell_unknown("Not published — confirm earliest access/latest vacate."),
            "transit": cell_supported("Palexpo main entrance 3 minutes on foot, via the underground walkway", CAP_GEAS, SU2),
            "step_free_lift": cell_unknown("Not published."),
            "parking_loading": cell_supported("Palexpo parking 1 minute away", CAP_GEAS, SU2, "Parking proximity only; hotel's own loading/parking terms not published."),
            "verification_questions_posed": cell_supported("Hilton Geneva Hotel and Conference Centre, Route François-Peyrot 34, 1218 Le Grand-Saconnex", CAP_GEAS, SU2, "6 verification questions recorded in this record."),
            "questions_confirmed_in_public_text": cell_conditional("Hilton Geneva Hotel and Conference Centre, Route François-Peyrot 34, 1218 Le Grand-Saconnex", CAP_GEAS, SU2, "Confirmed in public text: name, address, transit distances and the 17-room / up-to-1,200-guest venue-wide figures (Wayback 2026-01-19). Not confirmed: capacity-per-room, rates, AV, catering, alcohol and window."),
        },
    },
})

# ---------------------------------------------------------------- 3. Hôtel Royal
SU3 = "https://www.hotelroyalgeneva.com/en/meeting-rooms.html"
CAP_R = "captures/venues/hotel-royal-meetings/page.txt"
REC.append({
    "name": "Hôtel Royal Geneva — meeting rooms (Voltaire A+B, Rousseau, Eaux-Vives)",
    "city_slug": "geneva-ch",
    "address": "Rue de Lausanne 41-43, 1201 Geneva, Switzerland",
    "capacity_comfortable": 60,
    "capacity_basis": "seated",
    "screen_status": "confirmed",
    "wifi_status": "unknown",
    "catering_policy": "in_house_available",
    "recording_suitability": "unknown",
    "estimated_cost_usd": 7249.14,
    "cost_basis": "published_rate",
    "booking_url": SU3,
    "cost_local_amount": 6250.0,
    "cost_local_currency": "CHF",
    "hourly_rate_usd": None,
    "estimated_hours": None,
    "rate_estimate_note": (
        "Official meeting-rooms page (hotelroyalgeneva.com/en/meeting-rooms.html, fetched 2026-12-12) publishes a "
        "'Daily Conference Package' at 'CHF 125.- per day, including lunch' (and 'CHF 109.- per half-day, including "
        "lunch'), 'From 10 guests', per person. For 50 guests: 50 x CHF 125 = CHF 6,250 per day. Room-only rates are "
        "not published. " + FX_NOTE + ": 6,250 x 1.159862 = 7,249.14 USD. The package is per-day; whether it covers a "
        "12-hour 09:00-21:00 window is a verification question."),
    "hourly_rate_local": None,
    "rate_currency": None,
    "cost_rate_unit": "day",
    "opening_hours": None,
    "closing_time": None,
    "max_booking_hours": None,
    "event_window_status": "unknown",
    "event_window_evidence": None,
    "latitude": 46.2139681,
    "longitude": 6.1460141,
    "needs_human_verify": True,
    "source_url": SU3,
    "source_title": "Meeting Rooms & Banquets | Hotel Royal Geneva (official hotelroyalgeneva.com, fetched 2026-12-12)",
    "accessed_on": ACC,
    "verification_questions": [
        "Hire window: no clock hours are published for the conference packages — confirm earliest access/latest vacate and whether a 12-hour 09:00–21:00 booking (preferred) or 09:00–17:00 (acceptable) is possible.",
        "Cost: the published Daily Conference Package is CHF 125 per person per day including lunch (minimum 10 guests; CHF 6,250 for 50) — confirm room-only rates, what the package includes for 50 people, and deposit/cancellation terms.",
        "Room assignment: Voltaire A+B seats 60 theatre (the smallest published room covering 50 seated); Eaux-Vives tops out at 40 — confirm which room is available and its configuration for a community event.",
        "Wi-Fi: the meetings page prints no Wi-Fi statement — confirm coverage in the hired room.",
        "AV beyond the listed 'Screen and Projector' add-on: confirm PA/microphones, recording/streaming and power for the room.",
        "Alcohol: event-licence question — the hotel has a bar (nav), which is never a yes for a rented room; confirm the licence route with royal.banquets@manotel.com (+41 22 906 14 71); the address's tax-office position is not stated in any capture — verify.",
        "Catering: in-house Event Dining & Catering menus are published (from CHF 69–109 per person) — confirm whether external caterers are allowed and the approved-list position.",
        "Access: step-free access/lift, parking and transit are not published on the captured pages — confirm (the hotel group site mentions Cornavin proximity, not captured here).",
    ],
    "verification_question_kinds": [
        "event_window", "final_quote", "room_assignment", "wifi", "screen",
        "other_material", "booking_terms", "accessibility",
    ],
    "evidence": {
        "observed_facts": (
            "Official Hotel Royal meeting-rooms page (hotelroyalgeneva.com/en/meeting-rooms.html, fetched 2026-12-12): six modular rooms — Eaux-Vives Lounge 64 m² up to 40 (theatre 40, cocktail 40, seated dinner 36, U 20, boardroom 22); Rousseau A or B 140 m² up to 110 (theatre 80, cocktail 110, seated dinner 90); Rousseau A+B 277 m² up to 230 (theatre 230); Voltaire A or B 55 m² up to 30 (theatre 30); Voltaire A+B 110 m² up to 60 (theatre 60, cocktail 50, seated dinner —). Packages: 'Daily Conference Package ... CHF 125.- per day, including lunch ... CHF 109.- per half-day, including lunch ... From 10 guests'; 'L'Aparté – Day Conference Package CHF 199.- per person ... Private Use of Salon Eaux-Vives' (10 to 12 guests); Event Dining & Catering menus 'Starting from CHF 109.-' (groups of 25+) and three-course 'Starting from CHF 69.-' (groups of 12+), 'VAT and service are included'. 'Additional Services: Screen and Projector, Notepads and Pens, 1 Flip Chart, Swiss Sweet Treats'. Contact: 'Rue de Lausanne 41-43 1201 Geneva - Switzerland T: +41 22 906 14 14'; banquets '+41 22 906 14 71 / royal.banquets@manotel.com'. The homepage capture publishes no transit/wheelchair statement."),
        "inference": (
            "Hôtel Royal is the 2027 GAITF venue (R1 pack) and offers a 60-theatre Voltaire A+B room covering 50 seated with published per-person conference packages; room-only rates, the 12-hour window, Wi-Fi and alcohol licensing remain verification questions."),
        "geo": "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=Rue%20de%20Lausanne%2041-43%2C%201201%20Gen%C3%A8ve%2C%20Switzerland",
        "geo_tier": "street (Nominatim resolved 'Rue de Lausanne, Pâquis, Genève, 1201' — street level, not the building point; capture captures/geo/hotel-royal-nominatim.json)",
        "transit": "Unknown from the captured pages — no station/tram line is printed on the meetings or homepage captures; verification question covers Cornavin proximity.",
        "decision_checks": {
            "catering": {"status": "supported", "detail": "In-house Event Dining & Catering menus published (three-course from CHF 69 per person, groups of 12+; beverage package from CHF 109, groups of 25+; 'VAT and service are included').", "capture": CAP_R, "question": "Confirm whether external caterers are allowed and the approved-list position."},
            "food_delivery": {"status": "unknown", "detail": "No delivery rule printed.", "question": "May catering be delivered by an external provider?"},
            "alcohol": {"status": "unknown", "detail": "The hotel operates restaurants and a bar (nav), which is never a yes for a rented room; route royal.banquets@manotel.com (+41 22 906 14 71); the address's tax-office position is not stated in any capture — verify, never a desk assignment.", "capture": CAP_R, "question": "Confirm the event-licence route for alcohol service at a community event."},
        },
        "lead_provenance": ("GENEVA R1 2027 event pack lead — Geneva AI Trade Forum (GAITF) 2027, 3–4 February 2027, "
                            "'Hôtel Royal, Rue de Lausanne 41–43, Geneva (first-edition venue per GAIGI; gaitf.ch states "
                            "the venue is communicated to confirmed registrants)'."),
        "contact_route": "T +41 22 906 14 14 / royal@manotel.com; banquets +41 22 906 14 71 or +41 22 906 14 92 / royal.banquets@manotel.com; 'Book an Event' form on the meetings page.",
        "open_status": {"status": "open", "evidence": "Operating 4-star superior hotel; live meetings page with 'Book an Event' paths; 2027 GAITF listed at the venue in the R1 pack.", "capture": CAP_R},
        "photos": "6 candidate image URLs listed from the operator page; 4 downloaded under captures/photos/hotel-royal/.",
        "field_coverage": {
            "name": cell_supported("Meeting Rooms & Banquets | Hotel Royal Geneva", CAP_R, SU3),
            "address": cell_supported("Rue de Lausanne 41-43 1201 Geneva - Switzerland T: +41 22 906 14 14", CAP_R, SU3),
            "neighbourhood": cell_supported("Pâquis", "captures/geo/hotel-royal-nominatim.json", SU3, "District name from the Nominatim geocode (tier 3); the operator page prints no district."),
            "coordinates": cell_supported("Rue de Lausanne, Pâquis, Genève, 1201", "captures/geo/hotel-royal-nominatim.json", SU3, "Nominatim geocode of the operator-printed address; street tier, lat 46.2139681 lon 6.1460141."),
            "website": cell_supported("Meeting Rooms & Banquets | Hotel Royal Geneva", CAP_R, SU3),
            "phone_contact_route": cell_supported("T: +41 22 906 14 14 M: royal@manotel.com", CAP_R, SU3),
            "open_closed_status": cell_supported("Book an Event", CAP_R, SU3, "Live booking paths; hotel operating."),
            "rooms_available": cell_supported("Room Configurations and Capacity", CAP_R, SU3, "Six published rooms: Eaux-Vives Lounge (64 m², 40), Rousseau A or B (140 m², 110), Rousseau A+B (277 m², 230), Voltaire A or B (55 m², 30), Voltaire A+B (110 m², 60), plus the L'Aparté private package space."),
            "capacity_50_seated": cell_supported("Area: 110 m² Guests: up to 60", CAP_R, SU3, "Voltaire A+B theatre 60 — smallest published room covering 50 seated; Eaux-Vives 40 is below target."),
            "capacity_50_standing": cell_unknown("No standing/cocktail figure for Voltaire A+B beyond 'Cocktail Reception 50 guests' — confirm a 50-person standing reception is comfortable in 110 m²."),
            "capacity_basis": cell_supported("Theatre Style 60 guests", CAP_R, SU3, "capacity_comfortable refers to the published theatre-style (seated) figure of Voltaire A+B."),
            "minimum_spend_or_numbers": cell_supported("From 10 guests", CAP_R, SU3, "Package minimum 10 guests published; no minimum spend for room-only hire."),
            "published_rates_chf": cell_supported("CHF 125.- per day, including lunch", CAP_R, SU3, "Per-person daily conference package; room-only rates unpublished."),
            "package_rates": cell_supported("L'Aparté – Day Conference Package CHF 199.- per person", CAP_R, SU3, "Premium private Eaux-Vives package, 10-12 guests."),
            "what_is_included": cell_supported("Welcome Coffee Nespresso Coffee and Tea Fruit Juices Pastries", CAP_R, SU3, "Package inclusions listed (coffee breaks, lunch 'CHF 125.- per day, including lunch', AV add-ons 'Screen and Projector')."),
            "deposit_cancellation_terms": cell_unknown("No deposit/cancellation terms published on the captured pages."),
            "av_screen": cell_supported("Additional Services Screen and Projector", CAP_R, SU3, "Listed as an additional service for packages; per-room inventory not itemised."),
            "pa_microphones": cell_unknown("No PA/microphone statement on the captured pages."),
            "recording_streaming": cell_unknown("No recording/streaming policy published."),
            "wifi": cell_unknown("No Wi-Fi statement on the captured meetings page — verify coverage in the hired room."),
            "power": cell_unknown("Not published."),
            "catering_in_house": cell_supported("Event Dining & Catering", CAP_R, SU3),
            "catering_approved_list": cell_unknown("No approved-list statement."),
            "external_catering_allowed": cell_unknown("No external-catering rule published."),
            "bar_beer_rules_licence": cell_unknown("Hotel bar exists (nav) — event-licence question, never a yes; route banquets team."),
            "hire_window": cell_unknown("No clock hours published for packages — confirm 12-hour coverage."),
            "transit": cell_unknown("No transit line printed on the captured pages."),
            "step_free_lift": cell_unknown("No step-free/lift statement published."),
            "parking_loading": cell_unknown("No parking/loading statement published."),
            "verification_questions_posed": cell_supported("Book an Event", CAP_R, SU3, "8 verification questions recorded in this record."),
            "questions_confirmed_in_public_text": cell_conditional("Room Configurations and Capacity", CAP_R, SU3, "Confirmed in public text: room capacities, conference packages and in-house catering. Not confirmed: hire window, Wi-Fi, alcohol licence, deposit and access rules."),
        },
    },
})

# ---------------------------------------------------------------- 4. Campus Biotech
SU4 = "https://genevasolutionspace.ch/the-space"
CAP_GSS = "captures/venues/geneva-solution-space/page.txt"
CAP_CBE = "captures/venues/campus-biotech-events/page.txt"
REC.append({
    "name": "Campus Biotech — event spaces (main building + Geneva Solution Space, CBIP)",
    "city_slug": "geneva-ch",
    "address": "Chemin des Mines 9, 1202 Genève (main building, per the R1 event pack); Geneva Solution Space at Campus Biotech Innovation Park, 15 avenue de Sécheron, 1202 Genève",
    "capacity_comfortable": 60,
    "capacity_basis": "seated",
    "screen_status": "confirmed",
    "wifi_status": "unknown",
    "catering_policy": "in_house_available",
    "recording_suitability": "likely_good",
    "estimated_cost_usd": 1739.79,
    "cost_basis": "published_rate",
    "booking_url": SU4,
    "cost_local_amount": 1500.0,
    "cost_local_currency": "CHF",
    "hourly_rate_usd": None,
    "estimated_hours": None,
    "rate_estimate_note": (
        "Geneva Solution Space official page (genevasolutionspace.ch/the-space, fetched 2026-12-12) publishes "
        "'150 CHF / hour' and \"1'500 CHF / day\" ('The same rates apply to the ground floor and the Fab Lab'; "
        "'−50% your first day with us'). A 12-hour booking fits the published 08:00–20:00 daily window at the "
        "CHF 1,500 daily rate. " + FX_NOTE + ": 1,500 x 1.159862 = 1,739.79 USD. The main-building auditorium/atrium "
        "publishes no rate — a written quote is required for those spaces."),
    "hourly_rate_local": None,
    "rate_currency": None,
    "cost_rate_unit": "day",
    "opening_hours": "08:00-20:00, Mon-Sun (Geneva Solution Space ground floor, per official page)",
    "closing_time": "20:00",
    "max_booking_hours": 12,
    "event_window_status": "allows_to_6",
    "event_window_evidence": {
        "url": SU4,
        "title": "The Space | Geneva Solution Space (official, fetched 2026-12-12)",
        "accessed_on": ACC,
        "claim": "Published access window '08:00–20:00, Mon–Sun' covers 09:00–17:00 and 09:00–18:00 (allows_to_6); a 09:00–21:00 12-hour event exceeds the published 20:00 close — confirm evening extension.",
    },
    "latitude": 46.2223878,
    "longitude": 6.1478206,
    "needs_human_verify": True,
    "source_url": SU4,
    "source_title": "The Space | Geneva Solution Space (official genevasolutionspace.ch, fetched 2026-12-12); Campus Biotech event-and-conference-services page (campusbiotech.ch, fetched 2026-12-12)",
    "accessed_on": ACC,
    "verification_questions": [
        "Room assignment: the ISAI 2027 venue is the Campus Biotech main building (Chemin des Mines 9) whose auditorium/atrium publish no capacities or rates — confirm which space an external 50-person community event can book, its seated capacity, and whether the Geneva Solution Space ground floor (CBIP, 15 avenue de Sécheron — a different address in the same park) is available for non-UNIGE events.",
        "Hire window: the published GSS window is 08:00–20:00 Mon–Sun — a 09:00–21:00 (12-hour) event exceeds the 20:00 close; confirm extension or a two-slot booking.",
        "Cost: GSS publishes CHF 150/hour or CHF 1,500/day; confirm the all-in price for a 12-hour booking including any staffing, and the rate for main-building spaces.",
        "Wi-Fi: not published for the GSS ground floor — confirm coverage; power/inlets not published.",
        "Recording: 'hybrid AV' is published for the GSS space — confirm self-run recording/streaming is permitted.",
        "Catering and alcohol: the GSS has a 40 m² kitchen ('for coffee breaks, catering and apéros') — confirm in-house rules, external caterers, and the event-licence route for alcohol (licence question, never assumed; tax-office position not stated in any capture).",
        "Access: step-free access/lift and parking/loading are not published — confirm; transit: the GSS page states 10 minutes from Cornavin by tram 15 (supported), main-building transit not published.",
    ],
    "verification_question_kinds": [
        "room_assignment", "event_window", "final_quote", "wifi", "other_material",
        "booking_terms", "accessibility",
    ],
    "evidence": {
        "observed_facts": (
            "Geneva Solution Space official page (genevasolutionspace.ch/the-space, fetched 2026-12-12): 'The 330 m² ground-floor space: up to 60 seated, 90 standing, with kitchen, projection wall and hybrid AV. Managed by the University of Geneva.'; '60 / 90 People seated / standing'; 'Up to 90 people · 08:00–20:00, Mon–Sun'; 'Kitchen A 40 m² kitchen for coffee breaks, catering and apéros after your event.'; 'Zoom Room A small, quiet room for calls and hybrid meetings'; rates '150 CHF / hour' and \"1'500 CHF / day\" with '−50% your first day with us'; booking 'Pick a date on the calendar, choose your hours and send a request. We usually reply within two working days.'; address 'Campus Biotech Innovation Park, 15 avenue de Sécheron, Geneva — a block from the WMO and the WTO, a 10-minute walk from the Palais des Nations and 10 minutes from Cornavin by tram 15'; contact 'sdgsolutionspace@gmail.com'. Campus Biotech official events page (campusbiotech.ch/services/event-and-conference-services, fetched 2026-12-12): 'Campus Biotech has flexible spaces in its auditorium and atrium to facilitate collaborative events...' — no capacities, rates or AV inventory published; the meeting-rooms and catering-services pages are JS-rendered shells with no extractable body text. Nominatim geocodes: main building 46.2223878, 6.1478206 (feature type 'bank' at 9 Chemin des Mines — address matches, building name not resolved); GSS 46.2210153, 6.1468678 (street tier, avenue de Sécheron)."),
        "inference": (
            "ISAI 2027 (R1 pack) is held at Campus Biotech, Chemin des Mines 9. The main building's official pages publish no bookable figures, so the best-evidenced 50-person space in the same University-of-Geneva park is the Geneva Solution Space ground floor (60 seated, published rates, 08:00–20:00 daily window) — recorded with the address difference declared and a room-assignment question."),
        "geo": "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=Chemin%20des%20Mines%209%2C%201202%20Gen%C3%A8ve%2C%20Switzerland",
        "geo_tier": "address (Nominatim resolved 'GS Banque SA, 9, Chemin des Mines, Sécheron' — the address point matches but the feature is a building occupant, not Campus Biotech itself; GSS geocode 46.2210153, 6.1468678 at 15 avenue de Sécheron, street tier; captures captures/geo/campus-biotech-nominatim.json and captures/geo/campus-biotech-gss-nominatim.json)",
        "transit": ("Geneva Solution Space: '10 minutes from Cornavin by tram 15' and 'a 10-minute walk from the Palais des "
                    "Nations' (official page); main-building transit not published."),
        "decision_checks": {
            "catering": {"status": "conditional", "detail": "GSS kitchen (40 m²) 'for coffee breaks, catering and apéros after your event'; Campus Biotech Catering Services page is a JS shell with no extractable text.", "capture": CAP_GSS, "question": "Confirm in-house catering rules, the approved list, and external caterers for a 50-person event."},
            "food_delivery": {"status": "unknown", "detail": "No delivery rule published.", "question": "May catering be delivered by an external provider?"},
            "alcohol": {"status": "unknown", "detail": "'apéros' mentions drinks but no alcohol permission or licence basis is published; route sdgsolutionspace@gmail.com / Campus Biotech services; the address's tax-office position is not stated in any capture — verify, never a desk assignment.", "capture": CAP_GSS, "question": "Confirm the event-licence route for alcohol service."},
        },
        "lead_provenance": ("GENEVA R1 2027 event pack lead — ISAI2027, 5 March 2027, 'Campus Biotech, Chemin des Mines 9, "
                            "1202 Genève (Université de Genève)' (isai2027.org capture)."),
        "contact_route": "sdgsolutionspace@gmail.com (GSS); Campus Biotech contact page (JS shell — no extractable email/phone).",
        "open_status": {"status": "open", "evidence": "GSS live booking page ('Book the space'); Campus Biotech event services page live; ISAI 2027 listed at the venue.", "capture": CAP_GSS},
        "photos": "6 candidate image URLs listed (GSS + Campus Biotech pages); 4 downloaded under captures/photos/campus-biotech/.",
        "conflicts": "The R1 lead address (Chemin des Mines 9) and the best-evidenced rentable space (GSS, 15 avenue de Sécheron) differ; both are in the Campus Biotech park and the difference is declared in the address field and the room-assignment question.",
        "field_coverage": {
            "name": cell_supported("Campus Biotech has flexible spaces in its auditorium and atrium", CAP_CBE, SU4),
            "address": cell_supported("Campus Biotech Innovation Park, 15 avenue de Sécheron, Geneva", CAP_GSS, SU4, "Main-building address Chemin des Mines 9, 1202 Genève comes from the R1 event pack capture (isai2027_home.txt); both recorded."),
            "neighbourhood": cell_supported("Sécheron", "captures/geo/campus-biotech-nominatim.json", SU4, "District from Nominatim (tier 3)."),
            "coordinates": cell_supported("GS Banque SA (Genève WISS BANK), 9, Chemin des Mines, Sécheron", "captures/geo/campus-biotech-nominatim.json", SU4, "Nominatim geocode of the R1-pack address; address point matches, feature type 'bank' (building occupant), lat 46.2223878 lon 6.1478206; GSS geocode 46.2210153, 6.1468678 (street tier)."),
            "website": cell_supported("The Space | Geneva Solution Space", CAP_GSS, SU4),
            "phone_contact_route": cell_supported("sdgsolutionspace@gmail.com", CAP_GSS, SU4),
            "open_closed_status": cell_supported("Book the space", CAP_GSS, SU4, "Live booking path; GSS operating (© 2026)."),
            "rooms_available": cell_supported("A flexible ground-floor space and a Fab Lab at Campus Biotech Innovation Park", CAP_GSS, SU4, "GSS ground floor + Fab Lab + Zoom Room; main building auditorium/atrium per the Campus Biotech events page."),
            "capacity_50_seated": cell_supported("60 / 90 People seated / standing", CAP_GSS, SU4, "GSS ground floor 60 seated covers 50; main-building capacities unpublished."),
            "capacity_50_standing": cell_supported("up to 60 seated, 90 standing", CAP_GSS, SU4, "GSS ground floor standing 90 covers 50."),
            "capacity_basis": cell_supported("60 / 90 People seated / standing", CAP_GSS, SU4, "capacity_comfortable refers to the published seated figure (60) of the GSS ground floor."),
            "minimum_spend_or_numbers": cell_unknown("No minimum published; first-time users get half price on their first day."),
            "published_rates_chf": cell_supported("150 CHF / hour", CAP_GSS, SU4, "Also \"1'500 CHF / day\"; daily rate used for the 12-hour booking."),
            "package_rates": cell_unknown("No packages published."),
            "what_is_included": cell_supported("The 330 m² ground-floor space: up to 60 seated, 90 standing, with kitchen, projection wall and hybrid AV. Managed by the University of Geneva.", CAP_GSS, SU4),
            "deposit_cancellation_terms": cell_unknown("Booking via calendar request ('We usually reply within two working days'); no deposit/cancellation terms published."),
            "av_screen": cell_supported("projection wall and hybrid AV", CAP_GSS, SU4),
            "pa_microphones": cell_unknown("No PA/microphone inventory published."),
            "recording_streaming": cell_supported("hybrid AV", CAP_GSS, SU4, "Hybrid capability published; self-run recording policy not stated — likely_good pending confirmation."),
            "wifi": cell_unknown("No Wi-Fi statement published for the GSS space."),
            "power": cell_unknown("Not published."),
            "catering_in_house": cell_supported("Kitchen A 40 m² kitchen for coffee breaks, catering and apéros after your event.", CAP_GSS, SU4),
            "catering_approved_list": cell_unknown("No approved list published."),
            "external_catering_allowed": cell_unknown("No external-catering rule published."),
            "bar_beer_rules_licence": cell_unknown("No bar/beer rule or licence basis published — event-licence question."),
            "hire_window": cell_supported("Up to 90 people · 08:00–20:00, Mon–Sun", CAP_GSS, SU4, "GSS daily window 12 hours; 09:00–21:00 exceeds the 20:00 close."),
            "transit": cell_supported("10 minutes from Cornavin by tram 15", CAP_GSS, SU4),
            "step_free_lift": cell_unknown("Not published."),
            "parking_loading": cell_unknown("Not published."),
            "verification_questions_posed": cell_supported("Check availability & book", CAP_GSS, SU4, "7 verification questions recorded in this record."),
            "questions_confirmed_in_public_text": cell_conditional("Prices and booking", CAP_GSS, SU4, "Confirmed in public text: GSS capacities, rates, 08:00-20:00 window, kitchen and tram-15 transit. Not confirmed: main-building spaces, Wi-Fi, alcohol, deposit and access."),
        },
    },
})

# ---------------------------------------------------------------- 5. FER Genève
SU5 = "https://www.fer-ge.ch/web/fer-ge/location-de-salles"
CAP_FS = "captures/venues/fer-salles/page.txt"
CAP_FC = "captures/venues/fer-contact/page.txt"
REC.append({
    "name": "FER Genève — meeting rooms and auditorium",
    "city_slug": "geneva-ch",
    "address": "98, rue de Saint-Jean, 1201 Genève",
    "capacity_comfortable": 50,
    "capacity_basis": "venue_claim",
    "screen_status": "unknown",
    "wifi_status": "unknown",
    "catering_policy": "in_house_available",
    "recording_suitability": "unknown",
    "estimated_cost_usd": 719.11,
    "cost_basis": "published_rate",
    "booking_url": SU5,
    "cost_local_amount": 620.0,
    "cost_local_currency": "CHF",
    "hourly_rate_usd": None,
    "estimated_hours": None,
    "rate_estimate_note": (
        "Official FER location-de-salles page (fer-ge.ch/web/fer-ge/location-de-salles, fetched 2026-12-12) publishes a "
        "tarif table with 'Prix public (CHF)' Journée/1/2 journée per room: rooms A1, A2, B, C at CHF 620.-/day and "
        "CHF 520.-/half-day (public), U-shape 50 seats each (default configuration marked *); Ormeaux CHF 980.-/day "
        "(school 50*, U 50); room A CHF 810.-/day (school 64, U 100*); auditorium CHF 3,300.-/day (theatre 295). "
        "Members pay less (A1–C CHF 360.-/day; Ormeaux CHF 595.-/day). Configuration change CHF 150.-; auditorium "
        "setup/tests/storage CHF 140.-/hour billed as a half-day beyond 3h. The CHF 620.- public day rate of A1/A2/B/C "
        "is recorded for the 50-person case (U-shape 50). " + FX_NOTE + ": 620 x 1.159862 = 719.11 USD. Whether the "
        "Journée tranche covers a 12-hour 09:00–21:00 window is a verification question."),
    "hourly_rate_local": None,
    "rate_currency": None,
    "cost_rate_unit": "day",
    "opening_hours": None,
    "closing_time": None,
    "max_booking_hours": None,
    "event_window_status": "unknown",
    "event_window_evidence": None,
    "latitude": 46.2062762,
    "longitude": 6.1382883,
    "needs_human_verify": True,
    "source_url": SU5,
    "source_title": "Location de salles - FER Genève (official fer-ge.ch, fetched 2026-12-12); contacts-et-accès page (fetched 2026-12-12)",
    "accessed_on": ACC,
    "verification_questions": [
        "Hire window: the tarif table publishes 'Journée' and '1/2 journée' tranches but no clock hours — confirm the day tranche covers a 12-hour 09:00–21:00 booking and the earliest access/latest vacate.",
        "Room assignment: rooms A1/A2/B/C (U-shape 50, default configuration) and Ormeaux (school 50*/U 50) cover 50 seated — confirm availability for an external community event and whether member rates apply to non-members.",
        "Cost: confirm the current public day rate and any mandatory preparation/cleanup hours; the page links a brochure marked 'OLD AVANT DEMENAGEMENT' — confirm the rate sheet is current.",
        "AV/screen inventory: the page describes 'équipées de technologies modernes' (general) but publishes no per-room inventory — confirm screen/projector, PA/microphones, recording and power.",
        "Wi-Fi: no Wi-Fi statement published — confirm coverage in the hired rooms.",
        "Catering and alcohol: the venue hosts Restaurant Cercle du Rhône (8th floor) — confirm in-house catering rules, external caterers, and the event-licence route for alcohol (licence question, never assumed; tax-office position not stated in any capture).",
        "Access: the tarif table marks 'Accès PMR' for every room (supported); confirm lift details, parking/loading and step-free routes into the building.",
        "Transit: 'proximité immédiate de la gare Cornavin' is published (supported); confirm the exact walking route and any tram/bus stop for a 50-person event with equipment.",
    ],
    "verification_question_kinds": [
        "event_window", "room_assignment", "final_quote", "screen", "wifi",
        "booking_terms", "accessibility", "location",
    ],
    "evidence": {
        "observed_facts": (
            "Official FER location-de-salles page (fer-ge.ch/web/fer-ge/location-de-salles, fetched 2026-12-12): 'La FER Genève dispose de salles de réunion entièrement rénovées, idéalement situées à proximité immédiate de la gare Cornavin et du centre-ville de Genève. D'une capacité de 6 à 100 personnes'; 'Cette offre est complétée par un auditorium de 295 places'. Tarif table columns: room name, places by configuration (Ecole/U/Ovale/Théâtre), surface m², Accès PMR, Prix public (CHF) Journée/1/2 journée, Prix membres (CHF) Journée/1/2 journée. Rows: A (école 64, U 100*, 174 m², PMR ✓, 810/620 public, 480/360 members); A1, A2, B, C (école 32, U 50*, ovale 30, 87 m², PMR ✓, 620/520 public, 360/280 members); D (théâtre 12, 25 m², PMR ✓, 450/320, 240/180); E (20, 41 m², PMR ✓, 550/400, 300/240); F (14, 33 m², PMR ✓, 550/400, 300/240); I (6, 14 m², PMR ✓, 400/310, 240/180); Ormeaux (école 50*, U 50, ovale 34, 114 m², PMR ✓, 980/810, 595/476); Auditorium (théâtre 295, 300 m², PMR ✓, 3300/2100, 2200/1200). Footnotes: '* Indique la configuration de la salle par défaut, changement de mise en place : CHF 150.–, sous réserve de faisabilité'; '** Montage, tests ou rangement après manifestation pour l'auditorium : CHF 140.– /heure. Au-delà de 3h, facturation à la 1/2 journée.' Members: 'Les entreprises ou personnes de condition indépendante membres d'une association professionnelle ayant adhéré à la FER Genève.' Contact: 'Service des salles ... E-mail : salles@fer-ge.ch ... Téléphone : 058 715 37 20'; 'Pré-réserver une salle'. The contacts page prints '98, rue de Saint-Jean / 1201 Genève'. 'Restaurant Cercle du Rhône' is linked on the same page. FER also operates rooms at Campus Spark, Plan-les-Ouates ('plusieurs salles de formation et un auditorium de 290 places')."),
        "inference": (
            "FER Genève is the 2027 Digital Economy Forum venue (R1 pack, ge.ch event page) and publishes per-room capacities and public/member day rates with PMR access — a strong 50-person candidate (rooms A1–C U-shape 50 at CHF 620/day public; Ormeaux school 50 at CHF 980/day). The day-tranche clock hours, AV inventory, Wi-Fi, catering/alcohol rules and external-catering position remain verification questions."),
        "geo": "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=98%20rue%20de%20Saint-Jean%2C%201201%20Gen%C3%A8ve%2C%20Switzerland",
        "geo_tier": "address (Nominatim feature 'FER Service de documentation, 98, Rue de Saint-Jean, Les Délices' — the FER building at the venue address; capture captures/geo/fer-geneve-nominatim.json)",
        "transit": ("'proximité immédiate de la gare Cornavin et du centre-ville de Genève' (official salles page); "
                    "customer service line: 'du lundi au vendredi de 8h à 18h' (contacts page)."),
        "decision_checks": {
            "catering": {"status": "conditional", "detail": "Restaurant Cercle du Rhône is linked on the salles page (in-house restaurant); no catering rules or approved list published.", "capture": CAP_FS, "question": "Confirm in-house catering rules, the approved list, and external caterers for a 50-person event."},
            "food_delivery": {"status": "unknown", "detail": "No delivery rule published.", "question": "May catering be delivered by an external provider?"},
            "alcohol": {"status": "unknown", "detail": "No alcohol permission or licence basis published; route salles@fer-ge.ch (058 715 37 20); the address's tax-office position is not stated in any capture — verify, never a desk assignment.", "question": "Confirm the event-licence route for alcohol service."},
        },
        "lead_provenance": ("GENEVA R1 2027 event pack lead — Forum économie numérique 2027 (Digital Economy Forum), "
                            "14 January 2027, 'FER Genève, Rue de Saint-Jean 98, Geneva' (ge.ch OCEI event page capture; "
                            "the ge.ch capture prints 'FER Genève' and 'Rue de Saint-Jean 98')."),
        "contact_route": "salles@fer-ge.ch / 058 715 37 20 (Service des salles); customer service 058 715 31 11 (Mon–Fri 8h–18h); 'Pré-réserver une salle' form.",
        "open_status": {"status": "open", "evidence": "Live salles page with booking path and current rate table; FER Geneva hosting 2027 events per the R1 pack.", "capture": CAP_FS},
        "photos": "6 candidate image URLs listed from the operator page; 4 downloaded under captures/photos/fer-geneve/.",
        "conflicts": ("The pro.geneve.com tourism directory prints 'Rue de St-Jean 98 - 1200 Genève' while the FER contacts "
                      "page prints '98, rue de Saint-Jean / 1201 Genève' — the official FER page (1201) is used; the directory "
                      "row alignment (theatre 295 / banquet-cocktail 150-200 / classroom 64) is logged with leading-alignment "
                      "ambiguity and not combined."),
        "field_coverage": {
            "name": cell_supported("Location de salles - FER Genève", CAP_FS, SU5),
            "address": cell_supported("98, rue de Saint-Jean 1201 Genève", CAP_FC, SU5, "Official FER contacts page; the ge.ch R1 capture prints 'Rue de Saint-Jean 98'."),
            "neighbourhood": cell_supported("Les Délices", "captures/geo/fer-geneve-nominatim.json", SU5, "District from Nominatim (tier 3); 'proximité immédiate de la gare Cornavin' per the operator page."),
            "coordinates": cell_supported("FER Service de documentation, 98, Rue de Saint-Jean, Les Délices", "captures/geo/fer-geneve-nominatim.json", SU5, "Nominatim geocode of the official contacts-page address; FER building at the venue address, lat 46.2062762 lon 6.1382883."),
            "website": cell_supported("Location de salles - FER Genève", CAP_FS, SU5),
            "phone_contact_route": cell_supported("E-mail : salles@fer-ge.ch Téléphone : 058 715 37 20", CAP_FS, SU5),
            "open_closed_status": cell_supported("Pré-réserver une salle", CAP_FS, SU5, "Live booking path; rate table current."),
            "rooms_available": cell_supported("D'une capacité de 6 à 100 personnes", CAP_FS, SU5, "Rooms A, A1, A2, B, C, D, E, F, I, Ormeaux + 295-seat auditorium per the tarif table; Campus Spark rooms at Plan-les-Ouates (290-seat auditorium) noted separately."),
            "capacity_50_seated": cell_supported("Ormeaux 50* 50 34 -", CAP_FS, SU5, "Ormeaux school 50 (default*) / U 50; A1/A2/B/C U-shape 50 (default*) — the tarif table lists these as places by configuration."),
            "capacity_50_standing": cell_unknown("No standing/cocktail figure in the tarif table — confirm a 50-person standing reception."),
            "capacity_basis": cell_supported("Nombre de places selon la configuration", CAP_FS, SU5, "capacity_comfortable refers to the published configuration places (school/U) of the 50-covering rooms."),
            "minimum_spend_or_numbers": cell_unknown("No minimum spend published; member pricing requires FER membership."),
            "published_rates_chf": cell_supported("Prix public (CHF)", CAP_FS, SU5, "A1/A2/B/C CHF 620.- day / 520.- half-day public; Ormeaux 980/810; auditorium 3300/2100; members less."),
            "package_rates": cell_unknown("No packages published."),
            "what_is_included": cell_unknown("Package contents not published; configuration change CHF 150.- and auditorium setup CHF 140.-/hour are the only add-on terms."),
            "deposit_cancellation_terms": cell_unknown("No deposit/cancellation terms published on the captured pages."),
            "av_screen": cell_unknown("'équipées de technologies modernes et d'équipements de très haute qualité' is a general claim — no per-room AV inventory."),
            "pa_microphones": cell_unknown("Not published per room."),
            "recording_streaming": cell_unknown("Not published."),
            "wifi": cell_unknown("Not published."),
            "power": cell_unknown("Not published."),
            "catering_in_house": cell_supported("Restaurant Cercle du Rhône", CAP_FS, SU5),
            "catering_approved_list": cell_unknown("No approved list published."),
            "external_catering_allowed": cell_unknown("No external-catering rule published."),
            "bar_beer_rules_licence": cell_unknown("No bar/beer rule or licence basis published — event-licence question."),
            "hire_window": cell_unknown("Journée/1/2 journée tranches with no clock hours published."),
            "transit": cell_supported("proximité immédiate de la gare Cornavin et du centre-ville de Genève", CAP_FS, SU5),
            "step_free_lift": cell_supported("Accès PMR", CAP_FS, SU5, "Every room row is marked PMR-accessible in the tarif table; lift details not published."),
            "parking_loading": cell_unknown("Not published."),
            "verification_questions_posed": cell_supported("Pré-réserver une salle", CAP_FS, SU5, "7 verification questions recorded in this record."),
            "questions_confirmed_in_public_text": cell_conditional("Tarifs et configurations", CAP_FS, SU5, "Confirmed in public text: capacities by configuration, public/member rates, PMR access and Cornavin proximity. Not confirmed: tranche clock hours, AV, Wi-Fi, catering/alcohol and deposit terms."),
        },
    },
})

# ---------------------------------------------------------------- 6. Paléo Festival Nyon
SU6 = "https://www.paleo.ch/"
CAP_P = "captures/venues/paleo-festival-home/page.txt"
REC.append({
    "name": "Paléo Festival Nyon — open-air festival site (lead, no published room hire)",
    "city_slug": "geneva-ch",
    "address": "Rte de St-Cergue 312, 1260 Nyon (festival office address as printed on paleo.ch; the 2027 festival-site address is not separately published on the captured page)",
    "capacity_comfortable": 0,
    "capacity_basis": "unknown",
    "screen_status": "unknown",
    "wifi_status": "unknown",
    "catering_policy": "unknown",
    "recording_suitability": "unknown",
    "estimated_cost_usd": None,
    "cost_basis": "unknown",
    "booking_url": SU6,
    "cost_local_amount": None,
    "cost_local_currency": None,
    "hourly_rate_usd": None,
    "estimated_hours": None,
    "rate_estimate_note": None,
    "hourly_rate_local": None,
    "rate_currency": None,
    "cost_rate_unit": "unknown",
    "opening_hours": None,
    "closing_time": None,
    "max_booking_hours": None,
    "event_window_status": "unknown",
    "event_window_evidence": None,
    "latitude": 46.4023424,
    "longitude": 6.211558,
    "needs_human_verify": True,
    "source_url": SU6,
    "source_title": "Homepage | Paléo Festival Nyon (official paleo.ch, fetched 2026-12-12; /en/practical and /en/contact serve the same homepage shell)",
    "accessed_on": ACC,
    "verification_questions": [
        "Room and fit: Paléo is Switzerland's largest open-air festival — confirm whether any 50-person indoor/hired space exists on the festival site and its seated/standing capacity.",
        "Site address: confirm the 2027 festival-site address (the captured footer prints the office address Rte de St-Cergue 312, 1260 Nyon).",
        "Cost: no hire rates published — confirm whether the site (or an associated space) can be hired for a community event and the rate basis.",
        "Hire window: festival dates 19–25 July 2027 (7 days, 50th edition) — confirm whether a 12-hour 09:00–21:00 booking is possible outside/within the festival and the earliest access/latest vacate.",
        "Catering and alcohol: festival food/beverage rules (and the 'No Cash' policy noted in the site navigation) — confirm in-house vs external catering and the event-licence route for alcohol.",
        "Technical: AV/screen, PA/microphones, recording/streaming and power are not published — confirm per space.",
        "Wi-Fi: not published — confirm coverage for any hired space.",
        "Access: transit from Geneva (Nyon by train), parking/loading and step-free access are not published on the captured pages — confirm; Nyon sits ~20 km from Geneva inside the 50 km radius (city_input.json).",
    ],
    "verification_question_kinds": [
        "capacity", "location", "cost_unknown", "event_window",
        "other_material", "screen", "wifi", "accessibility",
    ],
    "evidence": {
        "observed_facts": (
            "Official Paléo homepage (paleo.ch, fetched 2026-12-12): 'See you from 19 to 25 July 2027 for the next edition of Paléo! To celebrate its 50th anniversary, the Festival will exceptionally take place over 7 days.'; 'Switzerland's largest open-air festival'; 'The 49th Paléo Festival Nyon (21–26 July) will draw to a close this evening after a week that surpassed every expectation.'; footer: 'Paléo Festival Nyon – Here we dance, we sing… and sometimes we lose a shoe.' with 'Rte de St-Cergue 312 / 1260 Nyon / +41 (0)22 365 10 10'. Site navigation lists 'Practical information', 'Contact', 'Equipment hire', 'No Cash'. The /en/practical and /en/contact fetches returned the same homepage shell (no extractable practical-info body). No room-hire, capacity, rate, AV, catering or accessibility figures are published on the captured page."),
        "inference": (
            "Paléo is a 2027 R1-pack lead (50th edition, 19–25 July 2027, ~20 km from Geneva inside the 50 km radius). It is an open-air music festival, not a room-hire venue; the record is retained as an identity-verified lead with every room/commercial/technical field unknown and a verification question each, per the evidence rules."),
        "geo": "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=Rte%20de%20St-Cergue%20312%2C%201260%20Nyon%2C%20Switzerland",
        "geo_tier": "address (office address as printed; Nominatim resolved '312, Route de Saint-Cergue, Nyon' at street/address level — the festival-site grounds are not separately geocoded; capture captures/geo/paleo-festival-nominatim.json)",
        "transit": "Unknown from the captured pages — no train/bus line to Nyon is printed; verification question covers transit from Geneva.",
        "decision_checks": {
            "catering": {"status": "unknown", "detail": "No catering statement on the captured page (festival food/beverage exists but no hire-catering rule).", "question": "Confirm catering rules for a hired 50-person space on the festival site."},
            "food_delivery": {"status": "unknown", "detail": "No delivery rule published.", "question": "May catering be delivered by an external provider?"},
            "alcohol": {"status": "unknown", "detail": "No alcohol permission or licence basis published; route Paléo office (+41 22 365 10 10); the address's tax-office position is not stated in any capture — verify, never a desk assignment.", "question": "Confirm the event-licence route for alcohol service."},
        },
        "lead_provenance": ("GENEVA R1 2027 event pack lead — Paléo Festival Nyon 2027 (50th edition), 19–25 July 2027, "
                            "'Nyon (~20 km from Geneva, inside the 50 km metro radius)' (paleo_home.txt capture; "
                            "city_input.json metro_radius_note)."),
        "contact_route": "Rte de St-Cergue 312, 1260 Nyon / +41 (0)22 365 10 10; 'Contact' page (same homepage shell as fetched).",
        "open_status": {"status": "open", "evidence": "Active festival: 2027 edition announced (19–25 July, 7 days for the 50th); the 49th edition closed 26 July 2026 per the homepage news line.", "capture": CAP_P},
        "photos": "6 candidate image URLs listed from the homepage capture; 0 downloaded (srcset/redirect failures — reasons in photo_candidates.json); view kinds are filename/alt-derived, not visually verified.",
        "field_coverage": {
            "name": cell_supported("Paléo Festival Nyon", CAP_P, SU6),
            "address": cell_supported("Rte de St-Cergue 312 1260 Nyon", CAP_P, SU6, "Office address as printed; festival-site address unpublished."),
            "neighbourhood": cell_supported("Nyon", CAP_P, SU6, "City of Nyon (Vaud) per the printed address and the R1 pack."),
            "coordinates": cell_supported("312, Route de Saint-Cergue, Nyon, District de Nyon, Vaud, 1260", "captures/geo/paleo-festival-nominatim.json", SU6, "Nominatim geocode of the printed office address; lat 46.4023424 lon 6.211558; festival-site grounds not separately geocoded."),
            "website": cell_supported("Homepage | Paléo Festival Nyon", CAP_P, SU6),
            "phone_contact_route": cell_supported("+41 (0)22 365 10 10", CAP_P, SU6),
            "open_closed_status": cell_supported("See you from 19 to 25 July 2027 for the next edition of Paléo!", CAP_P, SU6, "2027 edition announced; festival active."),
            "rooms_available": cell_unknown("No room/space inventory published — open-air festival site; confirm any 50-person hired space."),
            "capacity_50_seated": cell_unknown("No capacity published on the captured page."),
            "capacity_50_standing": cell_unknown("No capacity published."),
            "capacity_basis": cell_unknown("No published figure; capacity_comfortable 0 with basis unknown."),
            "minimum_spend_or_numbers": cell_unknown("Not published."),
            "published_rates_chf": cell_unknown("No hire rates published — record as unpublished (the CHF 3/4/50/10 figures on the homepage are ticket/news items, not hire rates)."),
            "package_rates": cell_unknown("Not published."),
            "what_is_included": cell_unknown("Not published."),
            "deposit_cancellation_terms": cell_unknown("Not published."),
            "av_screen": cell_unknown("Not published."),
            "pa_microphones": cell_unknown("Not published."),
            "recording_streaming": cell_unknown("Not published."),
            "wifi": cell_unknown("Not published."),
            "power": cell_unknown("Not published ('Equipment hire' is a commercial extra, not a power spec)."),
            "catering_in_house": cell_unknown("Not published."),
            "catering_approved_list": cell_unknown("Not published."),
            "external_catering_allowed": cell_unknown("Not published."),
            "bar_beer_rules_licence": cell_unknown("Not published — event-licence question."),
            "hire_window": cell_unknown("Festival dates 19–25 July 2027 published; hire window not published."),
            "transit": cell_unknown("Not published on the captured pages."),
            "step_free_lift": cell_unknown("Not published."),
            "parking_loading": cell_unknown("Not published."),
            "verification_questions_posed": cell_supported("Practical information", CAP_P, SU6, "7 verification questions recorded in this record."),
            "questions_confirmed_in_public_text": cell_conditional("See you from 19 to 25 July 2027 for the next edition of Paléo!", CAP_P, SU6, "Confirmed in public text: identity, 2027 dates, office address and phone. Every room/commercial/technical field is unconfirmed."),
        },
    },
})

# ---------------------------------------------------------------- 7. Impact Hub Grand Salon
SU7 = "https://geneva.impacthub.net/rooms/grand-salon/"
CAP_IHG = "captures/venues/impact-hub-grand-salon/page.txt"
CAP_IHS = "captures/venues/impact-hub-spaces/page.txt"
CAP_IPS = "captures/venues/impact-hub-petit-salon/page.txt"
REC.append({
    "name": "Impact Hub Geneva — Grand Salon",
    "city_slug": "geneva-ch",
    "address": "Rue Fendt 1, 1201 Genève",
    "capacity_comfortable": 50,
    "capacity_basis": "seated",
    "screen_status": "confirmed",
    "wifi_status": "confirmed",
    "catering_policy": "in_house_available",
    "recording_suitability": "likely_good",
    "estimated_cost_usd": 3479.64,
    "cost_basis": "estimated_from_rate",
    "booking_url": "https://geneva.impacthub.ch/form/space-geneva",
    "cost_local_amount": 3000.0,
    "cost_local_currency": "CHF",
    "hourly_rate_usd": 289.97,
    "estimated_hours": 12,
    "rate_estimate_note": (
        "Official Impact Hub Geneva spaces page (geneva.impacthub.net, fetched 2026-12-12) lists Grand Salon at "
        "'1000,- / 4 heures' (90 m2, 20-150 personnes). Modeled linearly to the 12-hour window: 3 blocks x CHF 1,000 = "
        "CHF 3,000. " + FX_NOTE + ": 3,000 x 1.159862 = 3,479.59 USD; the recorded 3,479.64 USD is the 2-decimal hourly "
        "rate (CHF 250/h = 289.97 USD/h) x 12 per the schema product rule. Linear scaling of the 4-hour block, member "
        "discounts (−15% event spaces, 6-month contract) and weekend availability are assumptions; a written quote is "
        "required."),
    "hourly_rate_local": 250.0,
    "rate_currency": "CHF",
    "cost_rate_unit": "hour",
    "opening_hours": "09:00-19:00 Monday-Friday (hub reception hours per official footer; event-space hire hours not published)",
    "closing_time": "19:00",
    "max_booking_hours": None,
    "event_window_status": "unknown",
    "event_window_evidence": None,
    "latitude": 46.210523,
    "longitude": 6.141184,
    "needs_human_verify": True,
    "source_url": SU7,
    "source_title": "Grand Salon – Impact Hub Geneva (official room page, fetched 2026-12-12); spaces listing (geneva.impacthub.net/fr/spaces-reservations/, fetched 2026-12-12)",
    "accessed_on": ACC,
    "verification_questions": [
        "Hire window: the official footer states reception hours 'Monday-Friday : 9h00-19h00' — confirm whether the Grand Salon can be booked for a 12-hour 09:00–21:00 event and for Saturday, since the booking calendar/form is required to confirm weekend event-space availability.",
        "Cost: published rate CHF 1,000 per 4 hours (two blocks would be CHF 2,000 for 8 hours; three blocks CHF 3,000 for 12 hours — linear scaling is an assumption); confirm the exact all-in price, the −15% member discount applicability and any weekend surcharge.",
        "Room fit: 'up to 50 people, with chairs & tables' is an exact 50-seat match but 'Ideal 30 people, with chairs and 6 tables' — confirm a 50-person seated configuration is bookable and comfortable.",
        "Recording: 'Livestreaming professionnel' is offered as an extra — confirm self-run recording/streaming is permitted in the room.",
        "Catering and alcohol: 'Restauration durable' is offered as an extra — confirm in-house rules, external caterers, and the event-licence route for alcohol (licence question, never assumed; tax-office position not stated in any capture).",
        "Booking terms: confirm deposit/cancellation terms via the event-space request form (geneva.impacthub.ch/form/space-geneva); no contract terms are published on the spaces page.",
        "Access: step-free access/lift, parking and transit are not published on the captured pages — confirm.",
    ],
    "verification_question_kinds": [
        "event_window", "final_quote", "capacity", "other_material",
        "booking_terms", "accessibility", "location",
    ],
    "evidence": {
        "observed_facts": (
            "Official Grand Salon room page (geneva.impacthub.net/rooms/grand-salon/, fetched 2026-12-12): 'Seating: Ideal 30 people, with chairs and 6 tables (up to 50 people, with chairs & tables) (up to 120 people, with chairs only) Standing: 150 people'; 'Equipment: Tables and chairs, Big screen, Flipcharts, High-speed WiFi, Electrical sockets, Audio installation'; 'Book our spaces here' -> https://geneva.impacthub.ch/form/space-geneva. Official spaces listing (geneva.impacthub.net/fr/spaces-reservations/, fetched 2026-12-12): Grand Salon '90 m2 / 1000,- / 4 heures / 20-150 personnes'; member discounts '–50% de réduction sur les salles de réunion –15% sur les espaces événementiels' with 'Un contrat d'adhésion de 6 mois minimum est requis'; Extras: 'Livestreaming professionnel, Audio, photo et vidéo, Conseil et accompagnement, Restauration durable'; footer 'geneva@impacthub.net | +41 79 742 15 84 Rue Fendt, 1 – 1201 Genève Monday-Friday : 9h00-19h00'. The q4-2026 pack recorded CHF 950/4h at 2026-08-13; the current capture prints CHF 1,000/4h — the December figure is used."),
        "inference": (
            "Impact Hub Geneva's Grand Salon is an exact 50-person seated match (chairs & tables) with confirmed screen, Wi-Fi, sockets and audio installation, and a published CHF 1,000/4h rate — the strongest 50-person candidate in this pack; the 12-hour/Saturday window, recording policy, catering/alcohol rules and booking terms remain verification questions."),
        "geo": "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=Rue%20Fendt%201%2C%201201%20Gen%C3%A8ve%2C%20Switzerland",
        "geo_tier": "address (Nominatim feature 'Impact Hub, Maison de l'Avenir, 1, Rue Fendt, Les Grottes, Genève, 1201', coworking; capture captures/geo/impact-hub-geneva-nominatim.json)",
        "transit": "Unknown from the captured pages — no station/tram line is printed; verification question covers transit.",
        "decision_checks": {
            "catering": {"status": "conditional", "detail": "'Restauration durable' is offered as an Impact Hub extra; no catering rules or approved list published.", "capture": CAP_IHS, "question": "Confirm in-house catering rules and whether external caterers are allowed."},
            "food_delivery": {"status": "unknown", "detail": "No delivery rule published.", "question": "May catering be delivered by an external provider?"},
            "alcohol": {"status": "unknown", "detail": "No alcohol permission or licence basis published; route geneva@impacthub.net (+41 79 742 15 84); the address's tax-office position is not stated in any capture — verify, never a desk assignment.", "question": "Confirm the event-licence route for alcohol service."},
        },
        "lead_provenance": ("GENEVA 2026-q4 venue pack lead (approved earlier Geneva research; re-fetched 2026-12-12). "
                            "Not a 2027 R1-pack event venue — retained for venue depth from the same city's prior lead pool."),
        "contact_route": "geneva@impacthub.net / +41 79 742 15 84; booking form https://geneva.impacthub.ch/form/space-geneva.",
        "open_status": {"status": "open", "evidence": "Live room page and booking form; hub operating (reception hours printed).", "capture": CAP_IHG},
        "photos": "6 candidate image URLs listed across the hub pages; 4 downloaded under captures/photos/impact-hub-geneva/.",
        "field_coverage": {
            "name": cell_supported("Grand Salon", CAP_IHG, SU7),
            "address": cell_supported("Rue Fendt, 1 – 1201 Genève", CAP_IHS, SU7),
            "neighbourhood": cell_supported("Les Grottes", "captures/geo/impact-hub-geneva-nominatim.json", SU7, "District from Nominatim (tier 3); 'Maison de l'Avenir' building name."),
            "coordinates": cell_supported("Impact Hub, Maison de l'Avenir, 1, Rue Fendt, Les Grottes", "captures/geo/impact-hub-geneva-nominatim.json", SU7, "Nominatim geocode of the official footer address; lat 46.210523 lon 6.141184 (coworking)."),
            "website": cell_supported("Grand Salon – Impact Hub Geneva", CAP_IHG, SU7),
            "phone_contact_route": cell_supported("geneva@impacthub.net | +41 79 742 15 84", CAP_IHS, SU7),
            "open_closed_status": cell_supported("Monday-Friday : 9h00-19h00", CAP_IHS, SU7, "Hub operating with printed reception hours."),
            "rooms_available": cell_supported("Grand Salon", CAP_IHG, SU7, "Hub also lists Petit Salon, Board Room, Brainstorming Room, Lounge Room, Impact Room and the Entire Floor & Café Area on the spaces page."),
            "capacity_50_seated": cell_supported("(up to 50 people, with chairs & tables)", CAP_IHG, SU7, "Exact 50-person seated match; ideal 30 with chairs and 6 tables."),
            "capacity_50_standing": cell_supported("Standing: 150 people", CAP_IHG, SU7),
            "capacity_basis": cell_supported("(up to 50 people, with chairs & tables)", CAP_IHG, SU7, "capacity_comfortable refers to the published seated-with-tables figure."),
            "minimum_spend_or_numbers": cell_unknown("No minimum spend published; member contract 6 months minimum for discounts."),
            "published_rates_chf": cell_supported("1000,- / 4 heures", CAP_IHS, SU7, "Per 4-hour block; hourly equivalent CHF 250."),
            "package_rates": cell_unknown("No packages published."),
            "what_is_included": cell_supported("Tables and chairs Big screen Flipcharts High-speed WiFi Electrical sockets Audio installation", CAP_IHG, SU7, "Room equipment list; staffing/catering extras separate."),
            "deposit_cancellation_terms": cell_unknown("No contract terms published on the spaces page — the request form is required."),
            "av_screen": cell_supported("Big screen", CAP_IHG, SU7),
            "pa_microphones": cell_conditional("Audio installation", CAP_IHG, SU7, "Audio installation listed; microphones not itemised — confirm PA/mics for the room."),
            "recording_streaming": cell_supported("Livestreaming professionnel", CAP_IHS, SU7, "Professional livestreaming offered as an extra; self-run recording policy not stated — likely_good pending confirmation."),
            "wifi": cell_supported("High-speed WiFi", CAP_IHG, SU7),
            "power": cell_supported("Electrical sockets", CAP_IHG, SU7),
            "catering_in_house": cell_supported("Restauration durable", CAP_IHS, SU7),
            "catering_approved_list": cell_unknown("No approved list published."),
            "external_catering_allowed": cell_unknown("No external-catering rule published."),
            "bar_beer_rules_licence": cell_unknown("No bar/beer rule or licence basis published — event-licence question."),
            "hire_window": cell_conditional("Monday-Friday : 9h00-19h00", CAP_IHS, SU7, "Reception hours, not a published event-hire window; 12-hour/Saturday availability unconfirmed."),
            "transit": cell_unknown("Not published on the captured pages."),
            "step_free_lift": cell_unknown("Not published."),
            "parking_loading": cell_unknown("Not published."),
            "verification_questions_posed": cell_supported("Book our spaces here", CAP_IHG, SU7, "7 verification questions recorded in this record."),
            "questions_confirmed_in_public_text": cell_conditional("Book our spaces here", CAP_IHG, SU7, "Confirmed in public text: capacities, room equipment, CHF 1,000/4h rate and contact. Not confirmed: hire window, recording policy, catering/alcohol rules and booking terms."),
        },
    },
})

# ---------------------------------------------------------------- 8. Impact Hub Petit Salon
SU8 = "https://geneva.impacthub.net/rooms/petit-salon/"
REC.append({
    "name": "Impact Hub Geneva — Petit Salon",
    "city_slug": "geneva-ch",
    "address": "Rue Fendt 1, 1201 Genève",
    "capacity_comfortable": 40,
    "capacity_basis": "seated",
    "screen_status": "confirmed",
    "wifi_status": "confirmed",
    "catering_policy": "in_house_available",
    "recording_suitability": "likely_good",
    "estimated_cost_usd": 1948.56,
    "cost_basis": "estimated_from_rate",
    "booking_url": "https://geneva.impacthub.ch/form/space-geneva",
    "cost_local_amount": 1680.0,
    "cost_local_currency": "CHF",
    "hourly_rate_usd": 162.38,
    "estimated_hours": 12,
    "rate_estimate_note": (
        "Official Impact Hub Geneva spaces page (geneva.impacthub.net, fetched 2026-12-12) lists Petit Salon at "
        "'560.- / 4 heures' (40 m2, 10-40 personnes). Modeled linearly to the 12-hour window: 3 blocks x CHF 560 = "
        "CHF 1,680. " + FX_NOTE + ": 1,680 x 1.159862 = 1,948.57 USD; the recorded 1,948.56 USD is the 2-decimal "
        "hourly rate (CHF 140/h = 162.38 USD/h) x 12 per the schema product rule. Linear scaling is an assumption; a "
        "written quote is required. NOTE: the q4-2026 pack recorded CHF 550/4h at 2026-08-13; the current capture "
        "prints CHF 560/4h — the December figure is used."),
    "hourly_rate_local": 140.0,
    "rate_currency": "CHF",
    "cost_rate_unit": "hour",
    "opening_hours": "09:00-19:00 Monday-Friday (hub reception hours per official footer; event-space hire hours not published)",
    "closing_time": "19:00",
    "max_booking_hours": None,
    "event_window_status": "unknown",
    "event_window_evidence": None,
    "latitude": 46.210523,
    "longitude": 6.141184,
    "needs_human_verify": True,
    "source_url": SU8,
    "source_title": "Petit Salon – Impact Hub Geneva (official room page, fetched 2026-12-12); spaces listing (geneva.impacthub.net/fr/spaces-reservations/, fetched 2026-12-12)",
    "accessed_on": ACC,
    "verification_questions": [
        "Capacity shortfall: Petit Salon publishes 'up to 40 people, chairs only' and 20 with chairs & tables (middle and sides) — it is BELOW the 50-person target; confirm whether 40 chairs-only (or 50 standing) is acceptable for a 50-person community event, or book the Grand Salon (up to 50 with chairs & tables) instead.",
        "Hire window: confirm Saturday and 12-hour 09:00–21:00 availability via the booking form (footer reception hours are Monday-Friday 9h00-19h00).",
        "Cost: published CHF 560 per 4 hours — confirm the exact all-in price for the booking and member-discount applicability.",
        "Equipment: the room page lists Big screen/High-speed WiFi/Electrical sockets/Audio installation — confirm per-room AV and recording policy for a 50-person event.",
        "Catering and alcohol: confirm in-house rules ('Restauration durable' extra), external caterers, and the event-licence route for alcohol (licence question, never assumed).",
        "Booking terms: confirm deposit/cancellation via the request form; no contract terms published.",
    ],
    "verification_question_kinds": [
        "capacity", "event_window", "final_quote", "screen",
        "booking_terms", "other_material",
    ],
    "evidence": {
        "observed_facts": (
            "Official Petit Salon room page (geneva.impacthub.net/rooms/petit-salon/, fetched 2026-12-12): 'Seating: Ideal 16 people, with chairs & tables in the middle (up to 20 people, with chairs & tables in the middle and sides) (up to 40 people, chairs only) Standing: 60 people'; 'Equipment: Tables and chairs, Big screen, Flipcharts, High-speed WiFi, Electrical sockets, Audio installation'. Spaces listing (fr/spaces-reservations/, fetched 2026-12-12): Petit Salon '40 m2 / 560.- / 4 heures / 10-40 personnes'. Same hub contact/footer as the Grand Salon record."),
        "inference": (
            "Petit Salon is a secondary/backup Impact Hub room below the 50-person target (40 chairs-only maximum); the shortfall is declared and the Grand Salon is the preferred same-hub room. Rate CHF 560/4h published; window, recording, catering/alcohol and booking terms remain verification questions."),
        "geo": "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=Rue%20Fendt%201%2C%201201%20Gen%C3%A8ve%2C%20Switzerland",
        "geo_tier": "address (same hub as the Grand Salon record; Nominatim feature 'Impact Hub, Maison de l'Avenir, 1, Rue Fendt'; capture captures/geo/impact-hub-geneva-nominatim.json)",
        "transit": "Unknown from the captured pages — no station/tram line is printed.",
        "decision_checks": {
            "catering": {"status": "conditional", "detail": "'Restauration durable' offered as a hub extra; no rules published.", "capture": CAP_IHS, "question": "Confirm in-house catering rules and external caterers."},
            "food_delivery": {"status": "unknown", "detail": "No delivery rule published.", "question": "May catering be delivered by an external provider?"},
            "alcohol": {"status": "unknown", "detail": "No alcohol permission or licence basis published; route geneva@impacthub.net; the address's tax-office position is not stated in any capture — verify, never a desk assignment.", "question": "Confirm the event-licence route for alcohol service."},
        },
        "lead_provenance": "GENEVA 2026-q4 venue pack lead (approved earlier Geneva research; re-fetched 2026-12-12).",
        "contact_route": "geneva@impacthub.net / +41 79 742 15 84; booking form https://geneva.impacthub.ch/form/space-geneva.",
        "open_status": {"status": "open", "evidence": "Live room page and booking form.", "capture": CAP_IPS},
        "photos": "Candidate URLs listed on the hub pages (shared with the Grand Salon record); downloads under captures/photos/impact-hub-geneva/.",
        "field_coverage": {
            "name": cell_supported("Petit Salon", CAP_IPS, SU8),
            "address": cell_supported("Rue Fendt, 1 – 1201 Genève", CAP_IHS, SU8),
            "neighbourhood": cell_supported("Les Grottes", "captures/geo/impact-hub-geneva-nominatim.json", SU8),
            "coordinates": cell_supported("Impact Hub, Maison de l'Avenir, 1, Rue Fendt, Les Grottes", "captures/geo/impact-hub-geneva-nominatim.json", SU8, "Same hub as the Grand Salon record; lat 46.210523 lon 6.141184."),
            "website": cell_supported("Petit Salon – Impact Hub Geneva", CAP_IPS, SU8),
            "phone_contact_route": cell_supported("geneva@impacthub.net | +41 79 742 15 84", CAP_IHS, SU8),
            "open_closed_status": cell_supported("Monday-Friday : 9h00-19h00", CAP_IHS, SU8),
            "rooms_available": cell_supported("Petit Salon", CAP_IPS, SU8),
            "capacity_50_seated": cell_supported("(up to 40 people, chairs only)", CAP_IPS, SU8, "BELOW the 50-person target; 20 with chairs & tables; shortfall declared."),
            "capacity_50_standing": cell_supported("Standing: 60 people", CAP_IPS, SU8),
            "capacity_basis": cell_supported("(up to 40 people, chairs only)", CAP_IPS, SU8, "capacity_comfortable refers to the published chairs-only seated figure."),
            "minimum_spend_or_numbers": cell_unknown("No minimum spend published."),
            "published_rates_chf": cell_supported("560.- / 4 heures", CAP_IHS, SU8),
            "package_rates": cell_unknown("No packages published."),
            "what_is_included": cell_supported("Tables and chairs Big screen Flipcharts High-speed WiFi Electrical sockets Audio installation", CAP_IPS, SU8),
            "deposit_cancellation_terms": cell_unknown("No contract terms published."),
            "av_screen": cell_supported("Big screen", CAP_IPS, SU8),
            "pa_microphones": cell_conditional("Audio installation", CAP_IPS, SU8, "Audio installation listed; microphones not itemised."),
            "recording_streaming": cell_supported("Livestreaming professionnel", CAP_IHS, SU8, "Hub extra; self-run policy not stated — likely_good pending confirmation."),
            "wifi": cell_supported("High-speed WiFi", CAP_IPS, SU8),
            "power": cell_supported("Electrical sockets", CAP_IPS, SU8),
            "catering_in_house": cell_supported("Restauration durable", CAP_IHS, SU8),
            "catering_approved_list": cell_unknown("No approved list published."),
            "external_catering_allowed": cell_unknown("No external-catering rule published."),
            "bar_beer_rules_licence": cell_unknown("No bar/beer rule or licence basis published."),
            "hire_window": cell_conditional("Monday-Friday : 9h00-19h00", CAP_IHS, SU8, "Reception hours, not a published hire window."),
            "transit": cell_unknown("Not published."),
            "step_free_lift": cell_unknown("Not published."),
            "parking_loading": cell_unknown("Not published."),
            "verification_questions_posed": cell_supported("Book our spaces here", CAP_IPS, SU8, "6 verification questions recorded in this record."),
            "questions_confirmed_in_public_text": cell_conditional("Book our spaces here", CAP_IPS, SU8, "Confirmed in public text: capacity, equipment, CHF 560/4h rate and contact. Not confirmed: window, recording, catering/alcohol and terms."),
        },
    },
})

# ---------------------------------------------------------------- 9. Plainpalais Salle des Assemblées
SU9 = "https://www.geneve.ch/salle-communale-plainpalais"
CAP_PL = "captures/venues/plainpalais-salle/page.txt"
CAP_TAR = "captures/venues/geneva-tarif-pdf/page.txt"
CAP_FIT = "captures/venues/plainpalais-fiche-technique/page.txt"
CAP_REG = "captures/venues/plainpalais-reglement/page.txt"
REC.append({
    "name": "Salle communale de Plainpalais — Salle des Assemblées (Ville de Genève)",
    "city_slug": "geneva-ch",
    "address": "Rue de Carouge 52, 1205 Genève",
    "capacity_comfortable": 100,
    "capacity_basis": "seated",
    "screen_status": "unknown",
    "wifi_status": "unknown",
    "catering_policy": "in_house_available",
    "recording_suitability": "unknown",
    "estimated_cost_usd": 1421.99,
    "cost_basis": "published_rate",
    "booking_url": SU9,
    "cost_local_amount": 1226.0,
    "cost_local_currency": "CHF",
    "hourly_rate_usd": None,
    "estimated_hours": None,
    "rate_estimate_note": (
        "Official municipal tarif PDF (geneve.ch/document/tarifs-location-salles-communales-ville-geneve-2024, dated "
        "12.01.2024, fetched 2026-12-12) lists PLAINPALAIS Salle des Assemblées, Lun-dim, hourly tranches: 9h00-19h00 "
        "CHF 92, 19h00-24h00 CHF 102, 0h00-05h00 CHF 112, with preparation/cleanup CHF 51/hour and a minimum of 1 hour "
        "before and after the event. For a 12-hour 09:00-21:00 booking plus 1h prep and 1h strike: 10 x CHF 92 + 2 x "
        "CHF 102 + 2 x CHF 51 = CHF 1,226. " + FX_NOTE + ": 1,226 x 1.159862 = 1,421.99 USD. The rate sheet is dated "
        "12.01.2024 — current (2026/2027) rates need confirmation, and the extracted PDF text is column-jumbled, so the "
        "room-to-tranche mapping is read with leading-alignment inference (corroborated by the 2026-q4 pack reading)."),
    "hourly_rate_local": None,
    "rate_currency": None,
    "cost_rate_unit": "hour",
    "opening_hours": "Rental tranches 9h00-19h00 / 19h00-24h00 / 0h00-05h00, Lun-dim (2024 tarif sheet)",
    "closing_time": None,
    "max_booking_hours": None,
    "event_window_status": "allows_to_6",
    "event_window_evidence": {
        "url": "https://www.geneve.ch/document/tarifs-location-salles-communales-ville-geneve-2024",
        "title": "Tarifs de location des salles communales 2024 (Ville de Genève PDF, fetched 2026-12-12)",
        "accessed_on": ACC,
        "claim": "The 2024 municipal tarif sheet lists Salle des Assemblées rental tranches 9h00-19h00, 19h00-24h00 and 0h00-05h00, Lun-dim — a published interval covering 09:00-17:00 and 09:00-18:00 (allows_to_6); a 09:00-21:00 event is covered by the first two tranches.",
    },
    "latitude": 46.1940027,
    "longitude": 6.1434479,
    "needs_human_verify": True,
    "source_url": SU9,
    "source_title": "Salle communale de Plainpalais | Ville de Genève (official geneve.ch page, fetched 2026-12-12); tarifs PDF + fiche technique + règlement LC 21 371 (fetched 2026-12-12)",
    "accessed_on": ACC,
    "verification_questions": [
        "Rates: the published tarif sheet is dated 12.01.2024 (CHF 92/h 9-19h, CHF 102/h 19-24h, prep/cleanup CHF 51/h) — confirm current 2026/2027 rates and the exact booking procedure via the Gérance Immobilière Municipale (tel 022 418 49 50).",
        "AV/screen: the official page and fiche technique list capacities, sound/lighting inventory and stage power but no screen/projector statement — confirm AV inventory for the Salle des Assemblées.",
        "Wi-Fi: no Wi-Fi statement published — confirm coverage in the hired room.",
        "Accessibility conflict: the geneve.ch page says 'Partiellement accessible en fauteuil roulant' with 'Toilettes non accessibles en fauteuil roulant', while the 2024 fiche technique says 'ACCÈS HANDICAPÉS Accès conforme' — confirm the current step-free status of the hired room, its toilet and entrance.",
        "Catering: only the grande salle, the Salle des Assemblées and the basement kitchen are rentable via the Gérance Immobilière — confirm kitchen hire rules, external caterers, and the bar equipment ('Tiroirs frigo, 2 machines à café') with the event-licence route for alcohol (licence question, never assumed; tax-office position not stated in any capture).",
        "Booking terms: the règlement (LC 21 371) sets the application window ('au plus tôt 6 mois, mais au plus tard 30 jours'), a deposit fixed at contract conclusion ('déposée auprès de la Caisse municipale ... au plus tard la veille de la manifestation', returned within 10 days after handover), permits one week before the event, and tenant cancellation retaining 'jusqu'à 2 mois avant la manifestation : 50 % ; au-delà, la totalité' — confirm the current reading of the cancellation clause and any 2027 amendments.",
        "Hire window: confirm earliest access/latest vacate for a 12-hour 09:00-21:00 event including the mandatory 1h prep before and 1h strike after.",
        "Transit and parking/loading: no station/tram line or loading bay is published on the captured pages — confirm (the fiche lists 1 monte-charge goods lift).",
    ],
    "verification_question_kinds": [
        "final_quote", "screen", "wifi", "accessibility", "booking_terms",
        "event_window", "location", "other_material",
    ],
    "evidence": {
        "observed_facts": (
            "Official Ville de Genève page (geneve.ch/salle-communale-plainpalais, fetched 2026-12-12, article modified 01.12.2025): 'Le nombre maximum de personnes admises dans la salle des Assemblées est de 200 sans mobilier, 150 avec des chaises et 100 avec tables et chaises.'; 'Seules la grande salle, la salle des Assemblées et la cuisine située au sous-sol peuvent être louées auprès de la Gérance Immobilière. Le théâtre Pitoëff, à l'étage, est géré par le département de la culture et du sport.'; 'Rue de Carouge 52 1205 Genève Tél. +41 22 418 49 50'; accessibility block: 'Partiellement accessible en fauteuil roulant / Toilettes non accessibles en fauteuil roulant / Place de parc partiellement accessible en fauteuil roulant'. Official 2024 tarif PDF (fetched 2026-12-12): PLAINPALAIS tranches '9h00 - 19h00' CHF 92, '19h00 - 24h00' CHF 102, '0h00 - 05h00' CHF 112, 'Assemblées Lun - dim', 'PREPARATION ET RANGEMENT *' CHF 51, '* Prévoir au minimum 1h avant et après la manifestation', 'Mis-à-jour le 12.01.2024'. Fiche technique (27/03/2024, fetched 2026-12-12): 'Salle des assemblées 200 personnes sans mobilier 150 personnes avec chaises 100 personnes avec tables et chaises'; 'ACCÈS HANDICAPÉS Accès conforme'; 'BAR Tiroirs frigo, 2 machines à café'; '1 prise scène 63A 400V'; sound inventory (Yamaha/LOTO mixers, Shure SM58/SM57 microphones, Nexo PS 15/PS 10 speakers); lighting inventory; '1 monte charge' delivery lift. Règlement LC 21 371 (fetched 2026-12-12): Art. 6 'la demande doit parvenir à la GIM au plus tôt 6 mois, mais au plus tard 30 jours'; deposit 'fixé lors de la conclusion du contrat', 'déposée auprès de la Caisse municipale ... au plus tard la veille de la manifestation', 'La restitution de la garantie ... dans un délai de 10 jours après la reddition de la salle'; Art. 13 permits 'au minimum une semaine avant la manifestation'; Art. 28 tenant cancellation: 'une partie de la redevance payée reste acquise à la Ville de Genève, à savoir : jusqu'à 2 mois avant la manifestation : 50 % ; au-delà, la totalité.'"),
        "inference": (
            "The municipal Salle des Assemblées seats 100 with tables and chairs (covering 50 seated with tables comfortably), has published 2024 hourly rates (CHF 92/h day tranche), a rentable basement kitchen, house sound/lighting inventory and PMR access per the fiche — an affordable central option; current rates, AV/Wi-Fi inventory, the accessibility conflict and the cancellation-clause reading need confirmation."),
        "geo": "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=Rue%20de%20Carouge%2052%2C%201205%20Gen%C3%A8ve%2C%20Switzerland",
        "geo_tier": "address (Nominatim feature '52, Rue de Carouge, La Cluse, Plainpalais, Genève, 1205', house; capture captures/geo/plainpalais-nominatim.json)",
        "transit": "Unknown from the captured pages — no station/tram line printed; the fiche lists a delivery goods lift (1 monte charge).",
        "decision_checks": {
            "catering": {"status": "conditional", "detail": "The basement kitchen is rentable via the Gérance Immobilière ('la cuisine située au sous-sol'); bar equipment listed in the fiche ('Tiroirs frigo, 2 machines à café').", "capture": CAP_PL, "question": "Confirm kitchen hire rules, external caterers and the approved list."},
            "food_delivery": {"status": "unknown", "detail": "No delivery rule published.", "question": "May catering be delivered by an external provider?"},
            "alcohol": {"status": "unknown", "detail": "No alcohol permission or licence basis published; route Gérance Immobilière Municipale (022 418 49 50); the address's tax-office position is not stated in any capture — verify, never a desk assignment.", "question": "Confirm the event-licence route for alcohol service."},
        },
        "lead_provenance": "GENEVA 2026-q4 venue pack lead (approved earlier Geneva research; re-fetched 2026-12-12).",
        "contact_route": "Rue de Carouge 52, 1205 Genève / Tél. +41 22 418 49 50; rental via the Gérance Immobilière Municipale; 'louer une salle communale' procedure page linked on the official page.",
        "open_status": {"status": "open", "evidence": "Official page live (modified 01.12.2025), halls 'ouvertes à la location' per the page.", "capture": CAP_PL},
        "photos": "6 candidate image URLs listed from the official page (galerie photos: 3 photos per the page); 4 downloaded under captures/photos/plainpalais/.",
        "conflicts": (
            "Accessibility: geneve.ch page 'Partiellement accessible en fauteuil roulant' vs fiche technique (2024) 'ACCÈS HANDICAPÉS Accès conforme' — both recorded, not combined. Rate sheet dated 12.01.2024 (freshness gap). The extracted tarif PDF text is column-jumbled; the room-to-tranche mapping uses leading-alignment inference corroborated by the 2026-q4 reading."),
        "field_coverage": {
            "name": cell_supported("Salle communale de Plainpalais", CAP_PL, SU9),
            "address": cell_supported("Rue de Carouge 52 1205 Genève Tél. +41 22 418 49 50", CAP_PL, SU9),
            "neighbourhood": cell_supported("Plainpalais", "captures/geo/plainpalais-nominatim.json", SU9, "District from the official page ('plaine de Plainpalais') and Nominatim 'La Cluse, Plainpalais'."),
            "coordinates": cell_supported("52, Rue de Carouge, La Cluse, Plainpalais, Genève, 1205", "captures/geo/plainpalais-nominatim.json", SU9, "Nominatim geocode of the official page address; lat 46.1940027 lon 6.1434479 (house)."),
            "website": cell_supported("Salle communale de Plainpalais | Ville de Genève - Site officiel", CAP_PL, SU9),
            "phone_contact_route": cell_supported("Tél. +41 22 418 49 50", CAP_PL, SU9),
            "open_closed_status": cell_supported("Les salles communales sous gestion de la Gérance Immobilière Municipale sont ouvertes à la location.", CAP_PL, SU9),
            "rooms_available": cell_supported("Seules la grande salle, la salle des Assemblées et la cuisine située au sous-sol peuvent être louées auprès de la Gérance Immobilière.", CAP_PL, SU9, "Grande salle 1,000/600/500; Assemblées 200/150/100; Pitoëff theatre managed by the culture department (not rentable via GIM)."),
            "capacity_50_seated": cell_supported("100 avec tables et chaises", CAP_PL, SU9, "Salle des Assemblées seats 100 with tables and chairs — covers 50 seated; also 150 chairs / 200 without furniture."),
            "capacity_50_standing": cell_unknown("No standing figure published — confirm a 50-person standing reception in 270 m² (fiche technique surface)."),
            "capacity_basis": cell_supported("Le nombre maximum de personnes admises dans la salle des Assemblées est de 200 sans mobilier, 150 avec des chaises et 100 avec tables et chaises.", CAP_PL, SU9, "capacity_comfortable refers to the published seated-with-tables figure (100)."),
            "minimum_spend_or_numbers": cell_supported("* Prévoir au minimum 1h avant et après la manifestation", CAP_TAR, SU9, "Minimum 1h prep before and after; no minimum spend published."),
            "published_rates_chf": cell_supported("CHF 92", CAP_TAR, SU9, "2024 sheet: 9h00-19h00 CHF 92/h, 19h00-24h00 CHF 102/h, 0h00-05h00 CHF 112/h, prep/cleanup CHF 51/h, Lun-dim; dated 12.01.2024 — confirm current rates."),
            "package_rates": cell_unknown("No packages published."),
            "what_is_included": cell_conditional("BAR Tiroirs frigo, 2 machines à café", CAP_FIT, SU9, "Fiche lists bar equipment, sound/lighting inventory, stage power and a goods lift; room-by-room inclusions not itemised."),
            "deposit_cancellation_terms": cell_supported("jusqu'à 2 mois avant la manifestation : 50 %", CAP_REG, SU9, "Règlement LC 21 371: deposit fixed at contract, lodged with the Caisse municipale by the day before, returned within 10 days after handover; tenant cancellation retains 50% up to 2 months before the event and the full amount thereafter (reading to confirm); application 6 months to 30 days ahead; permits 1 week ahead."),
            "av_screen": cell_unknown("No screen/projector statement in the page or fiche — confirm AV inventory for the Assemblées room."),
            "pa_microphones": cell_supported("3 micros chant et parole Shure SM58", CAP_FIT, SU9, "Fiche sound inventory: Shure SM58/SM57 microphones, Nexo PS 15/PS 10 speakers, Yamaha/LOTO mixers (house system; per-room availability to confirm)."),
            "recording_streaming": cell_unknown("No recording/streaming statement published."),
            "wifi": cell_unknown("No Wi-Fi statement published."),
            "power": cell_supported("1 prise scène 63A 400V", CAP_FIT, SU9, "Fiche lists 1 power block and a 63A 400V stage socket; general room power not itemised."),
            "catering_in_house": cell_supported("la cuisine située au sous-sol peuvent être louées auprès de la Gérance Immobilière", CAP_PL, SU9),
            "catering_approved_list": cell_unknown("No approved list published."),
            "external_catering_allowed": cell_unknown("No external-catering rule published."),
            "bar_beer_rules_licence": cell_unknown("Bar equipment listed in the fiche; no alcohol licence basis published — event-licence question."),
            "hire_window": cell_supported("9h00 - 19h00", CAP_TAR, SU9, "Tranches 9-19/19-24/0-5 Lun-dim published; 09:00-21:00 covered by the first two tranches; prep/strike minimum 1h each side."),
            "transit": cell_unknown("Not published on the captured pages."),
            "step_free_lift": cell_conditional("Partiellement accessible en fauteuil roulant", CAP_PL, SU9, "Page says partially accessible (toilets not accessible); the 2024 fiche says 'ACCÈS HANDICAPÉS Accès conforme' — conflict recorded, confirm current status."),
            "parking_loading": cell_conditional("1 monte charge", CAP_FIT, SU9, "Fiche lists a delivery goods lift; parking ('Place de parc partiellement accessible en fauteuil roulant') partially accessible per the page."),
            "verification_questions_posed": cell_supported("Renseignements et location", CAP_PL, SU9, "7 verification questions recorded in this record."),
            "questions_confirmed_in_public_text": cell_conditional("Les tarifs et les conditions de location sont téléchargeables ci-dessous au format pdf.", CAP_PL, SU9, "Confirmed in public text: capacities, address, contact, rental route, 2024 rates, house sound inventory and cancellation/deposit rules. Not confirmed: current rates, AV/Wi-Fi, accessibility status and transit."),
        },
    },
})

# ---------------------------------------------------------------- 10. Warwick Geneva — Mont-Blanc
SU10 = "https://www.warwickhotels.com/warwick-geneva/meetings-and-events/meetings/mont-blanc-room"
CAP_W = "captures/venues/warwick-mont-blanc/page.txt"
CAP_WI = "captures/venues/warwick-meetings-index/page.txt"
REC.append({
    "name": "Warwick Geneva — Mont-Blanc meeting room",
    "city_slug": "geneva-ch",
    "address": "14 Rue de Lausanne, 1201 Geneva, Switzerland",
    "capacity_comfortable": 105,
    "capacity_basis": "seated",
    "screen_status": "unknown",
    "wifi_status": "confirmed",
    "catering_policy": "in_house_available",
    "recording_suitability": "unknown",
    "estimated_cost_usd": None,
    "cost_basis": "unknown",
    "booking_url": "https://www.warwickhotels.com/warwick-geneva/meetings-and-events/meetings",
    "cost_local_amount": None,
    "cost_local_currency": None,
    "hourly_rate_usd": None,
    "estimated_hours": None,
    "rate_estimate_note": None,
    "hourly_rate_local": None,
    "rate_currency": None,
    "cost_rate_unit": "unknown",
    "opening_hours": None,
    "closing_time": None,
    "max_booking_hours": None,
    "event_window_status": "unknown",
    "event_window_evidence": None,
    "latitude": 46.2107671,
    "longitude": 6.1443377,
    "needs_human_verify": True,
    "source_url": SU10,
    "source_title": "Mont-Blanc Meeting Room | Warwick Geneva (official warwickhotels.com room page, fetched 2026-12-12); meetings index (fetched 2026-12-12)",
    "accessed_on": ACC,
    "verification_questions": [
        "Cost: no rates published — the page routes booking to 'Request for proposal' and the Group Sales department (sales.geneva@warwickhotels.com, +41 22 716 82 92); request a written quote for a 50-person, 12-hour 2027 booking and confirm the USD 5,000 soft budget fit.",
        "Room assignment: Mont-Blanc (theatre 105) is the largest conference space; the meetings index lists Jura, Gobelin, Rigi, Cervin, Cornavin, Mont-Rose, Dent-Blanche and combinations but the captured pages publish no per-room capacity chart for the smaller rooms — confirm which room fits 50 seated and its capacity.",
        "AV: 'modern audiovisual equipment' is a general claim — confirm screen/projector, PA/microphones, recording and power for the hired room.",
        "Hire window: no hours published — confirm earliest access/latest vacate and Saturday/evening terms for a 09:00–21:00 window.",
        "Catering and alcohol: 'Catering & Event Services' is listed as an amenity — confirm in-house rules, external caterers, and the event-licence route for alcohol (licence question, never assumed; tax-office position not stated in any capture).",
        "Deposit/cancellation terms: not published — confirm with the group sales team.",
        "Access: step-free access/lift, parking and transit are not published on the captured pages — confirm.",
    ],
    "verification_question_kinds": [
        "cost_unknown", "room_assignment", "screen", "event_window",
        "booking_terms", "accessibility", "location",
    ],
    "evidence": {
        "observed_facts": (
            "Official Warwick Geneva Mont-Blanc room page (warwickhotels.com, fetched 2026-12-12): 'The Mont-Blanc meeting room is the largest conference space at Warwick Geneva and is ideal for conferences, corporate presentations, and business seminars in Geneva. With modern audiovisual equipment and flexible seating layouts...'; 'Total Area 143.00 m2 / 1539.00 ft2'; 'Max Capacity 105 Max Capacity'; capacity chart: Cocktail 100, Banquet 80, Theatre 105, U-Shape 40, Classroom 72, Boardroom 48; dimensions 11 m x 13 m, ceiling 3 m; 'Event Room's Amenities: Free Wi-Fi, Catering & Event Services, Bottle of Water'; booking paths 'Request for proposal' / 'View floorplan'. Meetings index (fetched 2026-12-12): rooms Mont-Blanc, Jura, Mont-Blanc+Jura, Gobelin, Rigi, Cervin, Rigi+Cervin, Cornavin, Foyer Mezzanine, Mont-Rose, Dent-Blanche, Mont-Rose+Dent-Blanche with descriptions; a 'Capacity Chart' block prints only numbers 7897/7883/7897/7901/7897/7905 (unit and row alignment not stated on the captured text — logged, not interpreted); 'Group Sales Department ... +41 22 716 82 92 ... sales.geneva@warwickhotels.com'; hotel '14 Rue de Lausanne, 1201 Geneva, Switzerland ... +41 (0) 22 716 8000 ... info.geneva@warwickhotels.com'."),
        "inference": (
            "Warwick Geneva's Mont-Blanc room (theatre 105, the only room with a published capacity chart on the captured pages) covers 50 seated; Free Wi-Fi is confirmed as a room amenity; smaller rooms likely fit 50 but publish no capacities, and all commercial terms are quote-only."),
        "geo": "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=Rue%20de%20Lausanne%2014%2C%201201%20Gen%C3%A8ve%2C%20Switzerland",
        "geo_tier": "address (Nominatim feature 'Hôtel Warwick, 14, Rue de Lausanne, Pâquis, Genève, 1201', hotel; capture captures/geo/warwick-geneva-nominatim.json)",
        "transit": "Unknown from the captured pages — the 'Cornavin' text on the meetings index is a meeting-room name, not a transit line.",
        "decision_checks": {
            "catering": {"status": "conditional", "detail": "'Catering & Event Services' listed as a room amenity; no menus, rules or approved list published.", "capture": CAP_W, "question": "Confirm in-house catering rules and external caterers."},
            "food_delivery": {"status": "unknown", "detail": "No delivery rule published.", "question": "May catering be delivered by an external provider?"},
            "alcohol": {"status": "unknown", "detail": "No alcohol permission or licence basis published (the hotel operates Téséo Bar per the site nav — a hotel bar is never a yes for a rented room); route sales.geneva@warwickhotels.com; the address's tax-office position is not stated in any capture — verify, never a desk assignment.", "question": "Confirm the event-licence route for alcohol service."},
        },
        "lead_provenance": "GENEVA 2026-q4 venue pack lead (approved earlier Geneva research; re-fetched 2026-12-12).",
        "contact_route": "sales.geneva@warwickhotels.com / +41 22 716 82 92 (Group Sales); hotel +41 (0) 22 716 8000 / info.geneva@warwickhotels.com; 'Request for proposal' form.",
        "open_status": {"status": "open", "evidence": "Live hotel meetings pages with booking paths; © Warwick Hotels & Resorts.", "capture": CAP_W},
        "photos": "0 <img> candidates on the captured room page (images are JS/CSS-rendered) — no usable photo from the operator capture; disposition recorded per venue.",
        "field_coverage": {
            "name": cell_supported("Mont-Blanc Meeting Room | Warwick Geneva", CAP_W, SU10),
            "address": cell_supported("14 Rue de Lausanne, 1201 Geneva, Switzerland", CAP_W, SU10),
            "neighbourhood": cell_supported("Pâquis", "captures/geo/warwick-geneva-nominatim.json", SU10, "District from Nominatim (tier 3)."),
            "coordinates": cell_supported("Hôtel Warwick, 14, Rue de Lausanne, Pâquis, Genève, 1201", "captures/geo/warwick-geneva-nominatim.json", SU10, "Nominatim geocode of the operator-printed address; lat 46.2107671 lon 6.1443377 (hotel)."),
            "website": cell_supported("Mont-Blanc Meeting Room | Warwick Geneva", CAP_W, SU10),
            "phone_contact_route": cell_supported("+41 22 716 82 92 sales.geneva@warwickhotels.com", CAP_WI, SU10),
            "open_closed_status": cell_supported("Request for proposal", CAP_W, SU10, "Live booking paths; hotel operating."),
            "rooms_available": cell_supported("The Rigi meeting room with its natural daylight and flexible layouts is well suited for board meetings, training sessions, and small corporate events.", CAP_WI, SU10, "12 rooms/combinations listed on the index (Mont-Blanc, Jura, Gobelin, Rigi, Cervin, Cornavin, Foyer Mezzanine, Mont-Rose, Dent-Blanche + combinations)."),
            "capacity_50_seated": cell_supported("Theatre 105", CAP_W, SU10, "Mont-Blanc theatre 105 covers 50 seated (cocktail 100, banquet 80, classroom 72, boardroom 48, U 40); smaller rooms unpublished."),
            "capacity_50_standing": cell_supported("Cocktail 100", CAP_W, SU10, "Mont-Blanc cocktail 100 covers 50 standing."),
            "capacity_basis": cell_supported("105 Max Capacity", CAP_W, SU10, "capacity_comfortable refers to the published theatre-style (seated) maximum of Mont-Blanc (capacity chart: Theatre 105)."),
            "minimum_spend_or_numbers": cell_unknown("No minimum spend published."),
            "published_rates_chf": cell_unknown("No rates published — quote-only."),
            "package_rates": cell_unknown("No packages published."),
            "what_is_included": cell_supported("Free Wi-Fi Catering & Event Services Bottle of Water", CAP_W, SU10, "Amenity list for the room."),
            "deposit_cancellation_terms": cell_unknown("Not published."),
            "av_screen": cell_conditional("modern audiovisual equipment and flexible seating layouts", CAP_W, SU10, "General AV claim — no inventory; screen_status kept unknown pending per-room confirmation."),
            "pa_microphones": cell_unknown("Not published per room."),
            "recording_streaming": cell_unknown("Not published."),
            "wifi": cell_supported("Free Wi-Fi", CAP_W, SU10),
            "power": cell_unknown("Not published."),
            "catering_in_house": cell_supported("Catering & Event Services", CAP_W, SU10),
            "catering_approved_list": cell_unknown("Not published."),
            "external_catering_allowed": cell_unknown("Not published."),
            "bar_beer_rules_licence": cell_unknown("Not published — event-licence question."),
            "hire_window": cell_unknown("Not published."),
            "transit": cell_unknown("Not published on the captured pages."),
            "step_free_lift": cell_unknown("Not published."),
            "parking_loading": cell_unknown("Not published."),
            "verification_questions_posed": cell_supported("Request for proposal", CAP_W, SU10, "7 verification questions recorded in this record."),
            "questions_confirmed_in_public_text": cell_conditional("Request for proposal", CAP_W, SU10, "Confirmed in public text: Mont-Blanc capacity chart, address, contact and Wi-Fi/catering amenities. Not confirmed: rates, window, AV inventory, alcohol and access rules."),
        },
    },
})

# ---------------------------------------------------------------- 11. Hotel N'vY
SU11 = "https://www.hotelnvygeneva.com/en/meeting-rooms.html"
CAP_N = "captures/venues/hotel-nvy-meetings/page.txt"
REC.append({
    "name": "Hotel N'vY Geneva — Nolita / Sausalito meeting rooms",
    "city_slug": "geneva-ch",
    "address": "Rue de Richemont 18, 1202 Geneva, Switzerland",
    "capacity_comfortable": 50,
    "capacity_basis": "seated",
    "screen_status": "confirmed",
    "wifi_status": "confirmed",
    "catering_policy": "in_house_available",
    "recording_suitability": "unknown",
    "estimated_cost_usd": 6902.18,
    "cost_basis": "published_rate",
    "booking_url": SU11,
    "cost_local_amount": 5950.0,
    "cost_local_currency": "CHF",
    "hourly_rate_usd": None,
    "estimated_hours": None,
    "rate_estimate_note": (
        "Official Hotel N'vY seminars page (hotelnvygeneva.com, fetched 2026-12-12) publishes a 'Day Package' at "
        "'CHF 119.- per person per day' 'For groups of 10 or more' covering 8:30 am to 6:00 pm, with room rental, air "
        "conditioning, mineral water, two coffee breaks, lunch, and technical equipment (screen, projector, 2 flip "
        "charts, notepads, microphone, Wi-Fi). A Half-Day Package at 'CHF 109.- per person' covers 8 am-12 pm or "
        "12 pm-6 pm. For 50 guests: 50 x CHF 119 = CHF 5,950 per day. Room-only rates are not published. " + FX_NOTE +
        ": 5,950 x 1.159862 = 6,902.18 USD. NOTE: the q4-2026 pack recorded Nolita at 70 m² / up to 50 from the "
        "2026-08-13 capture; the current capture prints 65 m² / up to 50 — the December figure is used."),
    "hourly_rate_local": None,
    "rate_currency": None,
    "cost_rate_unit": "day",
    "opening_hours": "8:30-18:00 (Day Package window per official page)",
    "closing_time": "18:00",
    "max_booking_hours": 9.5,
    "event_window_status": "allows_to_6",
    "event_window_evidence": {
        "url": SU11,
        "title": "Seminars and banquets in Geneva | Hotel N'vY (official page, fetched 2026-12-12)",
        "accessed_on": ACC,
        "claim": "The published Day Package window is 8:30 am to 6:00 pm, covering 09:00-17:00 and 09:00-18:00 (allows_to_6); a 09:00-21:00 12-hour event exceeds the published 18:00 close — confirm extension.",
    },
    "latitude": 46.2153976,
    "longitude": 6.1486124,
    "needs_human_verify": True,
    "source_url": SU11,
    "source_title": "Seminars and banquets in Geneva | Hotel N'vY (official hotelnvygeneva.com, fetched 2026-12-12)",
    "accessed_on": ACC,
    "verification_questions": [
        "Hire window: the published Day Package runs 8:30 am to 6:00 pm (9.5 hours) — a 12-hour 09:00–21:00 event exceeds it; confirm evening access and earliest access/latest vacate.",
        "Cost: the Day Package is CHF 119 per person per day (CHF 5,950 for 50, lunch and AV included); confirm room-only rates, catering minimums and deposit/cancellation terms.",
        "Room assignment: Nolita (theatre 50) is an exact 50-person seated match; Sausalito (theatre 100, cabaret 50) is divisible per the q4-era reading — confirm which room is available for a community event in 2027.",
        "Recording: no recording/streaming policy published — confirm self-run recording.",
        "Catering and alcohol: the hotel has a restaurant and a bar ('The Hotel N'vY also features a restaurant and a bar.') — a hotel bar is never a yes for a rented room; confirm the event-licence route with the banquet coordinator (aldietrich@manotel.com, +41 22 544 66 71); the address's tax-office position is not stated in any capture — verify.",
        "AV beyond the package list: confirm PA/microphone count, power and Wi-Fi coverage details for the hired room.",
        "Access: transit (the current capture prints no station line), step-free access/lift and parking/loading are not published — confirm.",
    ],
    "verification_question_kinds": [
        "event_window", "final_quote", "room_assignment", "other_material",
        "booking_terms", "accessibility", "location",
    ],
    "evidence": {
        "observed_facts": (
            "Official Hotel N'vY page (hotelnvygeneva.com/en/meeting-rooms.html, fetched 2026-12-12): 'Nolita lounge ... Area: 65 m² Guests: Up to 50 ... Located on the ground floor' with 'Cocktail Reception 50 guests / Theater-style seating 50 guests / Cabaret-style seating 20 guests / Block seating 20 guests'; 'Sausalito lounge ... Area: 135 m² Guests: up to 120' (cocktail 120, theatre 100, cabaret 50, U 30, block 36); 'The Jade Hotel terrace ... up to 30 (available for cocktail receptions only)' at the Hotel Jade 'just a few steps from the Hotel N'vY'. Packages: 'Half-Day Package CHF 109.- per person ... For groups of 10 or more ... 8 am to 12 pm or 12 pm to 6 pm'; 'Day Package CHF 119.- per person per day ... 8:30 am to 6:00 pm' both including 'Room rental, Air conditioning, Natural light, Mineral water', coffee breaks, lunch ('A three-course meal, a buffet (for groups of 20 or more), or a gourmet standing lunch served in the conference room') and 'Technical equipment: Screen, Projector, 2 flip charts, Notepads and pens, Microphone, Wi-Fi'. 'The Hotel N'vY also features a restaurant and a bar.' Banquet coordinator: 'Anne-Laure Dietrich ... Phone +41 22 544 66 71 ... Email aldietrich@manotel.com'. Hotel: 'Rue de Richemont 18 ... 1202 Geneva - Switzerland T: +41 (0)22 544 66 66 ... M: nvy@manotel.com'; part of the Manotel Hotel Group (six 3-4 star boutique hotels)."),
        "inference": (
            "Hotel N'vY's Nolita room (theatre 50) is an exact 50-person seated match with published per-person day packages including AV and Wi-Fi; room-only rates, the 12-hour window, recording policy and alcohol licensing remain verification questions."),
        "geo": "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=Rue%20de%20Richemont%2018%2C%201202%20Gen%C3%A8ve%2C%20Switzerland",
        "geo_tier": "address (Nominatim feature '18, Rue de Richemont, Pâquis, Genève, 1202', house; capture captures/geo/hotel-nvy-nominatim.json)",
        "transit": "Unknown from the current capture — no station/tram line is printed on the captured page (the q4-era August capture stated Cornavin proximity; not re-confirmed here), so a verification question covers transit.",
        "decision_checks": {
            "catering": {"status": "supported", "detail": "In-house restaurant and bar; packages include lunch ('A three-course meal, a buffet (for groups of 20 or more), or a gourmet standing lunch served in the conference room').", "capture": CAP_N, "question": "Confirm whether external caterers are allowed and the approved-list position."},
            "food_delivery": {"status": "unknown", "detail": "No delivery rule published.", "question": "May catering be delivered by an external provider?"},
            "alcohol": {"status": "unknown", "detail": "The hotel features a bar (N'vY Bar per the site nav) — a hotel bar is never a yes for a rented room; route aldietrich@manotel.com (+41 22 544 66 71); the address's tax-office position is not stated in any capture — verify, never a desk assignment.", "capture": CAP_N, "question": "Confirm the event-licence route for alcohol service."},
        },
        "lead_provenance": "GENEVA 2026-q4 venue pack lead (approved earlier Geneva research; re-fetched 2026-12-12).",
        "contact_route": "T +41 (0)22 544 66 66 / nvy@manotel.com; banquets Anne-Laure Dietrich +41 22 544 66 71 / aldietrich@manotel.com; 'Book an Event' paths.",
        "open_status": {"status": "open", "evidence": "Operating Manotel-group hotel; live seminars page with package pricing.", "capture": CAP_N},
        "photos": "6 candidate image URLs listed from the operator page; 4 downloaded under captures/photos/hotel-nvy/.",
        "field_coverage": {
            "name": cell_supported("Seminars and banquets in Geneva | Hotel N'vY", CAP_N, SU11),
            "address": cell_supported("Rue de Richemont 18 1202 Geneva - Switzerland", CAP_N, SU11),
            "neighbourhood": cell_supported("Pâquis", "captures/geo/hotel-nvy-nominatim.json", SU11, "District from Nominatim (tier 3)."),
            "coordinates": cell_supported("18, Rue de Richemont, Pâquis, Genève, 1202", "captures/geo/hotel-nvy-nominatim.json", SU11, "Nominatim geocode of the operator-printed address; lat 46.2153976 lon 6.1486124 (house)."),
            "website": cell_supported("Seminars and banquets in Geneva | Hotel N'vY", CAP_N, SU11),
            "phone_contact_route": cell_supported("T: +41 (0)22 544 66 66 M: nvy@manotel.com", CAP_N, SU11),
            "open_closed_status": cell_supported("Book an Event", CAP_N, SU11, "Live booking paths."),
            "rooms_available": cell_supported("Nolita lounge", CAP_N, SU11, "Nolita, Sausalito and the Jade Hotel terrace (cocktail only, 30) per the captured page."),
            "capacity_50_seated": cell_supported("Theater-style seating 50 guests", CAP_N, SU11, "Nolita theatre 50 — exact 50-person seated match; Sausalito theatre 100 / cabaret 50."),
            "capacity_50_standing": cell_supported("Cocktail Reception 50 guests", CAP_N, SU11, "Nolita cocktail 50 covers 50 standing."),
            "capacity_basis": cell_supported("Area: 65 m² Guests: Up to 50", CAP_N, SU11, "capacity_comfortable refers to the published theatre-style (seated) figure of Nolita."),
            "minimum_spend_or_numbers": cell_supported("For groups of 10 or more", CAP_N, SU11, "Package minimum 10 guests; no minimum spend published."),
            "published_rates_chf": cell_supported("CHF 119.- per person per day", CAP_N, SU11, "Day package per person; half-day CHF 109; room-only rates unpublished."),
            "package_rates": cell_supported("Half-Day Package CHF 109.- per person", CAP_N, SU11),
            "what_is_included": cell_supported("Room rental Air conditioning Natural light Mineral water", CAP_N, SU11, "Packages include room rental, AC, coffee breaks, lunch and technical equipment (screen, projector, flip charts, microphone, Wi-Fi)."),
            "deposit_cancellation_terms": cell_unknown("Not published."),
            "av_screen": cell_supported("Screen Projector", CAP_N, SU11, "Package technical-equipment list."),
            "pa_microphones": cell_supported("Microphone", CAP_N, SU11, "Package technical-equipment list; microphone count not published."),
            "recording_streaming": cell_unknown("Not published."),
            "wifi": cell_supported("Wi-Fi", CAP_N, SU11, "Package technical-equipment list."),
            "power": cell_unknown("Not published beyond the equipment list."),
            "catering_in_house": cell_supported("The Hotel N'vY also features a restaurant and a bar.", CAP_N, SU11),
            "catering_approved_list": cell_unknown("Not published."),
            "external_catering_allowed": cell_unknown("Not published."),
            "bar_beer_rules_licence": cell_unknown("Hotel bar exists — event-licence question, never a yes."),
            "hire_window": cell_supported("8:30 am to 6:00 pm", CAP_N, SU11, "Day Package window 9.5 hours; 09:00-21:00 exceeds it."),
            "transit": cell_unknown("Not published on the current capture."),
            "step_free_lift": cell_unknown("Not published."),
            "parking_loading": cell_unknown("Not published."),
            "verification_questions_posed": cell_supported("BOOK AN EVENT", CAP_N, SU11, "7 verification questions recorded in this record."),
            "questions_confirmed_in_public_text": cell_conditional("Book an Event", CAP_N, SU11, "Confirmed in public text: capacities, packages, AV/Wi-Fi inclusions and contact. Not confirmed: room-only rates, window extension, recording, alcohol and access."),
        },
    },
})

# ---------------------------------------------------------------- 12. Decentral House
SU12 = "https://www.decentral.house/events"
CAP_D = "captures/venues/decentral-house-events/page.txt"
CAP_DC = "captures/venues/decentral-house-contact/page.txt"
REC.append({
    "name": "Decentral House — Main Hall (Lancy-Pont-Rouge)",
    "city_slug": "geneva-ch",
    "address": "Lancy-Pont-Rouge, Geneva (street address not published on the captured pages)",
    "capacity_comfortable": 120,
    "capacity_basis": "seated",
    "screen_status": "confirmed",
    "wifi_status": "confirmed",
    "catering_policy": "in_house_available",
    "recording_suitability": "confirmed_good",
    "estimated_cost_usd": None,
    "cost_basis": "unknown",
    "booking_url": SU12,
    "cost_local_amount": None,
    "cost_local_currency": None,
    "hourly_rate_usd": None,
    "estimated_hours": None,
    "rate_estimate_note": None,
    "hourly_rate_local": None,
    "rate_currency": None,
    "cost_rate_unit": "unknown",
    "opening_hours": None,
    "closing_time": None,
    "max_booking_hours": None,
    "event_window_status": "unknown",
    "event_window_evidence": None,
    "latitude": 46.1869666,
    "longitude": 6.1251674,
    "needs_human_verify": True,
    "source_url": SU12,
    "source_title": "Event Space & Venue Rental in Geneva | Decentral House (official decentral.house/events, fetched 2026-12-12); contact page (fetched 2026-12-12)",
    "accessed_on": ACC,
    "verification_questions": [
        "Address: the official pages confirm 'Lancy-Pont-Rouge' but publish no street address — confirm the exact address and loading/parking arrangements (the Nominatim geocode resolves the Lancy-Pont-Rouge tram-stop area at locality level).",
        "Cost: no rates published — 'members receive priority booking access and preferential rates'; the FAQ says the events team responds 'within the hour with availability, pricing, and a walk-through option' — request a written quote for a 50-person, 12-hour 2027 booking and confirm the USD 5,000 soft budget fit.",
        "Room assignment: the Main Hall seats 120 theatre; 'Smaller rooms range from 12 to 60' but the 60-person room is unnamed — confirm which room fits 50 seated and its capacity.",
        "Hire window: no hours published — confirm earliest access/latest vacate and Saturday/evening terms for a 09:00–21:00 window.",
        "Catering and alcohol: 'catering, and bar service are available as add-ons' — confirm in-house rules, the approved list, external caterers, and the event-licence route for alcohol (licence question, never assumed; tax-office position not stated in any capture).",
        "Recording: the in-house production team 'handles live streaming, multi-camera recording, and broadcast-grade output' (confirmed_good) — confirm self-run recording is permitted and what the add-on includes.",
        "Access: step-free access/lift and transit are not published — confirm (Lancy-Pont-Rouge tram stop per the geocode; not stated on the page).",
    ],
    "verification_question_kinds": [
        "location", "cost_unknown", "room_assignment", "event_window",
        "booking_terms", "other_material", "accessibility",
    ],
    "evidence": {
        "observed_facts": (
            "Official Decentral House events page (decentral.house/events, fetched 2026-12-12): 'Host your event where Geneva's Web3 ecosystem already gathers. Summits, workshops and launches in modular space in Lancy-Pont-Rouge'; 'Main Hall — Up to 120 Guests: Our flagship event space seats up to 120 guests in theatre configuration. Equipped with 4K projection, surround sound, live-streaming infrastructure, and modular seating for any format.'; 'Boardroom — 12 Seats'; FAQ: 'Every booking includes high-bandwidth Wi-Fi, climate control, modular furniture, and standard AV (projector, screens, microphones). Premium production support, catering, and bar service are available as add-ons.'; 'The Main Hall seats up to 120 guests in theatre configuration. Smaller rooms range from 12 to 60 — and connected spaces can be combined'; 'Our in-house production team handles live streaming, multi-camera recording, and broadcast-grade output.'; 'Send us a message via the booking form or email and our events team will respond within the hour with availability, pricing, and a walk-through option. Members get priority access to dates.'; 'For private rooms and boardrooms, 1–2 weeks is usually enough. For the Main Hall and large evening events, we recommend 4–6 weeks.' Contact page (decentral.house/contact, fetched 2026-12-12): 'contact@decentral.house +41 (0) 78 204 02 04'. No rates, street address, hours or accessibility statements are published."),
        "inference": (
            "Decentral House is a purpose-built AI/FinTech/Web3 event venue whose Main Hall (theatre 120) covers 50 seated with confirmed Wi-Fi, standard AV and production-team recording; an unnamed 60-person smaller room may be a better fit. Pricing, address, window, catering/alcohol rules and access are verification questions."),
        "geo": "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=Lancy-Pont-Rouge%2C%20Lancy%2C%20Geneva%2C%20Switzerland",
        "geo_tier": "locality-area (no street address published; Nominatim resolved 'Lancy-Pont-Rouge, Place de Pont-Rouge, Grand-Lancy, Lancy, Genève, 1200', type 'station' — the tram-stop area, not the building; capture captures/geo/decentral-house-nominatim.json; failed lookups: none attempted beyond the locality — the street-address lookup is blocked by the unpublished address)",
        "transit": "Unknown from the captured pages — no station/tram line printed; the Nominatim geocode places the venue at the Lancy-Pont-Rouge tram-stop area (tier 3 corroboration only).",
        "decision_checks": {
            "catering": {"status": "conditional", "detail": "'Catering & Hospitality' listed; 'catering, and bar service are available as add-ons'; member preferential rates on catering; no approved list published.", "capture": CAP_D, "question": "Confirm in-house catering rules, the approved list, and external caterers."},
            "food_delivery": {"status": "unknown", "detail": "No delivery rule published.", "question": "May catering be delivered by an external provider?"},
            "alcohol": {"status": "unknown", "detail": "'bar service ... available as add-ons' — a bar service is not an event licence; route contact@decentral.house (+41 78 204 02 04); the address's tax-office position is not stated in any capture — verify, never a desk assignment.", "capture": CAP_D, "question": "Confirm the event-licence route for alcohol service."},
        },
        "lead_provenance": "GENEVA 2026-q4 venue pack lead (approved earlier Geneva research; re-fetched 2026-12-12).",
        "contact_route": "contact@decentral.house / +41 (0) 78 204 02 04; booking form on the events page ('respond within the hour').",
        "open_status": {"status": "open", "evidence": "Live events and contact pages with booking paths; © Decentral House.", "capture": CAP_D},
        "photos": "1 candidate image URL listed from the events page; 0 downloaded (download failed — reason in photo_candidates.json); disposition recorded.",
        "field_coverage": {
            "name": cell_supported("Event Space & Venue Rental in Geneva | Decentral House", CAP_D, SU12),
            "address": cell_supported("Summits, workshops and launches in modular space in Lancy-Pont-Rouge", CAP_D, SU12, "Locality only; street address unpublished."),
            "neighbourhood": cell_supported("Lancy-Pont-Rouge", CAP_D, SU12),
            "coordinates": cell_supported("Lancy-Pont-Rouge, Place de Pont-Rouge, Grand-Lancy, Lancy, Genève, 1200", "captures/geo/decentral-house-nominatim.json", SU12, "No street address published; Nominatim resolves the Lancy-Pont-Rouge tram-stop area (locality tier), lat 46.1869666 lon 6.1251674."),
            "website": cell_supported("Event Space & Venue Rental in Geneva | Decentral House", CAP_D, SU12),
            "phone_contact_route": cell_supported("contact@decentral.house +41 (0) 78 204 02 04", CAP_DC, SU12),
            "open_closed_status": cell_supported("Book an Event", CAP_D, SU12, "Live booking paths."),
            "rooms_available": cell_supported("Main Hall — Up to 120 Guests Boardroom — 12 Seats", CAP_D, SU12, "Main Hall, Boardroom (12 seats) and 'smaller rooms range from 12 to 60' per the FAQ."),
            "capacity_50_seated": cell_supported("The Main Hall seats up to 120 guests in theatre configuration. Smaller rooms range from 12 to 60", CAP_D, SU12, "Main Hall theatre 120 covers 50 seated; the unnamed 60-person room may fit better."),
            "capacity_50_standing": cell_unknown("No standing figure published."),
            "capacity_basis": cell_supported("seats up to 120 guests in theatre configuration", CAP_D, SU12, "capacity_comfortable refers to the published theatre-style (seated) figure of the Main Hall."),
            "minimum_spend_or_numbers": cell_unknown("No minimum published."),
            "published_rates_chf": cell_unknown("No rates published — quote-only; members get 'preferential rates'."),
            "package_rates": cell_unknown("No packages published."),
            "what_is_included": cell_supported("Every booking includes high-bandwidth Wi-Fi, climate control, modular furniture, and standard AV (projector, screens, microphones).", CAP_D, SU12),
            "deposit_cancellation_terms": cell_unknown("Not published."),
            "av_screen": cell_supported("Equipped with 4K projection, surround sound, live-streaming infrastructure, and modular seating for any format.", CAP_D, SU12),
            "pa_microphones": cell_supported("standard AV (projector, screens, microphones)", CAP_D, SU12, "Microphones in the standard AV list; surround sound published."),
            "recording_streaming": cell_supported("Our in-house production team handles live streaming, multi-camera recording, and broadcast-grade output.", CAP_D, SU12),
            "wifi": cell_supported("high-bandwidth Wi-Fi", CAP_D, SU12),
            "power": cell_unknown("Not published (climate control is published; power/inlets are not)."),
            "catering_in_house": cell_supported("Premium production support, catering, and bar service are available as add-ons.", CAP_D, SU12),
            "catering_approved_list": cell_unknown("No approved list published."),
            "external_catering_allowed": cell_unknown("Not published."),
            "bar_beer_rules_licence": cell_unknown("Bar service available as an add-on — event-licence question, never a yes."),
            "hire_window": cell_unknown("Not published; booking lead times published (1–2 weeks private rooms, 4–6 weeks Main Hall)."),
            "transit": cell_unknown("Not published on the captured pages."),
            "step_free_lift": cell_unknown("Not published."),
            "parking_loading": cell_unknown("Not published."),
            "verification_questions_posed": cell_supported("Book an Event", CAP_D, SU12, "7 verification questions recorded in this record."),
            "questions_confirmed_in_public_text": cell_conditional("Book an Event", CAP_D, SU12, "Confirmed in public text: capacities, AV/Wi-Fi/recording inclusions and contact. Not confirmed: rates, street address, window, catering/alcohol and access."),
        },
    },
})

# ---------------------------------------------------------------- write
# Schema rule: rate_estimate_note must be null unless cost_basis is estimated_from_rate;
# published-rate cost notes move to evidence.cost_note.
for r in REC:
    if r["cost_basis"] == "published_rate" and r.get("rate_estimate_note"):
        r["evidence"]["cost_note"] = r["rate_estimate_note"]
        r["rate_estimate_note"] = None

out = os.path.join(BASE, "venues.raw.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(REC, f, indent=2, ensure_ascii=False)
print(f"wrote {out}: {len(REC)} records")
for r in REC:
    fc = r["evidence"]["field_coverage"]
    sup = sum(1 for c in fc.values() if c["status"] == "supported")
    con = sum(1 for c in fc.values() if c["status"] == "conditional")
    unk = sum(1 for c in fc.values() if c["status"] == "unknown")
    print(f"  {r['name'][:60]:60s} supported={sup} conditional={con} unknown={unk} (fields={len(fc)})")