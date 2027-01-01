#!/usr/bin/env python3
"""Build research/doha/2027/venues.raw.json — DOHA V2 venue depth (card t_ac57226c).

12 venue records from the approved DOHA R1 event pack's venue leads
(research/doha/2027/events.json, card t_ceb7d20a, verdict 1413). Schema: plan-event
validate_schema.py kind 'venue' (schema 2.4). Evidence rules: every claim carries
field/value/quote/source_url/source_title/accessed_on/capture; unverifiable facts are
unknown with a verification question; 'contact us'-only rates are recorded unpublished
with the reason. Photos: candidate image URLs listed per venue (<=6), rights basis
recorded; nothing downloaded beyond the capture pages themselves.
Run from research/doha/2027/.
"""
import json

ACC = "2026-12-12"
CITY = "doha-qa"
EVENTS_LEAD_SOURCE = "research/doha/2027/events.json (approved DOHA R1 pack, card t_ceb7d20a, verdict 1413)"

AUDIT_FIELDS = [
    "name", "address", "neighbourhood", "website", "contact_route", "open_status",
    "rooms_available", "capacity_50_seated", "capacity_50_standing", "capacity_basis",
    "min_spend_or_numbers", "published_rates", "packages_included", "deposit_terms",
    "av_screen", "pa_mics", "recording_streaming", "wifi", "power",
    "catering_in_house", "catering_external", "bar_liquor",
    "hire_window", "transit", "step_free_lift", "parking_loading",
    "coordinates", "photos",
]


def claim(field, value, quote, source_url, source_title, capture):
    return {
        "field": field, "value": value, "quote": quote,
        "source_url": source_url, "source_title": source_title,
        "accessed_on": ACC, "capture": capture,
    }


def base(name, **over):
    r = {
        "name": name, "city_slug": CITY, "address": None,
        "capacity_comfortable": 0, "capacity_basis": "unknown",
        "screen_status": "unknown", "wifi_status": "unknown",
        "catering_policy": "unknown", "recording_suitability": "unknown",
        "estimated_cost_usd": None, "cost_basis": "unknown", "booking_url": None,
        "cost_local_amount": None, "cost_local_currency": None, "cost_rate_unit": "unknown",
        "hourly_rate_usd": None, "estimated_hours": None, "rate_estimate_note": None,
        "hourly_rate_local": None, "rate_currency": None,
        "verification_question_kinds": [], "opening_hours": None, "closing_time": None,
        "max_booking_hours": None, "event_window_status": "unknown",
        "event_window_evidence": None, "latitude": None, "longitude": None,
        "source_url": None, "source_title": None, "accessed_on": ACC,
        "needs_human_verify": True, "verification_questions": [],
        "evidence": {},
    }
    r.update(over)
    return r


def finish(r, questions_kinds, questions, audit, audit_notes, evidence_extra=None):
    r["verification_question_kinds"] = questions_kinds
    r["verification_questions"] = questions
    assert len(questions_kinds) == len(questions), r["name"]
    r["evidence"]["field_audit"] = audit
    r["evidence"]["field_audit_notes"] = audit_notes
    if evidence_extra:
        r["evidence"].update(evidence_extra)
    return r


def geo_entry(url, display_name, tier, note, failed=None):
    g = {"geo": url, "geo_display_name": display_name, "geo_tier": tier, "geo_note": note}
    if failed:
        g["geo_failed_lookups"] = failed
    return g


def photo(url, page_url, capture, note=None):
    p = {"url": url, "page_url": page_url, "capture": capture,
         "rights_basis": "operator page (captured this card)"}
    if note:
        p["note"] = note
    return p


RECORDS = []

# ---------------------------------------------------------------- 1. DECC
DECC_HOME = "https://www.decc.qa/"
DECC_HOME_T = "Doha Exhibition and Convention Center (decc.qa, fetched 2026-12-12)"
MS = "https://www.decc.qa/organizers/meeting-suites/"
MS_T = "Meeting Suites - DECC (decc.qa, fetched 2026-12-12 via jina reader; live page returned HTTP 502 Sucuri timeout)"
GH = "https://www.decc.qa/getting-here/"
GH_T = "Getting Here - Doha Exhibition and Convention Center (decc.qa, fetched 2026-12-12)"
CU = "https://www.decc.qa/contact-us/"
CU_T = "Contact us - DECC (decc.qa, fetched 2026-12-12 via jina reader)"
QT = "https://www.qatartourism.com/en/business-events/venue-finder/doha-exhibition-and-convention-center"
QT_T = "Doha Exhibition and Convention Center | Qatar Tourism (qatartourism.com, fetched 2026-12-12)"

r = base(
    "Doha Exhibition and Convention Center (DECC)",
    address="West Bay, Doha, Qatar (district-level; the venue's Getting Here page places it 'in West Bay' and prints no street number)",
    capacity_comfortable=80, capacity_basis="venue_claim",
    screen_status="unknown", wifi_status="confirmed",
    catering_policy="in_house_available", recording_suitability="unknown",
    booking_url=CU,
    source_url=DECC_HOME, source_title=DECC_HOME_T,
    latitude=25.3229622, longitude=51.5307200,
)
r["evidence"]["claims"] = [
    claim("rooms_available", "Four meeting suites, 18 rooms total, up to 200 participants",
          "With four meeting suites offering a total of 18 state-of-the-art rooms, the DECC provides an ideal space for any type of meeting.",
          MS, MS_T, "captures/venues/decc/decc_meeting_suites_jina.txt"),
    claim("rooms_available", "Suite 1 & 3 published capacity chart (theatre/classroom/U-shaped/boardroom)",
          "The flexibility and variety of meeting suite configurations allow to accommodate up to 200 participants.",
          MS, MS_T, "captures/venues/decc/decc_meeting_suites_jina.txt"),
    claim("capacity_50_seated", "Room B 94 sqm: theatre 80 / classroom 60 / U-shape 40 / boardroom 48; Room C 76 sqm: theatre 60 / classroom 45; Room D 89 sqm: theatre 70 / classroom 52; Room A 76 sqm: theatre 40 / classroom 30; B+C 170 sqm: theatre 135; C+D 165 sqm: theatre 125; B+C+D 259 sqm: theatre 200",
          "| B | 94 sqm | 80 | 60 | 40 | 48 |",
          MS, MS_T, "captures/venues/decc/decc_meeting_suites_jina.txt"),
    claim("corroboration", "Qatar Tourism (official) repeats the four-suite/18-room figure",
          "The venue is managed and operated by Qatar Business Events Corporation (QBEC) - the executive arm of Qatar Tourism (QT).",
          QT, QT_T, "captures/venues/decc/decc_qatartourism.txt"),
    claim("transit", "DECC Metro station (Red Line) next to the venue; bus route 777",
          "Doha Metro DECC Metro station on the red line is next to the Doha Exhibition & Convention Center and only 23.5 minutes / nine stops from Hamad Airport Metro station.",
          GH, GH_T, "captures/venues/decc/decc_getting_here.txt"),
    claim("transit", "Bus route 777, 05:00-24:00, 20-minute frequency, QAR 5",
          "Bus route to DECC: Route 777 / Operating Hours: 05:00-24:00 / Frequency: 20 minutes / Fares: QAR 5.",
          GH, GH_T, "captures/venues/decc/decc_getting_here.txt"),
    claim("parking_loading", "2,800-space underground car park; complimentary passes for organizers; valet; 24-hour automated access",
          "DECC’s 2,800-space underground car park offers organizers, exhibitors, and visitors complimentary passes, reserved areas, valet service, and automated 24-hour access.",
          DECC_HOME, DECC_HOME_T, "captures/venues/decc/decc_home.txt"),
    claim("parking_loading", "Published visitor parking fees (QAR): first four hours QR 3/hour, then QR 5/hour, daily max QR 70",
          "First four hours: QR 3 each, every additional hour after the fourth hour: QR 5, maximum per day: QR 70, lost ticket: QR 70.",
          GH, GH_T, "captures/venues/decc/decc_getting_here.txt"),
    claim("wifi", "Venue-level IT services claim: Wi-Fi, wired LAN, telephony, printing for every event",
          "QBEC is the exclusive provider of IT at DECC, delivering Wi-Fi, wired LAN, telephony, and printing services configured and activated for every event.",
          DECC_HOME, DECC_HOME_T, "captures/venues/decc/decc_home.txt"),
    claim("power", "Wet and dry trenches deliver power, water, compressed air to every stand",
          "Wet and dry trenches deliver power, water, compressed air, and drainage to every stand, installed and energized by QBEC’s Facilities Management team ahead of build-up.",
          DECC_HOME, DECC_HOME_T, "captures/venues/decc/decc_home.txt"),
    claim("catering_in_house", "QBEC exclusive F&B provider: stand hospitality, conference catering, VIP lounges, gala dinners to 7,500 guests",
          "QBEC is the exclusive provider of Food & Beverage at DECC, from stand hospitality and conference catering to VIP lounges and gala dinners for up to 7,500 guests.",
          DECC_HOME, DECC_HOME_T, "captures/venues/decc/decc_home.txt"),
    claim("contact_route", "+974 4033 1111; info@decc.qa; enquiry form",
          "Call Us +974 4033 1111",
          CU, CU_T, "captures/venues/decc/decc_contact_jina.txt"),
    claim("neighbourhood", "West Bay",
          "Doha Exhibition & Convention Center in West Bay is easily accessible from the airport or anywhere in Qatar.",
          GH, GH_T, "captures/venues/decc/decc_getting_here.txt"),
]
finish(r,
    ["room_assignment", "availability", "event_window", "final_quote", "cost_unknown",
     "booking_terms", "screen", "wifi", "accessibility", "other_material", "capacity"],
    [
        "Confirm which meeting-suite room (single A-D or B+C/C+D/B+C+D combination) is bookable for 50 attendees seated on the 2027 date; the Suite 1 & 3 chart publishes per-room capacities but no booking calendar.",
        "Confirm 2027 availability for a 12-hour hire (e.g. 09:00-21:00); the venue prints no hire window on any captured page.",
        "Confirm whether a continuous 12-hour access window (earliest access / latest vacate) is offered; the printed 07:00-01:00 car-park operator hours are parking, not venue hire.",
        "Request a written quote for room hire plus QBEC IT/catering services; DECC publishes no room rates - the contact route is +974 4033 1111 / info@decc.qa / the enquiry form.",
        "Confirm the cost for a 50-person, 12-hour booking in QAR; no hourly/daily/half-day rate is published (recorded unpublished: contact-only pricing).",
        "Confirm deposit, cancellation and insurance terms; none are published on the captured pages.",
        "Confirm the screen/projector specification per meeting room; no AV screen spec is printed on the captured pages.",
        "Confirm Wi-Fi bandwidth and wired-LAN availability in the assigned room; the venue-level IT claim covers 'every event' but names no per-room specification.",
        "Confirm step-free access and lift access to the meeting suites; no accessibility statement is printed on the captured pages (PRM taxi booking is mentioned on Getting Here, which is transport, not the venue).",
        "Confirm the alcohol policy and licence route for an evening event; no alcohol statement is published (Qatar event-licence question).",
        "Confirm the seated capacity of the assigned room for exactly 50 attendees; the smallest single rooms are A (40 theatre), C (60 theatre, 45 classroom), D (70 theatre, 52 classroom), B (80 theatre, 60 classroom).",
    ],
    {"name": "supported", "address": "conditional", "neighbourhood": "supported",
     "website": "supported", "contact_route": "supported", "open_status": "supported",
     "rooms_available": "supported", "capacity_50_seated": "supported",
     "capacity_50_standing": "unknown", "capacity_basis": "supported",
     "min_spend_or_numbers": "unknown", "published_rates": "unknown",
     "packages_included": "conditional", "deposit_terms": "unknown",
     "av_screen": "unknown", "pa_mics": "unknown", "recording_streaming": "unknown",
     "wifi": "conditional", "power": "conditional",
     "catering_in_house": "supported", "catering_external": "conditional",
     "bar_liquor": "unknown", "hire_window": "unknown", "transit": "supported",
     "step_free_lift": "unknown", "parking_loading": "supported",
     "coordinates": "supported", "photos": "supported"},
    {"address": "District 'West Bay' printed by the venue's own Getting Here page; no street number published on any captured page; Nominatim places the centre on شارع العد الجبلي, الخليج الغربي, الدفنة, الدوحة.",
     "capacity_50_standing": "The Suite 1 & 3 chart publishes theatre/classroom/U-shaped/boardroom figures only; no standing capacity is printed.",
     "min_spend_or_numbers": "No minimum spend or minimum attendee number published; contact-only pricing.",
     "published_rates": "No hourly/daily/half-day rate published; the venue routes pricing to its team (+974 4033 1111 / info@decc.qa / enquiry form). Recorded unpublished with that reason.",
     "packages_included": "The venue lists QBEC services (IT, catering, parking, rigging, utilities, security, cleaning, registration, event management) as exclusive-provider services, not priced packages; what a room hire includes is unpublished.",
     "wifi": "Venue-level claim ('configured and activated for every event'), not a per-room specification; conditional per the Renaissance precedent; per-room bandwidth question raised.",
     "power": "Trench power claim is for exhibition stands, not meeting rooms; per-room power question raised.",
     "catering_external": "QBEC is the 'exclusive provider of Food & Beverage' - exclusivity implies in-house, but the pages never state whether external catering is allowed or refused; question raised.",
     "bar_liquor": "No alcohol statement on any captured page; Qatar event-licence route question raised.",
     "hire_window": "No hire window published; printed hours are metro (Sat-Wed 06:00-23:00, Thu 06:00-24:00, Fri 14:00-24:00) and car-park operators (07:00-01:00), neither is the venue's access window.",
     "step_free_lift": "No step-free/lift statement on any captured page.",
     "recording_streaming": "No recording/streaming statement on any captured page.",
     "deposit_terms": "No deposit, cancellation or insurance terms published on any captured page; the venue routes enquiries to its team.",
     "av_screen": "No screen/projector/LED specification on any captured page; 'state-of-the-art rooms' is general language.",
     "pa_mics": "No PA/microphone statement on any captured page."},
    {"venue_status": "open",
     "venue_status_note": "Open. decc.qa live (HTTP 200 home + Getting Here + contact pages captured 2026-12-12); events calendar shows exhibitions running Dec 2026 and dated 2027 events (Qatar Perfume & Oud Exhibition 25 Mar - 03 Apr 2027).",
     "neighbourhood": "West Bay, Doha",
     "website": DECC_HOME,
     "contact_route": "+974 4033 1111; info@decc.qa; https://www.decc.qa/contact-us/ enquiry form",
     "address_note": "No street number published on captured pages; district West Bay printed by the venue itself; Nominatim hit 'مركز الدوحة للمعارض و المؤتمرات' (Doha Exhibition and Convention Center), شارع العد الجبلي, الخليج الغربي, الدفنة, الدوحة - name match confirms the venue.",
     "capacity_note": "Published meeting-suite figures: 4 suites / 18 rooms, 'up to 200 participants' (connected B+C+D theatre). For 50 pax: Room B (theatre 80, classroom 60) and Room D (theatre 70, classroom 52) each fit 50 in both layouts; Room C fits 50 seated theatre (60) but not classroom (45); Room A (40 theatre) does not. capacity_comfortable=80 is Room B's theatre figure - the smallest single room fitting 50 with margin in both theatre and classroom.",
     "capacity_public_stated": [
         {"room": "Suite 1 & 3 chart", "capacity": "A 76 sqm 40/30/20/24; B 94 sqm 80/60/40/48; C 76 sqm 60/45/30/36; D 89 sqm 70/52/35/42; B+C 170 sqm 135/100/65/80; C+D 165 sqm 125/95/60/75; B+C+D 259 sqm 200/150/95/120 (theatre/classroom/U-shape/boardroom)",
          "capture": "captures/venues/decc/decc_meeting_suites_jina.txt",
          "locator": "'Suite 1 & 3 Capacity Chart' table rows"}],
     "commercial_note": "No rates published anywhere on captured pages; contact-only. Visitor parking fees ARE published in QAR (QR 3/h first four hours, QR 5/h after, QR 70/day max) - parking, not hire.",
     "technical_facts": {
         "screen": {"status": "unknown", "evidence": "No screen/projector/LED specification on any captured page."},
         "pa_mics": {"status": "unknown", "evidence": "No PA/microphone statement on any captured page."},
         "recording_streaming": {"status": "unknown", "evidence": "No recording/streaming statement on any captured page."},
         "wifi": {"status": "confirmed (venue-level, conditional)", "evidence": "IT services claim on home page and versatile-venues page."},
         "power": {"status": "conditional (stands only)", "evidence": "Trench power claim covers exhibition stands, not meeting rooms."}},
     "catering_alcohol_note": "In-house F&B via QBEC (exclusive provider). External catering not addressed. Alcohol not addressed - licence route question raised.",
     "access_note": "Metro: DECC station (Red Line) next to the venue, 23.5 min / nine stops from Hamad Airport; trains every 5 min, Sat-Wed 06:00-23:00, Thu 06:00-24:00, Fri 14:00-24:00. Bus 777 (05:00-24:00, 20 min, QAR 5). 20-minute drive from the airport via F Ring Road / Ras Abu Abboud Expy / Al Corniche. Underground parking 2,800 spaces, 24/7 automated, operators 07:00-01:00; drop-off/collection at the main entrance of the exhibition halls. Marshalling yard for deliveries (versatile-venues page).",
     "photo_candidates": [
         photo("https://www.decc.qa/wp-content/uploads/2025/11/meetingsuite-gallery-image1.jpg", MS, "captures/venues/decc/decc_meeting_suites_jina.txt", "meeting-suite gallery image on the operator's Meeting Suites page"),
         photo("https://www.decc.qa/wp-content/uploads/2025/11/meetingsuite-gallery-image2.jpg", MS, "captures/venues/decc/decc_meeting_suites_jina.txt", "meeting-suite gallery image"),
         photo("https://www.decc.qa/wp-content/uploads/2025/11/meetingsuite-gallery-image3.jpg", MS, "captures/venues/decc/decc_meeting_suites_jina.txt", "meeting-suite gallery image"),
         photo("https://www.decc.qa/wp-content/uploads/2025/11/meetingsuite-gallery-image4.jpg", MS, "captures/venues/decc/decc_meeting_suites_jina.txt", "meeting-suite gallery image"),
         photo("https://www.decc.qa/wp-content/uploads/2026/10/Exhibition-Halls-1024x575.jpg", MS, "captures/venues/decc/decc_meeting_suites_jina.txt", "Exhibition Halls image on the Meeting Suites page"),
         photo("https://www.decc.qa/wp-content/uploads/2025/11/Rectangle-3-1.jpg", MS, "captures/venues/decc/decc_meeting_suites_jina.txt", "VVIP & Majlis image on the Meeting Suites page"),
     ],
     "photo_note": "Six candidate images from the operator's Meeting Suites page (captured via jina reader because the live page returned HTTP 502 at access time). No image URL invented from a filename pattern; nothing downloaded beyond the capture pages.",
     "rights_basis": "operator page (decc.qa), captured this card via jina reader / curl",
     "observed_facts": "DECC is operated by Qatar Business Events Corporation (QBEC), the executive arm of Qatar Tourism (established Nov 2018). Meeting suites: 4 suites / 18 rooms with a published per-room capacity chart. Venue-level services (IT, F&B, parking, rigging, utilities, security, cleaning, registration, event management) are all described as QBEC exclusive provision. Transit and parking are published in detail by the venue itself.",
     "inference": "For a 50-person, 12-hour CoE event, Room B (theatre 80 / classroom 60) or Room D (theatre 70 / classroom 52) are the published single rooms that fit 50 seated in both layouts; the suite-wide 'up to 200 participants' figure only applies to connected configurations. Pricing, deposit, AV screen spec, hire window, alcohol and external catering are all unpublished and carry verification questions.",
     "decision_checks": "Reviewer: re-fetch https://www.decc.qa/organizers/meeting-suites/ (was 502 at access; jina capture used) and confirm the capacity chart rows; confirm capacity_comfortable=80 basis (Room B theatre) for the 50-pax case; confirm no rate is published anywhere.",
     "candidate_source": {"lead_venue": "Doha Exhibition and Convention Center (DECC), Doha",
                          "lead_event": "doha-ev-wsq-2027 (Web Summit Qatar 2027)",
                          "source": EVENTS_LEAD_SOURCE},
     **geo_entry("https://nominatim.openstreetmap.org/search?format=json&limit=3&q=Doha%20Exhibition%20and%20Convention%20Centre",
                 "مركز الدوحة للمعارض و المؤتمرات, مركز الدوحة للمعارض و المؤتمرات, شارع العد الجبلي, الخليج الغربي, الدفنة, الدوحة, قطر",
                 "building-tier (amenity=exhibition_centre relation)",
                 "Arabic name translates to 'Doha Exhibition and Convention Center'; district الخليج الغربي (West Bay) / الدفنة matches the operator's own 'in West Bay' statement.",
                 failed=["nominatim_decc.json (query 'Doha Exhibition and Convention Center, Doha, Qatar') returned empty"])
    })
RECORDS.append(r)

# ---------------------------------------------------------------- 2. QNCC
QNCC_HOME = "https://www.qncc.qa/"
QNCC_HOME_T = "Qatar National Convention Centre (qncc.qa, fetched 2026-12-12)"
MR = "https://www.qncc.qa/meetingrooms"
MR_T = "Meeting Rooms & Conference Venues in Doha | QNCC (qncc.qa, fetched 2026-12-12)"
TV = "https://www.qncc.qa/the-venue"
TV_T = "Event Venues at Qatar National Convention Centre (QNCC) (qncc.qa, fetched 2026-12-12)"
CH = "https://www.qncc.qa/conferencehall"
CH_T = "Conference Halls in Doha | Qatar National Convention Centre (qncc.qa, fetched 2026-12-12)"
CAT = "https://www.qncc.qa/catering"
CAT_T = "QNCC Catering Services - Events & Catering In Qatar (qncc.qa, fetched 2026-12-12)"
CT = "https://www.qncc.qa/contact-us"
CT_T = "Contact - Qatar National Convention Centre (QNCC) (qncc.qa, fetched 2026-12-12)"

r = base(
    "Qatar National Convention Centre (QNCC)",
    address="P.O. Box 34195 Education City, Ar-Rayyan, Doha, Qatar (JSON-LD streetAddress: Al Luqta Street, Ar Rayyan)",
    capacity_comfortable=150, capacity_basis="venue_claim",
    screen_status="confirmed", wifi_status="unknown",
    catering_policy="in_house_available", recording_suitability="unknown",
    booking_url=CT,
    source_url=QNCC_HOME, source_title=QNCC_HOME_T,
    latitude=25.3219530, longitude=51.4374803,
)
r["evidence"]["claims"] = [
    claim("rooms_available", "52 meeting rooms (20-150 seats each) + 4 connected-room sets up to 260 delegates; 2 multi-purpose halls; Conference Hall 3,800/4,000; 2,300-seat lyric theatre; 3 tiered auditoria (295/407/474); 6 VIP lounges; 7 hospitality suites",
          "52 meeting rooms ranging from 20 to 150 seats capacity",
          TV, TV_T, "captures/venues/qncc/qncc_the_venue.txt"),
    claim("rooms_available", "Connected-room mechanics",
          "Our 52 spacious, deluxe meeting rooms come in a variety of sizes and there are four connected rooms that can accommodate up to 260 delegates.",
          MR, MR_T, "captures/venues/qncc/qncc_meetingrooms.txt"),
    claim("capacity_50_seated", "Meeting rooms seat 20-150; a 50-person seated event fits within the published range",
          "52 meeting rooms ranging from 20 to 150 seats capacity",
          TV, TV_T, "captures/venues/qncc/qncc_the_venue.txt"),
    claim("av_screen", "Every meeting room has a 108-inch LCD screen and built-in AV system",
          "All meeting rooms come fully equipped with a 108-inch LCD screen and built-in AV system",
          MR, MR_T, "captures/venues/qncc/qncc_meetingrooms.txt"),
    claim("pa_mics", "PA system and lectern included with meeting rooms",
          "PA system and lectern included",
          MR, MR_T, "captures/venues/qncc/qncc_meetingrooms.txt"),
    claim("conference_hall", "Conference Hall: 4,000 theatre / 1,200-1,500 banquet; 4 large LED screens; WIFI and wired data",
          "Capacity for 4,000 delegates theatre-style or 1,200-1,500 delegates banquet-style plus a pre-function area",
          CH, CH_T, "captures/venues/qncc/qncc_conferencehall.txt"),
    claim("catering_in_house", "QNCC in-house catering with diverse menu (home FAQ)",
          "Yes, QNCC offers professional catering services with a diverse menu to cater to the culinary preferences of event attendees.",
          QNCC_HOME, QNCC_HOME_T, "captures/venues/qncc/qncc_home.txt"),
    claim("catering_in_house", "QNCC in-house catering with diverse menu (catering page)",
          "(QNCC) Catering is renowned for delivering an exceptional culinary experience tailored to various events, ranging from large-scale conferences and exhibitions to corporate gatherings.",
          CAT, CAT_T, "captures/venues/qncc/qncc_catering.txt"),
    claim("transit", "Doha Metro Green Line to Qatar National Library Station + Education City tram (venue's own page)",
          "By Doha Metro: The Qatar National Convention Centre (QNCC) can be reached via the Green Line of the Doha Metro. Once you're on the metro, disembark at the Qatar National Library Station and follow the wayfinder signs to easily navigate your way to QNCC.",
          QNCC_HOME, QNCC_HOME_T, "captures/venues/qncc/qncc_home.txt"),
    claim("transit", "Education City tram within the campus",
          "By Education City Tram: When navigating within Education City, utilizing the tram service is an efficient way to reach Qatar National Convention Centre (QNCC).",
          QNCC_HOME, QNCC_HOME_T, "captures/venues/qncc/qncc_home.txt"),
    claim("parking_loading", "Ample parking incl. disabled parking options",
          "On-site catering and dining options Ample parking facilities Easily accessible location Parking options for the disabled",
          QNCC_HOME, QNCC_HOME_T, "captures/venues/qncc/qncc_home.txt"),
    claim("contact_route", "sales@qncc.qa / +974-4470 7183 for event bookings and venue tours",
          "For general inquiries, event bookings, and venue tours, you can contact our dedicated team via email at sales@qncc.qa or by phone at +974-4470 7183",
          CT, CT_T, "captures/venues/qncc/qncc_contact_us.txt"),
    claim("address", "Street address from the site's JSON-LD",
          "P.O. Box 34195 Education City, Ar-Rayyan, Doha, Qatar Tel: +974 4470 7183 Email: sales@qncc.qa",
          QNCC_HOME, QNCC_HOME_T, "captures/venues/qncc/qncc_home.txt"),
    claim("amenities", "Venue-level facilities list",
          "QNCC offers state-of-the-art facilities including exhibition halls, conference rooms, auditoriums, ballrooms, VIP lounges, catering services, audiovisual equipment, and ample parking spaces.",
          QNCC_HOME, QNCC_HOME_T, "captures/venues/qncc/qncc_home.txt"),
]
finish(r,
    ["room_assignment", "availability", "event_window", "final_quote", "cost_unknown",
     "booking_terms", "wifi", "accessibility", "other_material", "other_material", "capacity"],
    [
        "Confirm which of the 52 meeting rooms (20-150 seats) is assigned for 50 attendees seated; the venue publishes the range but no per-room figures or booking calendar.",
        "Confirm 2027 availability for a 12-hour hire (e.g. 09:00-21:00); no hire window is published.",
        "Confirm the access window (earliest access / latest vacate) for a continuous 12-hour booking.",
        "Request a written quote for room hire, AV support and catering; QNCC publishes no rates - contact route sales@qncc.qa / +974-4470 7183.",
        "Confirm the cost for a 50-person, 12-hour booking in QAR; no hourly/daily/half-day rate is published (recorded unpublished: contact-only pricing).",
        "Confirm deposit, cancellation and insurance terms; none published.",
        "Confirm Wi-Fi in the assigned meeting room; the only published WIFI claim is for the Conference Hall ('WIFI and wired data connection'), not the meeting rooms.",
        "Confirm step-free access and lift access; the venue prints 'Parking options for the disabled' (parking only) but no building accessibility statement.",
        "Confirm the alcohol policy and licence route; no alcohol statement published (Qatar event-licence question).",
        "Confirm whether external catering is allowed or whether QNCC catering is exclusive; the pages describe in-house catering but never address external suppliers.",
        "Confirm the seated capacity of the assigned meeting room for exactly 50 attendees; the venue publishes a 20-150 seat range but no per-room figures.",
    ],
    {"name": "supported", "address": "supported", "neighbourhood": "supported",
     "website": "supported", "contact_route": "supported", "open_status": "supported",
     "rooms_available": "supported", "capacity_50_seated": "supported",
     "capacity_50_standing": "unknown", "capacity_basis": "supported",
     "min_spend_or_numbers": "unknown", "published_rates": "unknown",
     "packages_included": "unknown", "deposit_terms": "unknown",
     "av_screen": "supported", "pa_mics": "supported", "recording_streaming": "unknown",
     "wifi": "unknown", "power": "unknown",
     "catering_in_house": "supported", "catering_external": "unknown",
     "bar_liquor": "unknown", "hire_window": "unknown", "transit": "supported",
     "step_free_lift": "unknown", "parking_loading": "supported",
     "coordinates": "supported", "photos": "conditional"},
    {"capacity_50_standing": "No standing capacity published for the meeting rooms (the 20-150 figures are seated 'seats capacity'); standing question raised.",
     "min_spend_or_numbers": "No minimum spend or minimum number published.",
     "published_rates": "No rates published; contact-only (sales@qncc.qa / +974-4470 7183). Recorded unpublished with that reason.",
     "packages_included": "No package inclusions published.",
     "deposit_terms": "No deposit/cancellation terms published.",
     "recording_streaming": "No recording/streaming statement published.",
     "wifi": "The only WIFI claim is the Conference Hall's 'WIFI and wired data connection'; meeting-room Wi-Fi unpublished -> unknown with question.",
     "power": "No power specification published for the meeting rooms.",
     "catering_external": "External-catering policy not addressed on any captured page.",
     "bar_liquor": "No alcohol statement; licence route question raised.",
     "hire_window": "No hire window published.",
     "step_free_lift": "Only 'Parking options for the disabled' published; no step-free/lift statement.",
     "photos": "The captured home page exposes one venue image (JSON-LD businesLogo/image); the Event Gallery page (qncc.qa/eventgallery) was captured but its images lazy-load and expose no direct URLs in the static HTML - the photo card should re-fetch the gallery with a rendering browser."},
    {"venue_status": "open",
     "venue_status_note": "Open. qncc.qa live (HTTP 200 home/meetingrooms/the-venue/conferencehall/catering/contact captured 2026-12-12); event calendar lists dated 2026 events.",
     "neighbourhood": "Education City, Ar-Rayyan, Doha",
     "website": QNCC_HOME,
     "contact_route": "sales@qncc.qa; +974 4470 7183; https://www.qncc.qa/contact-us",
     "address_note": "Printed footer address 'P.O. Box 34195 Education City, Ar-Rayyan, Doha, Qatar'; site JSON-LD streetAddress 'Al Luqta Street', addressLocality 'Ar Rayyan'. Nominatim hit 'مركز قطر الوطني للمؤتمرات' (Qatar National Convention Centre), شارع 1755, المدينة التعليمية, الريان - matches.",
     "capacity_note": "Published meeting-room range 20-150 seats; four connected-room sets each up to 260 delegates, each set partitionable into three rooms. For 50 pax seated, any room with >=50 seats fits - per-room assignment is a verification question. capacity_comfortable=150 is the top of the published single-room range (not an assignment).",
     "capacity_public_stated": [
         {"room": "Meeting rooms", "capacity": "'52 meeting rooms ranging from 20 to 150 seats capacity'",
          "capture": "captures/venues/qncc/qncc_the_venue.txt", "locator": "VENUE INFORMATION list"},
         {"room": "Connected sets", "capacity": "'four connected rooms that can accommodate up to 260 delegates'; 'Each connected meeting room can be partitioned into three individual rooms'",
          "capture": "captures/venues/qncc/qncc_meetingrooms.txt", "locator": "main features list"},
         {"room": "Conference Hall", "capacity": "'Capacity for 4,000 delegates theatre-style or 1,200-1,500 delegates banquet-style'",
          "capture": "captures/venues/qncc/qncc_conferencehall.txt", "locator": "main features list"},
         {"room": "Theatre / Auditoria", "capacity": "'2,300-seat lyric style Theatre'; '3 tiered Auditoria that can accommodate 295, 407 and 474 guests respectively'",
          "capture": "captures/venues/qncc/qncc_the_venue.txt", "locator": "VENUE INFORMATION list"}],
     "commercial_note": "No rates published anywhere; contact-only. No package, deposit or cancellation terms published.",
     "technical_facts": {
         "screen": {"status": "confirmed", "evidence": "'All meeting rooms come fully equipped with a 108-inch LCD screen and built-in AV system'."},
         "pa_mics": {"status": "confirmed", "evidence": "'PA system and lectern included'."},
         "recording_streaming": {"status": "unknown", "evidence": "No statement published."},
         "wifi": {"status": "unknown (conference hall only)", "evidence": "'WIFI and wired data connection' is published for the Conference Hall, not the meeting rooms."},
         "power": {"status": "unknown", "evidence": "No statement published."}},
     "catering_alcohol_note": "In-house QNCC catering confirmed (diverse menu; corporate gatherings in scope). External catering not addressed. Alcohol not addressed - licence route question.",
     "access_note": "Transit per the venue's own page: Doha Metro Green Line, alight Qatar National Library Station, wayfinder signs to QNCC; Education City tram for internal movement. Taxi/ride-sharing also suggested. Parking: 'ample parking facilities', 'Parking options for the disabled'. No hire window published.",
     "photo_candidates": [
         photo("https://static.wixstatic.com/media/1790be_4a51fb50cb784a9da928ac9ef248dc03~mv2.jpg", QNCC_HOME, "captures/venues/qncc/qncc_home.html", "venue image referenced in the home page JSON-LD (businesLogo/image for 'Qatar National Convention Centre (QNCC)')"),
     ],
     "photo_note": "One candidate from the captured home page. The Event Gallery page was captured (captures/venues/qncc/qncc_eventgallery.html) but exposes no direct image URLs in static HTML (lazy-loaded) - stated per the no-invention rule; the photo card should re-fetch with a rendering browser.",
     "rights_basis": "operator page (qncc.qa), captured this card",
     "observed_facts": "QNCC is a 200,000 sqm venue in Education City with 52 meeting rooms (20-150 seats), four connected sets (up to 260 delegates each), a 4,000-seat conference hall with 4 LED screens, a 2,300-seat theatre, three auditoria, 6 VIP lounges and 7 hospitality suites. Every meeting room publishes a 108-inch LCD + built-in AV + PA + lectern. In-house catering confirmed. Transit (Green Line + Education City tram) and parking published by the venue itself.",
     "inference": "For a 50-person, 12-hour CoE event, any QNCC meeting room with >=50 published seats fits seated; the 108-inch LCD/AV/PA claim makes it the strongest technical candidate in the pack. Cost, hire window, meeting-room Wi-Fi, alcohol and external catering are unpublished and carry questions.",
     "decision_checks": "Reviewer: re-fetch https://www.qncc.qa/meetingrooms and https://www.qncc.qa/the-venue; confirm the 20-150 seat range basis and that capacity_comfortable=150 is the range top, not an assignment; confirm no rate is published.",
     "candidate_source": {"lead_venue": "Qatar National Convention Centre (QNCC), Doha",
                          "lead_event": "doha-ev-halal-2027 (Halal Expo 2027)",
                          "source": EVENTS_LEAD_SOURCE},
     **geo_entry("https://nominatim.openstreetmap.org/search?format=json&limit=3&q=Qatar%20National%20Convention%20Center",
                 "مركز قطر الوطني للمؤتمرات, مركز قطر الوطني للمؤتمرات, شارع 1755, المدينة التعليمية, الريان, قطر",
                 "building-tier (amenity=conference_centre)",
                 "Arabic name translates to 'Qatar National Convention Centre'; المدينة التعليمية (Education City), الريان (Ar-Rayyan) matches the venue's printed address.",
                 failed=["nominatim_qncc.json (query 'Qatar National Convention Centre, Doha, Qatar') returned empty"])
    })
RECORDS.append(r)

# ---------------------------------------------------------------- 3. Msheireb Downtown / DDD
MBV = "https://www.msheireb.com/work/book-a-venue/"
MBV_T = "Book A Venue - Msheireb Downtown Doha (msheireb.com, fetched 2026-12-12 via jina reader; live page returned HTTP 502)"
DDD_SP = "https://www.ddd.com.qa/spaces/"
DDD_SP_T = "DDD Places & Spaces - Doha Design District (ddd.com.qa, fetched 2026-12-12 via jina reader; live page returned HTTP 502)"
DDD_AT = "https://www.ddd.com.qa/space/atrium/"
DDD_AT_T = "Atrium - Doha Design District (ddd.com.qa, fetched 2026-12-12 via jina reader; live page returned HTTP 502)"
DDD_SA = "https://www.ddd.com.qa/space/sada/"
DDD_SA_T = "SADA - Doha Design District (ddd.com.qa, fetched 2026-12-12 via jina reader; live page returned HTTP 502)"
DDD_MA = "https://www.ddd.com.qa/space/mada/"
DDD_MA_T = "MADA - Doha Design District (ddd.com.qa, fetched 2026-12-12 via jina reader; live page returned HTTP 502)"
DDD_CO = "https://www.ddd.com.qa/contact/"
DDD_CO_T = "Contact Us - Doha Design District (ddd.com.qa, fetched 2026-12-12 via jina reader)"
BRO = "https://www.msheireb.com/wp-content/uploads/2025/09/Msheireb-Venue-Hire-Brochure-1.pdf"
BRO_T = "Msheireb Venue Hire brochure 2025 (msheireb.com PDF, fetched 2026-12-12 via jina reader; direct curl returned HTTP 502; 24 pages)"
QMHE = "https://qm.org.qa/en/host-your-event/"
QMHE_T = "Venue Hire Corporate & Private Events - Qatar Museums (qm.org.qa, fetched 2026-12-12)"

r = base(
    "Msheireb Downtown Doha — venue hire (Doha Design District, Msheireb Museums, M7, district hotels)",
    address="Msheireb Downtown Doha, Zone #3, Street #983, Building #4, Sahat Ghanim Bin Ali, Doha (leasing-office address printed on the Book A Venue page; no venue entrance address published)",
    capacity_comfortable=100, capacity_basis="venue_claim",
    screen_status="unknown", wifi_status="unknown",
    catering_policy="unknown", recording_suitability="unknown",
    booking_url=MBV,
    opening_hours="Sunday - Thursday 07:00 am | 11:30 pm (Doha Design District published hours)",
    source_url=MBV, source_title=MBV_T,
    latitude=25.2828170, longitude=51.5255767,
)
r["evidence"]["claims"] = [
    claim("rooms_available", "District venue hire spans Msheireb Museums (heritage), Doha Design District event space and district hotels",
          "From heritage venue hire at Msheireb Museums to modern spaces like the Doha Design District event space, Msheireb Downtown Doha offers the perfect backdrop for any corporate or social gathering.",
          MBV, MBV_T, "captures/venues/msheireb/msheireb_book_a_venue_jina.txt"),
    claim("capacity_50_seated", "SADA (DDD flagship event space): 100 people seated, 150 standing — fits 50 seated",
          "Capacity: 100 people seated or 150 standing",
          DDD_SA, DDD_SA_T, "captures/venues/msheireb/ddd_sada_jina.txt"),
    claim("rooms_available", "SADA available for hire",
          "Available for hire to individuals, creatives, and companies looking for a distinctive venue rooted in Doha’s design community.",
          DDD_SA, DDD_SA_T, "captures/venues/msheireb/ddd_sada_jina.txt"),
    claim("capacity_50_seated", "MADA (DDD artist residency studio): 10-15 people — below the 50-pax case",
          "Capacity: 10–15 people.",
          DDD_MA, DDD_MA_T, "captures/venues/msheireb/ddd_mada_jina.txt"),
    claim("capacity_50_seated", "Atrium (DDD): up to 300 guests, 448.81 sqm",
          "Capacity Up to 300 guests",
          DDD_AT, DDD_AT_T, "captures/venues/msheireb/ddd_atrium_jina.txt"),
    claim("rooms_available", "Msheireb Museums: 40-350 guests across four heritage houses",
          "Venues can accommodate 40 to 350 guests ranging from indoor galleries, to meeting rooms to outdoor courtyards",
          BRO, BRO_T, "captures/venues/msheireb/msheireb_brochure_jina.txt"),
    claim("rooms_available", "M7 (Msheireb) via Qatar Museums venue hire",
          "M7 Experience the versatility of M7 in Msheireb offering diverse spaces for your events.",
          QMHE, QMHE_T, "captures/venues/old-doha-port/qm_host_your_event.txt"),
    claim("capacity_50_seated", "District hotels: three published ballroom/meeting-room capacity sets (brochure HOTLES section)",
          "Up to 400 guests 637 m² 10 - 120 guests 44 m² - 180 m²",
          BRO, BRO_T, "captures/venues/msheireb/msheireb_brochure_jina.txt"),
    claim("contact_route", "venue@msheireb.com / 40004224 (brochure); info@ddd.com.qa (DDD)",
          "FOR VENUE HIRE, PLEASE VISIT MSHEIREB.COM, EMAIL VENUE@MSHEIREB.COM OR CALL 40004224",
          BRO, BRO_T, "captures/venues/msheireb/msheireb_brochure_jina.txt"),
    claim("transit", "Msheireb Station (Red, Green and Gold lines), four-minute walk from DDD",
          "Msheireb Station (Red, Green and Gold lines), a four-minute walk from DDD.",
          DDD_CO, DDD_CO_T, "captures/venues/msheireb/ddd_contact_jina.txt"),
    claim("transit", "Msheireb tram: two electric trams, 7 days a week, 48 loops weekdays 10 AM - 10 PM, 32 loops Friday 02 PM - 10 PM",
          "two electric trams running 7 days a week",
          BRO, BRO_T, "captures/venues/msheireb/msheireb_brochure_jina.txt"),
    claim("parking_loading", "Underground parking via entrances on Al Diwan and Mohammed Bin Jassim streets",
          "Various underground parking available in Downtown Msheireb via entrances on Al Diwan and Mohammed Bin Jassim streets.",
          DDD_CO, DDD_CO_T, "captures/venues/msheireb/ddd_contact_jina.txt"),
    claim("address", "Leasing-office address printed on the Book A Venue page",
          "Msheireb Downtown Doha, Zone #3 Street #983, Building #4, Sahat Ghanim Bin Ali, Doha",
          MBV, MBV_T, "captures/venues/msheireb/msheireb_book_a_venue_jina.txt"),
    claim("published_rates", "SADA rates unpublished — upon request",
          "Rates available upon request.",
          DDD_SA, DDD_SA_T, "captures/venues/msheireb/ddd_sada_jina.txt"),
    claim("opening_hours", "DDD published hours Sunday - Thursday 07:00 am | 11:30 pm",
          "Sunday - Thursday 07:00 am | 11:30 pm",
          DDD_SP, DDD_SP_T, "captures/venues/msheireb/ddd_spaces_jina.txt"),
]
r["evidence"]["update"] = None
r["evidence"].pop("update")
r["evidence"].update({
    "venue_status": "open",
    "venue_status_note": "Open. msheireb.com/ddd.com.qa live content captured 2026-12-12 (direct curl returned HTTP 502 on several paths; jina reader captures used and noted per claim).",
    "neighbourhood": "Msheireb Downtown Doha (Barahat Msheireb / Sikkat Wadi Msheireb district), Doha",
    "website": "https://www.msheireb.com/work/book-a-venue/ ; https://www.ddd.com.qa/",
    "contact_route": "venue@msheireb.com; 40004224 (brochure); info@ddd.com.qa (DDD contact page); 'Enquire Now' form on the Book A Venue page",
    "address_note": "Printed address is the Msheireb leasing office (Zone #3, Street #983, Building #4, Sahat Ghanim Bin Ali). Individual venue entrances (DDD Atrium, SADA, MADA, Museums houses) are not printed with street numbers on the captured pages; the DDD spaces page links Google Maps place pins for MADA/SADA ('Doha Design District, First Floor') and the squares.",
    "capacity_note": "For 50 pax: SADA (100 seated / 150 standing) and the DDD Atrium (up to 300 guests) fit seated and standing; Msheireb Museums publish 40-350 guests across indoor galleries/meeting rooms/courtyards; district hotel meeting rooms publish 10-120 / 25-120 / 29-64 guest ranges in three sets — the brochure text extraction does not tie each set to a named hotel (Mandarin Oriental Doha, Al Wadi Hotel Doha MGallery, Park Hyatt are named elsewhere on the same page), so per-hotel attribution is a verification question. MADA (10-15) is below the 50-pax case. capacity_comfortable=100 is the SADA seated figure - the smallest published indoor room fitting 50 seated.",
    "capacity_public_stated": [
        {"space": "SADA (DDD)", "capacity": "'Capacity: 100 people seated or 150 standing'; 235.62 Sqm, First Floor",
         "capture": "captures/venues/msheireb/ddd_sada_jina.txt", "locator": "space overview"},
        {"space": "MADA (DDD)", "capacity": "'Capacity: 10–15 people.'; 76.43 Sqm, First Floor",
         "capture": "captures/venues/msheireb/ddd_mada_jina.txt", "locator": "space overview"},
        {"space": "Atrium (DDD)", "capacity": "'Capacity Up to 300 guests'; 448.81 square meters",
         "capture": "captures/venues/msheireb/ddd_atrium_jina.txt", "locator": "space overview"},
        {"space": "Msheireb Museums", "capacity": "'Venues can accommodate 40 to 350 guests ranging from indoor galleries, to meeting rooms to outdoor courtyards'",
         "capture": "captures/venues/msheireb/msheireb_brochure_jina.txt", "locator": "MSHEIREB MUSEUMS page"},
        {"space": "Barahat Msheireb", "capacity": "'Concert / Main Stage: 500 Pax Seated & 1,000 Pax Standing'; open area 2,150 m²",
         "capture": "captures/venues/msheireb/msheireb_brochure_jina.txt", "locator": "BARAHAT MSHEIREB page"},
        {"space": "District hotels (3 sets, attribution not rendered)", "capacity": "'Up to 400 guests 637 m² 10 - 120 guests 44 m² - 180 m²'; 'Up to 330 guests 297 m² 25 - 120 guests 100 m² - 240 m²'; 'Up to 415 guests 456 m² 29 - 64 guests 32 m² - 64 m²'",
         "capture": "captures/venues/msheireb/msheireb_brochure_jina.txt", "locator": "HOTELS table"},
        {"space": "Sahat Al Nakheel", "capacity": "'Accommodates up to 300 guests at maximum capacity'; 1616.29 square meters",
         "capture": "captures/venues/msheireb/msheireb_brochure_jina.txt", "locator": "SAHAT AL NAKHEEL page"}],
    "commercial_note": "No rates published: SADA prints 'Rates available upon request.'; the brochure routes hire to venue@msheireb.com / 40004224. No package, deposit or cancellation terms published. Recorded unpublished with that reason.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "No screen/projector specification on captured pages; the brochure says 'state-of-the-art meeting rooms' and 'cutting-edge technologies' (general marketing, not a spec)."},
        "pa_mics": {"status": "unknown", "evidence": "No PA/microphone statement; Barahat lists 'Infrastructure for events – lighting and sound set ups' (outdoor square, general)."},
        "recording_streaming": {"status": "unknown", "evidence": "No statement published."},
        "wifi": {"status": "unknown", "evidence": "No Wi-Fi statement on captured pages."},
        "power": {"status": "unknown", "evidence": "No power specification published."}},
    "catering_alcohol_note": "No venue-level catering policy published; the district has F&B outlets (Barahat 'Variety of F&B outlets'; Sikkat Wadi retailers). Alcohol: district hotels (Mandarin Oriental, Al Wadi, Park Hyatt) operate bars — a hotel bar is never a yes for a district event; licence route question raised.",
    "access_note": "Transit per the operator's own pages: Msheireb Station (Red, Green and Gold lines) a four-minute walk from DDD; Msheireb tram (two electric trams, 7 days; weekdays 10 AM - 10 PM, Friday 02 PM - 10 PM); Sikkat Wadi Msheireb runs 'West to East from Msheireb Metro Station to Souq Waqif'. Underground parking via Al Diwan and Mohammed Bin Jassim street entrances; Msheireb app offers 'Easy Parking Payment'. Space hours: MADA Sat-Thu 12 PM - 9 PM (Friday closed); SADA Sat-Thu 10 AM - 10 PM (Friday closed); DDD Sunday - Thursday 07:00 am | 11:30 pm. No 12-hour hire window published; Friday closures are a booking constraint to confirm.",
    "photo_candidates": [
        photo("https://www.ddd.com.qa/wp-content/uploads/2025/12/Atrium.jpg", DDD_AT, "captures/venues/msheireb/ddd_atrium_jina.txt", "Atrium space image on the DDD Atrium page"),
        photo("https://www.ddd.com.qa/wp-content/uploads/2026/06/SADA-1.jpg", DDD_SA, "captures/venues/msheireb/ddd_sada_jina.txt", "SADA space image on the DDD spaces page"),
        photo("https://www.ddd.com.qa/wp-content/uploads/2026/06/MADA.jpg", DDD_MA, "captures/venues/msheireb/ddd_spaces_jina.txt", "MADA space image on the DDD spaces page"),
        photo("https://www.msheireb.com/wp-content/uploads/2025/10/Doha-Design-District-scaled-1.jpg", MBV, "captures/venues/msheireb/msheireb_book_a_venue_jina.txt", "Doha Design District venue-spotlight image on the Book A Venue page"),
        photo("https://www.msheireb.com/wp-content/uploads/2025/09/barahat.jpg", MBV, "captures/venues/msheireb/msheireb_book_a_venue_jina.txt", "Barahat Msheireb venue-spotlight image on the Book A Venue page"),
        photo("https://www.msheireb.com/wp-content/uploads/2026/02/book-a-venue-hero-scaled.jpg", MBV, "captures/venues/msheireb/msheireb_book_a_venue_jina.txt", "Book A Venue hero image (district view)"),
    ],
    "photo_note": "Six candidate images from the operator's DDD and Msheireb pages (jina captures; live pages returned HTTP 502 at access time). No image URL invented from a filename pattern; nothing downloaded beyond the capture pages.",
    "rights_basis": "operator pages (msheireb.com / ddd.com.qa), captured this card via jina reader",
    "observed_facts": "Msheireb Downtown Doha is a 100+ building district with a dedicated venue-hire operation (Brochure + Book A Venue page + DDD spaces site). Published capacities: SADA 100 seated/150 standing; Atrium up to 300; Msheireb Museums 40-350; Barahat 500 seated/1,000 standing (concert); Sahat Al Nakheel up to 300; three hotel ballroom/meeting-room sets. Transit (Msheireb Station 4-min walk, tram schedule) and underground parking are published by the operator. M7 appears on the Qatar Museums venue-hire list.",
    "inference": "For a 50-person, 12-hour CoE event, SADA (100 seated / 150 standing) and the DDD Atrium (up to 300) are the published indoor spaces that fit 50 with margin; Msheireb Museums' 40-350 range also covers 50. Cost, AV, Wi-Fi, catering policy, alcohol and hire window are unpublished; the Friday closures published for MADA/SADA make the event day a verification question. Coordinates are the Msheireb metro station (the operator's own transit anchor); the DDD building itself has no OSM hit.",
    "decision_checks": "Reviewer: re-fetch https://www.ddd.com.qa/space/sada/ and https://www.ddd.com.qa/space/atrium/ (both 502 at access; jina captures used) and confirm the 100-seated/150-standing and up-to-300 capacity bases; confirm no rate is published; confirm the hotel capacity sets' attribution question.",
    "candidate_source": {"lead_venue": "Msheireb Downtown Doha (M7 and the Doha Design District)",
                         "lead_event": "doha-ev-artbasel-2027 (Art Basel Qatar 2027)",
                         "source": EVENTS_LEAD_SOURCE},
})
r["evidence"].update(geo_entry(
    "https://nominatim.openstreetmap.org/search?format=json&limit=3&q=Msheireb%20Downtown%20Doha",
    "مشيرب, مشيرب, شارع وادي مشيرب, مشيرب, مشيرب قلب الدوحة, الدوحة, قطر",
    "district-tier proxy (amenity=station: Msheireb metro station within the district)",
    "The hit is the Msheireb metro station (Red/Green/Gold lines), the transit anchor the operator's own contact page names ('a four-minute walk from DDD'); no OSM way exists for the DDD building itself. Query 'Doha Design District' (v3/v4) returned empty — failed lookups recorded.",
    failed=["nominatim_msheireb.json (query 'Doha Design District, Msheireb, Doha, Qatar') returned empty",
            "nominatim_msheireb_v3.json (query 'Doha Design District') returned empty",
            "nominatim_msheireb_v4.json (query 'Msheireb Downtown Doha district') returned empty"]))
finish(r,
    ["room_assignment", "availability", "event_window", "final_quote", "cost_unknown",
     "booking_terms", "screen", "wifi", "accessibility", "other_material", "capacity", "location"],
    [
        "Confirm which space (SADA, Atrium, a Msheireb Museums room, M7, or a district hotel meeting room) is assigned for 50 attendees seated on the 2027 date; capacities are published per space but no booking calendar is.",
        "Confirm 2027 availability for a 12-hour hire (e.g. 09:00-21:00), including whether Friday hire is possible: MADA prints 'Friday closed' and SADA prints 'Friday Closed' (space hours, not hire windows); no hire window is published.",
        "Confirm the access window (earliest access / latest vacate) for a continuous 12-hour booking; no hire window published.",
        "Request a written quote; SADA prints 'Rates available upon request.' and the brochure routes hire to venue@msheireb.com / 40004224 — no rate is published.",
        "Confirm the cost for a 50-person, 12-hour booking in QAR; no hourly/daily/half-day rate is published (recorded unpublished: request-only pricing).",
        "Confirm deposit, cancellation and insurance terms; none published.",
        "Confirm the screen/AV specification per space; only general marketing language ('state-of-the-art meeting rooms') is published.",
        "Confirm Wi-Fi availability and bandwidth per space; no Wi-Fi statement on captured pages.",
        "Confirm step-free access and lift access to the assigned space; no accessibility statement published (the district is described as 'walkable' and 'easily accessible by car, metro, and on foot' — general claims).",
        "Confirm the alcohol policy and licence route for an evening event; district hotels operate bars but a hotel bar is never a yes for a district space — no venue-level statement published.",
        "Confirm the seated capacity of the assigned space for exactly 50 attendees (SADA publishes 100 seated; Atrium 'up to 300 guests'; Museums '40 to 350 guests').",
        "Confirm the exact entrance/collection point: coordinates are the Msheireb metro station proxy; the DDD building has no published street number on captured pages.",
    ],
    {"name": "supported", "address": "conditional", "neighbourhood": "supported",
     "website": "supported", "contact_route": "supported", "open_status": "supported",
     "rooms_available": "supported", "capacity_50_seated": "supported",
     "capacity_50_standing": "supported", "capacity_basis": "supported",
     "min_spend_or_numbers": "unknown", "published_rates": "unknown",
     "packages_included": "unknown", "deposit_terms": "unknown",
     "av_screen": "unknown", "pa_mics": "unknown", "recording_streaming": "unknown",
     "wifi": "unknown", "power": "unknown",
     "catering_in_house": "unknown", "catering_external": "unknown",
     "bar_liquor": "unknown", "hire_window": "unknown", "transit": "supported",
     "step_free_lift": "unknown", "parking_loading": "supported",
     "coordinates": "conditional", "photos": "supported"},
    {"address": "Leasing-office address printed on the Book A Venue page; individual venue entrances not published with street numbers.",
     "min_spend_or_numbers": "No minimum spend or minimum number published.",
     "published_rates": "SADA: 'Rates available upon request.' - no published rate; the brochure routes hire to venue@msheireb.com / 40004224. Recorded unpublished with that reason.",
     "packages_included": "No package inclusions published.",
     "deposit_terms": "No deposit/cancellation terms published.",
     "av_screen": "No screen specification; brochure marketing language only ('state-of-the-art meeting rooms').",
     "pa_mics": "No PA/microphone statement; Barahat lists 'Infrastructure for events - lighting and sound set ups' (outdoor square, general).",
     "recording_streaming": "No statement published.",
     "wifi": "No Wi-Fi statement on captured pages.",
     "power": "No power specification published.",
     "catering_in_house": "No venue-level catering policy; district F&B outlets exist (Barahat 'Variety of F&B outlets').",
     "catering_external": "Not addressed on any captured page.",
     "bar_liquor": "District hotels operate bars; a hotel bar is never a yes for a district event; licence route question raised.",
     "hire_window": "No hire window published; space hours printed (MADA Sat-Thu 12 PM - 9 PM, Friday closed; SADA Sat-Thu 10 AM - 10 PM, Friday Closed; DDD Sunday - Thursday 07:00 am | 11:30 pm) - hours, not hire windows.",
     "step_free_lift": "No accessibility statement; district described as 'walkable'/'easily accessible' (general claims).",
     "coordinates": "Nominatim hit is the Msheireb metro station (the operator's transit anchor); the DDD building itself has no OSM hit; failed lookups recorded.",
     "neighbourhood": "Operator pages print no district for the individual venues; 'Msheireb Downtown Doha' is the district name used by the operator throughout."})
RECORDS.append(r)

# ---------------------------------------------------------------- 4. Aspire Dome
AS_DOME = "https://www.aspirezone.qa/en/venues-and-facilities/aspire-dome"
AS_DOME_T = "Aspire zone | Aspire Dome (aspirezone.qa, fetched 2026-12-12)"
AS_IDX = "https://www.aspirezone.qa/en/venues-and-facilities"
AS_IDX_T = "Aspire zone | Venues & Facilities (aspirezone.qa, fetched 2026-12-12)"
AS_BKG = "https://booking.aspirezone.qa/venues"
AS_BKG_T = "Venue Booking - Aspire (booking.aspirezone.qa, fetched 2026-12-12; JavaScript shell, no static content)"
QOSM = "https://321qosm.org.qa/en/about-us/venue-rentals/"
QOSM_T = "Host Your Event - 321 Sports Museum (321qosm.org.qa, fetched 2026-12-12)"

r = base(
    "Aspire Dome (Aspire Zone)",
    address="Aspire Zone, Al Rayyan, Doha, Qatar (no street number printed on captured operator pages; Nominatim places the dome on شارع خليجي 23, بعيا, محيرجة, الريان)",
    capacity_comfortable=0, capacity_basis="unknown",
    screen_status="unknown", wifi_status="unknown",
    catering_policy="unknown", recording_suitability="unknown",
    booking_url=AS_BKG,
    source_url=AS_DOME, source_title=AS_DOME_T,
    latitude=25.2662449, longitude=51.4438881,
)
r["evidence"]["claims"] = [
    claim("rooms_available", "Aspire Dome described as a multi-purpose sports dome; no meeting-room inventory published",
          "Aspire Dome is the largest indoor multi-purpose sports dome in the world and a comprehensive center for training and hosting international sports events.",
          AS_DOME, AS_DOME_T, "captures/venues/aspire/aspire_dome.txt"),
    claim("rooms_available", "Aspire Zone venue index lists 16 facilities (Torch Doha Hotel, Khalifa Stadium, AZ Offices, Hamad Aquatic Center, Aspire Park, Aspire Academy, Villagio Mall, Aspire Dome, Warm up track, Ladies Club, Al Aziziyah Boutique Hotel, Mosque, National Team Club, Ladies Sports Hall, Aspetar, Sport Accelerator)",
          "Our Venues & Facilities The Torch Doha Hotel",
          AS_IDX, AS_IDX_T, "captures/venues/aspire/aspire_venues_index.txt"),
    claim("nearby_hire_option", "3-2-1 Qatar Olympic and Sports Museum (Aspire Zone, adjacent to Khalifa International Stadium) has six hireable spaces",
          "3-2-1 Qatar Olympic and Sports Museum features six unique spaces available for hire.",
          QOSM, QOSM_T, "captures/venues/aspire/qosm_venue_rentals.txt"),
    claim("nearby_hire_option", "QOSM space names and contact route",
          "Adjacent to Khalifa International Stadium, a FIFA World Cup Qatar 2022™ venue, 3-2-1 Qatar Olympic and Sports Museum offers an inspiring venue for events of all types.",
          QOSM, QOSM_T, "captures/venues/aspire/qosm_venue_rentals.txt"),
]
r["evidence"].update({
    "venue_status": "open",
    "venue_status_note": "Open. aspirezone.qa live (HTTP 200 dome + venues index captured 2026-12-12); the booking portal (booking.aspirezone.qa/venues) is a JavaScript shell exposing no static content in the capture.",
    "neighbourhood": "Aspire Zone, Al Rayyan (Nominatim display: بعيا, محيرجة, الريان; operator pages print no district)",
    "website": AS_DOME,
    "contact_route": "Website 'Contact us' and the booking portal's Request form; no phone or email printed on the captured pages — question raised.",
    "address_note": "No street address printed on the captured Aspire pages; Nominatim hit 'Aspire Dome, شارع خليجي 23, بعيا, محيرجة, الريان, قطر' (exact-name match).",
    "capacity_note": "No 50-person room capacity published on any captured page. The dome is a sports arena (ONE Championship 2027 venue per the event pack); spectator capacities are not room-hire capacities. Aspire Zone's 3-2-1 QOSM (adjacent to Khalifa International Stadium) publishes six hireable spaces (Auditorium, Big Meeting Room, Temporary Gallery, 7th flr. Foyer, Activation Zone named; 'six unique spaces') with no per-space capacities — a nearby hire option, recorded as context, not as this venue's rooms.",
    "commercial_note": "No rates published; the booking portal is a JS shell and the venue index routes to 'Book a facility'/'Request'. Recorded unpublished: no price text on captured pages.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "No AV specification on captured pages."},
        "pa_mics": {"status": "unknown", "evidence": "No statement."},
        "recording_streaming": {"status": "unknown", "evidence": "No statement; the site offers 'Filming request' (nav link, not captured content)."},
        "wifi": {"status": "unknown", "evidence": "No statement."},
        "power": {"status": "unknown", "evidence": "No statement."}},
    "catering_alcohol_note": "No catering or alcohol statement on captured pages; licence route question raised.",
    "access_note": "No hire window, transit, step-free or parking statement on captured pages. QOSM (context) publishes museum hours: Sunday, Monday, Wednesday, Saturday 9am-7pm; Tuesday closed; Thursday 9am-9pm; Friday 1:30pm-7pm; Tel +974 4452 5200.",
    "photo_candidates": [
        photo("http://www.aspirezone.qa/WebContent/aspirezonecropped/639178164746411901.jpg", AS_IDX, "captures/venues/aspire/aspire_venues_index.html", "district hero image on the Aspire Zone venues index page — no dome-interior or room photograph on the captured pages"),
    ],
    "photo_note": "Stated per venue: the captured Aspire pages expose only the zone logo and one district hero image; there is no usable room-identifying photograph. No image URL invented from a filename pattern.",
    "rights_basis": "operator page (aspirezone.qa), captured this card",
    "observed_facts": "Aspire Dome is described by the operator as the largest indoor multi-purpose sports dome in the world, used for training and international sports events. The Aspire Zone venue index lists 16 facilities. The booking portal renders client-side only. The adjacent 3-2-1 QOSM publishes six hireable spaces with a contact form and phone.",
    "inference": "For a 50-person, 12-hour CoE event, no published room at Aspire Dome fits the case from the captured pages; the zone's QOSM (six hireable spaces) and Torch Doha Hotel are the realistic Aspire Zone candidates but publish no per-room capacities either. Everything beyond identity/coordinates/status is unknown with questions.",
    "decision_checks": "Reviewer: re-fetch https://www.aspirezone.qa/en/venues-and-facilities/aspire-dome and https://booking.aspirezone.qa/venues; confirm no 50-pax room figure and no rate is published; confirm the QOSM context claim (capture under captures/venues/aspire/qosm_venue_rentals.txt).",
    "candidate_source": {"lead_venue": "Aspire Dome, Doha",
                         "lead_event": "doha-ev-one-2027 (ONE Championship 2027)",
                         "source": EVENTS_LEAD_SOURCE},
})
r["evidence"].update(geo_entry(
    "https://nominatim.openstreetmap.org/search?format=json&limit=3&q=Aspire%20Dome",
    "Aspire Dome, شارع خليجي 23, بعيا, محيرجة, الريان, قطر",
    "building-tier (leisure=arena, exact-name hit)",
    "Exact-name hit 'Aspire Dome'. Query 'Aspire Zone Doha' (v2) returned the 'المدينة الرياضية' sports-centre hit; the v3 exact-name query is the recorded source.",
    failed=["nominatim_aspire.json (query 'Aspire Dome, Doha, Qatar') returned empty"]))
finish(r,
    ["room_assignment", "availability", "event_window", "final_quote", "cost_unknown",
     "booking_terms", "screen", "wifi", "accessibility", "other_material", "capacity", "location"],
    [
        "Confirm which Aspire Zone facility and room (Aspire Dome, 3-2-1 QOSM spaces, Torch Doha Hotel meeting rooms) can host 50 attendees seated for a 12-hour CoE event in 2027; no room inventory or capacity is published on the captured pages.",
        "Confirm 2027 availability; no booking calendar is published (the booking portal is a JavaScript shell).",
        "Confirm the access window (earliest access / latest vacate) for a continuous 12-hour booking; no hire window published.",
        "Request a written quote; no rate is published — the contact route is the website form (no phone/email printed on captured pages).",
        "Confirm the cost for a 50-person, 12-hour booking in QAR; recorded unpublished: no price text on any captured page.",
        "Confirm deposit, cancellation and insurance terms; none published.",
        "Confirm screen/AV, PA/microphones, Wi-Fi and power per room; no technical specification published.",
        "Confirm Wi-Fi availability and bandwidth per room; no Wi-Fi statement published.",
        "Confirm step-free access and lift access; no accessibility statement published.",
        "Confirm the alcohol policy and licence route; no statement published.",
        "Confirm whether any Aspire Zone room can seat 50 for a 12-hour booking; no capacity figure is published on the captured pages.",
        "Confirm the exact venue address/entrance and a direct contact route (phone/email) — the operator pages print no street number or contact; coordinates come from Nominatim.",
    ],
    {"name": "supported", "address": "conditional", "neighbourhood": "conditional",
     "website": "supported", "contact_route": "conditional", "open_status": "supported",
     "rooms_available": "unknown", "capacity_50_seated": "unknown",
     "capacity_50_standing": "unknown", "capacity_basis": "unknown",
     "min_spend_or_numbers": "unknown", "published_rates": "unknown",
     "packages_included": "unknown", "deposit_terms": "unknown",
     "av_screen": "unknown", "pa_mics": "unknown", "recording_streaming": "unknown",
     "wifi": "unknown", "power": "unknown",
     "catering_in_house": "unknown", "catering_external": "unknown",
     "bar_liquor": "unknown", "hire_window": "unknown", "transit": "unknown",
     "step_free_lift": "unknown", "parking_loading": "unknown",
     "coordinates": "supported", "photos": "conditional"},
    {"address": "No street number printed on captured operator pages; Nominatim display name used as the source.",
     "neighbourhood": "Operator pages print no district; Nominatim display (بعيا, محيرجة, الريان) used with note.",
     "contact_route": "Website forms only ('Contact us', booking portal Request); no phone/email printed on captured pages.",
     "rooms_available": "No meeting-room inventory published; the dome is a sports arena; the zone index lists 16 facilities (venue-level, not rooms).",
     "capacity_50_seated": "No 50-pax room capacity published on any captured page.",
     "capacity_50_standing": "No standing capacity published.",
     "capacity_basis": "No published capacity figure to base.",
     "min_spend_or_numbers": "No minimum spend or minimum number published.",
     "published_rates": "No rate published; booking portal is a JavaScript shell. Recorded unpublished: no price text on captured pages.",
     "packages_included": "No package inclusions published.",
     "deposit_terms": "No deposit/cancellation terms published.",
     "av_screen": "No AV specification published.",
     "pa_mics": "No statement.",
     "recording_streaming": "No statement; 'Filming request' nav link exists (not captured content).",
     "wifi": "No statement.",
     "power": "No statement.",
     "catering_in_house": "No catering statement on captured pages.",
     "catering_external": "No statement.",
     "bar_liquor": "No statement; licence route question raised.",
     "hire_window": "No hire window published.",
     "transit": "No station/transit statement on captured pages.",
     "step_free_lift": "No accessibility statement published.",
     "parking_loading": "No parking/loading statement on captured pages.",
     "photos": "Only a district hero image on captured pages; no dome-interior or room photograph - stated per venue."})
RECORDS.append(r)

# ---------------------------------------------------------------- 5. Khalifa Complex
VQ = "https://visitqatar.com/intl-en/things-to-do/adventure-sports/sports-venues/khalifa-international-tennis-and-squash-complex"
VQ_T = "Khalifa International Tennis and Squash Complex Doha | Visit Qatar (visitqatar.com, fetched 2026-12-12)"
EC = "https://event.clinic/venues/khalifa-international-tennis-and-squash-complex/"
EC_T = "Khalifa International Tennis and Squash Complex, Doha | event.clinic venue directory (fetched 2026-12-12; aggregator, 'From public sources')"

r = base(
    "Khalifa International Tennis and Squash Complex",
    address="West Bay, Doha, Qatar (Visit Qatar: 'occupies a prime position in Doha's West Bay'; aggregator event.clinic prints 'Doha, Zone 62, Qatar'; no street number published)",
    capacity_comfortable=50, capacity_basis="venue_claim",
    screen_status="unknown", wifi_status="unknown",
    catering_policy="in_house_available", recording_suitability="unknown",
    booking_url=EC,
    source_url=VQ, source_title=VQ_T,
    latitude=25.3128272, longitude=51.5147076,
)
r["evidence"]["claims"] = [
    claim("operator_neighbourhood", "Run by the Qatar Tennis Federation; West Bay; opened 1992",
          "The premier venue for thrilling international tennis and squash events occupies a prime position in Doha’s West Bay. Run by the Qatar Tennis Federation, it was first opened in 1992.",
          VQ, VQ_T, "captures/venues/khalifa/khalifa_visitqatar.txt"),
    claim("capacity_50_seated", "Corporate boxes 10-50 people (aggregator, from public sources)",
          "Each box can accommodate a specific number of attendees, typically ranging from 10 to 50 people, depending on the configuration.",
          EC, EC_T, "captures/venues/khalifa/khalifa_eventclinic.txt"),
    claim("capacity_50_standing", "VIP tent up to 100 people with F&B services; public area up to 700 (aggregator)",
          "It can accommodate up to 100 people and includes amenities like food and beverage services.",
          EC, EC_T, "captures/venues/khalifa/khalifa_eventclinic.txt"),
    claim("rooms_available", "Bookable spaces per the aggregator listing: Main Stadium Court 7,000 spectators; corporate boxes; VIP tent; public area with food court",
          "Main Stadium Court : Capacity : Up to 7,000 spectators",
          EC, EC_T, "captures/venues/khalifa/khalifa_eventclinic.txt"),
    claim("catering_in_house", "Food court with dining options in the public area (aggregator)",
          "It features a food court with various dining options and entertainment facilities, making it a dynamic space for both players and spectators.",
          EC, EC_T, "captures/venues/khalifa/khalifa_eventclinic.txt"),
    claim("parking_loading", "Ample parking (aggregator)",
          "Ample parking space is available for attendees.",
          EC, EC_T, "captures/venues/khalifa/khalifa_eventclinic.txt"),
    claim("contact_route", "Aggregator quote route to the complex",
          "We contact Khalifa International Tennis and Squash Complex and come back to you with their offer.",
          EC, EC_T, "captures/venues/khalifa/khalifa_eventclinic.txt"),
    claim("address", "Aggregator address string",
          "Doha, Zone 62, Qatar",
          EC, EC_T, "captures/venues/khalifa/khalifa_eventclinic.txt"),
]
r["evidence"].update({
    "venue_status": "open",
    "venue_status_note": "Open. Visit Qatar page live (HTTP 200 captured 2026-12-12); the complex hosts the WTA 1000 and ATP 500 Qatar Open weeks in Doha per the approved event pack (doha-ev-wta-2027, doha-ev-atp-2027).",
    "slug": "khalifa-complex",
    "neighbourhood": "West Bay, Doha (Visit Qatar); Nominatim display: حالة ام الزبد, لخوير, الدوحة",
    "website": "None found — no operator website located in searches; run by the Qatar Tennis Federation (Visit Qatar). Question raised.",
    "contact_route": "No operator phone/email printed on captured pages; the event.clinic aggregator quote route ('Ask for a quote') passes enquiries to the complex. Question raised.",
    "address_note": "Visit Qatar prints 'Doha's West Bay' (no street); the aggregator prints 'Doha, Zone 62, Qatar'. No operator street address published on captured pages.",
    "capacity_note": "Aggregator-sourced (event.clinic, 'From public sources', NOT operator-confirmed): corporate boxes 10-50 people, VIP tent up to 100, public area up to 700, main stadium court up to 7,000 spectators. For 50 pax seated, the corporate-box range tops out at exactly 50 'depending on the configuration' — conditional; operator confirmation required. capacity_comfortable=50 is the aggregator's box-range top, flagged conditional.",
    "capacity_public_stated": [
        {"space": "Corporate boxes (aggregator)", "capacity": "'typically ranging from 10 to 50 people, depending on the configuration'",
         "capture": "captures/venues/khalifa/khalifa_eventclinic.txt", "locator": "Function Rooms section"},
        {"space": "VIP tent (aggregator)", "capacity": "'up to 100 people'",
         "capture": "captures/venues/khalifa/khalifa_eventclinic.txt", "locator": "Function Rooms section"},
        {"space": "Public area (aggregator)", "capacity": "'up to 700 people'",
         "capture": "captures/venues/khalifa/khalifa_eventclinic.txt", "locator": "Function Rooms section"},
        {"space": "Main Stadium Court", "capacity": "'Up to 7,000 spectators'",
         "capture": "captures/venues/khalifa/khalifa_eventclinic.txt", "locator": "Function Rooms section"}],
    "commercial_note": "No rates published; the aggregator routes to a quote request. Recorded unpublished: no price text on captured pages.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "No AV specification on captured pages."},
        "pa_mics": {"status": "unknown", "evidence": "No statement."},
        "recording_streaming": {"status": "unknown", "evidence": "Aggregator mentions a media centre 'equipped with press rooms, interview areas, and broadcasting equipment' — tournament media infrastructure, not event recording; not operator-confirmed."},
        "wifi": {"status": "unknown", "evidence": "No statement."},
        "power": {"status": "unknown", "evidence": "No statement."}},
    "catering_alcohol_note": "Aggregator: VIP tent 'includes amenities like food and beverage services'; public-area food court. External catering not addressed. Alcohol not addressed — licence route question raised.",
    "access_note": "No hire window, transit, step-free statement on captured pages. Aggregator: tennis school (under-15s), public and VIP villages, ample parking.",
    "photo_candidates": [
        photo("https://visitqatar.com/content/dam/visitqatar/img/images-for-attractions/khalifa-tennis-complex/qatar-tennis-khalifa-5.jpg/_jcr_content/renditions/medium-1280px.jpeg", VQ, "captures/venues/khalifa/khalifa_visitqatar.html", "venue image on the Visit Qatar attraction page (also the page's og:image)"),
        photo("https://imagedelivery.net/SU-FkHezyrwf1rvPfpfhpg/venue/photo/f1735832893892x344522314406389400/public", EC, "captures/venues/khalifa/khalifa_eventclinic.html", "venue photo on the event.clinic listing (aggregator)"),
    ],
    "photo_note": "Two candidates: Visit Qatar attraction image + aggregator listing photo. No operator page exists to source room photographs; stated per venue.",
    "rights_basis": "Visit Qatar (official tourism board) page + event.clinic aggregator listing, captured this card",
    "observed_facts": "The complex is run by the Qatar Tennis Federation and sits in West Bay (Visit Qatar). The only capacity/room data comes from the event.clinic aggregator ('From public sources'): corporate boxes 10-50, VIP tent 100, public area 700, stadium court 7,000 spectators, media centre, tennis school, ample parking. No operator website, contact route, rates, hire window, technical specs or alcohol policy were found on captured pages.",
    "inference": "For a 50-person, 12-hour CoE event, the aggregator's corporate-box range (10-50) is the only published figure that touches 50 — and it tops out AT 50, 'depending on the configuration'. Everything material is unconfirmed by an operator page; the venue is a lead pending operator contact (Qatar Tennis Federation route question).",
    "decision_checks": "Reviewer: re-fetch https://visitqatar.com/intl-en/things-to-do/adventure-sports/sports-venues/khalifa-international-tennis-and-squash-complex and https://event.clinic/venues/khalifa-international-tennis-and-squash-complex/; confirm the capacity figures are aggregator-only and that no operator page publishes rates or a 50-pax room.",
    "candidate_source": {"lead_venue": "Khalifa International Tennis and Squash Complex, Doha",
                         "lead_events": "doha-ev-wta-2027 (Qatar Open WTA 1000) + doha-ev-atp-2027 (Qatar ExxonMobil Open ATP 500)",
                         "source": EVENTS_LEAD_SOURCE},
})
r["evidence"].update(geo_entry(
    "https://nominatim.openstreetmap.org/search?format=json&limit=3&q=Khalifa%20International%20Tennis%20and%20Squash%20Complex%2C%20Doha%2C%20Qatar",
    "Khalifa International Tennis and Squash Complex, حالة ام الزبد, لخوير, الدوحة, قطر",
    "building-tier (leisure=sports_centre, exact-name hit)",
    "Exact English-name hit; West Bay area per Visit Qatar.",
    failed=[]))
finish(r,
    ["room_assignment", "availability", "event_window", "final_quote", "cost_unknown",
     "booking_terms", "screen", "wifi", "accessibility", "other_material", "capacity", "location"],
    [
        "Confirm with the Qatar Tennis Federation (the operator) which space — a corporate box, the VIP tent, or a function room — can host 50 attendees seated for a 12-hour CoE event in 2027; the box range tops out AT 50 per the aggregator.",
        "Confirm 2027 availability; note the WTA (7-13 Feb) and ATP (15-20 Feb) weeks per the event pack — no booking calendar is published.",
        "Confirm the access window (earliest access / latest vacate) for a continuous 12-hour booking; no hire window published.",
        "Request a written quote from the operator; no rate is published on any captured page (the aggregator only routes enquiries).",
        "Confirm the cost for a 50-person, 12-hour booking in QAR; recorded unpublished: no price text on captured pages.",
        "Confirm deposit, cancellation and insurance terms; none published.",
        "Confirm screen/AV, PA/microphones and recording per space; no technical specification published.",
        "Confirm Wi-Fi availability and bandwidth; no statement published.",
        "Confirm step-free access and lift access; no accessibility statement published.",
        "Confirm the alcohol policy and licence route; no statement published (Qatar event-licence question).",
        "Confirm the seated capacity of the assigned space for exactly 50 attendees with the operator — the 10-50 box figure is aggregator-sourced and unconfirmed.",
        "Confirm a direct contact route and street address — no operator website, phone or email was found on captured pages.",
    ],
    {"name": "supported", "address": "conditional", "neighbourhood": "supported",
     "website": "unknown", "contact_route": "conditional", "open_status": "supported",
     "rooms_available": "conditional", "capacity_50_seated": "conditional",
     "capacity_50_standing": "conditional", "capacity_basis": "conditional",
     "min_spend_or_numbers": "unknown", "published_rates": "unknown",
     "packages_included": "conditional", "deposit_terms": "unknown",
     "av_screen": "unknown", "pa_mics": "unknown", "recording_streaming": "unknown",
     "wifi": "unknown", "power": "unknown",
     "catering_in_house": "conditional", "catering_external": "unknown",
     "bar_liquor": "unknown", "hire_window": "unknown", "transit": "unknown",
     "step_free_lift": "unknown", "parking_loading": "conditional",
     "coordinates": "supported", "photos": "supported"},
    {"address": "Visit Qatar prints the district (West Bay) only; the aggregator prints 'Doha, Zone 62, Qatar'; no street number on captured pages.",
     "website": "No operator website found in searches; the Qatar Tennis Federation operates the complex (per Visit Qatar) but no QTF page for the complex was captured.",
     "contact_route": "Aggregator quote route only (event.clinic 'Ask for a quote'); no operator phone/email printed.",
     "rooms_available": "Room/box figures come from the event.clinic aggregator ('From public sources'), not an operator page.",
     "capacity_50_seated": "Corporate boxes 'typically ranging from 10 to 50 people' — aggregator, tops out at 50, unconfirmed by operator.",
     "capacity_50_standing": "VIP tent 100 / public area 700 — aggregator, unconfirmed.",
     "capacity_basis": "Aggregator-sourced venue_claim; operator confirmation question raised.",
     "min_spend_or_numbers": "No minimum spend or number published.",
     "published_rates": "No rate published; quote-route only. Recorded unpublished with that reason.",
     "packages_included": "Aggregator: boxes 'offer amenities like food and beverage services' — no priced package published.",
     "deposit_terms": "None published.",
     "av_screen": "No AV specification published.",
     "pa_mics": "No statement.",
     "recording_streaming": "Aggregator media centre 'broadcasting equipment' — tournament infrastructure, not event recording; unconfirmed.",
     "wifi": "No statement.",
     "power": "No statement.",
     "catering_in_house": "Aggregator food court + VIP tent F&B; not operator-confirmed; external policy not addressed.",
     "catering_external": "Not addressed.",
     "bar_liquor": "No statement; licence route question raised.",
     "hire_window": "No hire window published.",
     "transit": "No station/transit statement on captured pages.",
     "step_free_lift": "No accessibility statement published.",
     "parking_loading": "Aggregator 'ample parking space' — unconfirmed, no count.",
     "photos": "Visit Qatar attraction image + aggregator photo; no operator gallery exists on captured pages."})
RECORDS.append(r)

# ---------------------------------------------------------------- 6. Doha Golf Club
DG = "https://www.dohagolfclub.com/"
DG_T = "Home :: Doha Golf Club (dohagolfclub.com, fetched 2026-12-12)"
DGE = "https://www.dohagolfclub.com/corporate_events_and_team_building"
DGE_T = "Events & Team Building :: Doha Golf Club (dohagolfclub.com, fetched 2026-12-12)"
DGW = "https://www.dohagolfclub.com/weddings"
DGW_T = "Weddings :: Doha Golf Club (dohagolfclub.com, fetched 2026-12-12)"
CV = "https://www.cvent.com/venues/doha/golf-course/doha-golf-club/venue-7b994846-b00a-4488-a1a9-d77f6597334f"
CV_T = "Doha Golf Club - Cvent (aggregator, fetched 2026-12-12 via jina reader)"

r = base(
    "Doha Golf Club",
    address="Golf Course Street, West Bay Lagoon, Doha, State of Qatar, P.O.Box 13530",
    capacity_comfortable=0, capacity_basis="unknown",
    screen_status="unknown", wifi_status="unknown",
    catering_policy="in_house_available", recording_suitability="unknown",
    booking_url=DGE,
    source_url=DGE, source_title=DGE_T,
    latitude=25.3827542, longitude=51.5085083,
)
r["evidence"]["claims"] = [
    claim("address", "Printed club address and contacts",
          "Golf Course Street, West Bay Lagoon, Doha, State of Qatar P.O.Box 13530 Call: +974 4496 0777 Whatsapp: 974 44960777 Email: info@dohagolfclub.com",
          DGE, DGE_T, "captures/venues/golf/golf_corporate_events.txt"),
    claim("rooms_available", "Corporate golf days and tournaments",
          "Doha Golf Club can host amazing golf days and tournaments for your company - it is an ideal way to entertain existing and potential clients.",
          DGE, DGE_T, "captures/venues/golf/golf_corporate_events.txt"),
    claim("rooms_available", "Team-building/meeting events with catering",
          "Doha Golf Club is the perfect location for team-building events including golf tuition, meetings and/or networking events. Rest assured all golf and catering needs will be taken care of.",
          DGE, DGE_T, "captures/venues/golf/golf_corporate_events.txt"),
    claim("contact_route", "Events enquiry email",
          "If you would like to enquire about any events at the club, please contact us at events@dohagolfclub.com",
          DGE, DGE_T, "captures/venues/golf/golf_corporate_events.txt"),
    claim("rooms_available", "Doha Sports Park within the club (multi-sports venue, new Clubhouse, 3 floodlit pitches)",
          "In addition to all things golf, we have a fantastic addition to the venue, the Doha Sports Park, where we can cater for team building events, weddings and concerts.",
          DGE, DGE_T, "captures/venues/golf/golf_corporate_events.txt"),
    claim("bar_liquor", "Beer garden at the Doha Sports Park Clubhouse (operator-published)",
          "wonderful new Clubhouse, serving food & drink, with a beer garden in front",
          DGE, DGE_T, "captures/venues/golf/golf_corporate_events.txt"),
    claim("catering_in_house", "F&B run by Mayfair Hospitality for the club",
          "Our Food & Beverage operation is run by Mayfair Hospitality on behalf of the golf club.",
          DG, DG_T, "captures/venues/golf/golf_home.txt"),
    claim("catering_in_house", "Clubhouse open to non-members",
          "The clubhouse provides comfortable facilities in a very relaxed and welcoming atmosphere and is open to both Members and Non-Members.",
          DG, DG_T, "captures/venues/golf/golf_home.txt"),
    claim("contact_route", "Events team phone (weddings page)",
          "Please contact our Events Team on +974 4496 0715, or send an email to events@dohagolfclub.com",
          DGW, DGW_T, "captures/venues/golf/golf_weddings.txt"),
    claim("capacity_50_seated", "Aggregator (Cvent): minimum total meeting-room capacity 1,500; 1 meeting room",
          "The minimum total meeting room capacity is 1,500 people.",
          CV, CV_T, "captures/venues/golf/golf_cvent_jina.txt"),
    claim("av_screen", "Aggregator (Cvent): AV not listed",
          "State-of-the-art conference and banqueting facilities are available, but specific A/V equipment is not listed.",
          CV, CV_T, "captures/venues/golf/golf_cvent_jina.txt"),
    claim("catering_external", "Aggregator (Cvent): outside catering not specified",
          "Onsite catering is available, but outside catering is not specified.",
          CV, CV_T, "captures/venues/golf/golf_cvent_jina.txt"),
    claim("parking_loading", "Aggregator (Cvent): paid parking, no count",
          "Paid parking is available, but the number of parking spots is not provided.",
          CV, CV_T, "captures/venues/golf/golf_cvent_jina.txt"),
]
r["evidence"].update({
    "venue_status": "open",
    "venue_status_note": "Open. dohagolfclub.com live (HTTP 200 home/corporate/weddings captured 2026-12-12); the club hosts the Qatar Masters (DP World Tour) per the event pack (doha-ev-qm-2027, 3-6 Feb 2027).",
    "slug": "doha-golf-club",
    "neighbourhood": "West Bay Lagoon, Doha",
    "website": DG,
    "contact_route": "+974 4496 0777 (club); WhatsApp 974 44960777; info@dohagolfclub.com; events team +974 4496 0715 / events@dohagolfclub.com; enquiry form on the corporate-events and weddings pages",
    "address_note": "Street address printed by the club: Golf Course Street, West Bay Lagoon, Doha, P.O.Box 13530.",
    "capacity_note": "No room capacity published on operator pages. The Cvent aggregator prints 'The minimum total meeting room capacity is 1,500 people' and 'There is 1 meeting room' (odd, aggregator-sourced, unconfirmed). For 50 pax: the club's event types (team building, meetings, networking, concerts at Doha Sports Park) imply meeting spaces, but no seated figure is published — capacity unknown with questions. capacity_comfortable=0 per the no-published-figure convention.",
    "commercial_note": "No rates published: Cvent prints 'Wedding pricing is not specified' and 'Daily venue rental pricing is not specified'; the operator routes enquiries to the events team. Recorded unpublished with that reason.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "Cvent: 'specific A/V equipment is not listed'; no operator specification."},
        "pa_mics": {"status": "unknown", "evidence": "No statement."},
        "recording_streaming": {"status": "unknown", "evidence": "No statement."},
        "wifi": {"status": "unknown", "evidence": "No statement."},
        "power": {"status": "unknown", "evidence": "No statement."}},
    "catering_alcohol_note": "In-house catering confirmed by the operator ('all golf and catering needs will be taken care of'; Mayfair Hospitality runs F&B; Sports Park Clubhouse serves food & drink). External catering: Cvent 'not specified'. Alcohol: the Doha Sports Park Clubhouse has 'a beer garden in front' (operator-published beer service); the main club's alcohol policy and licence basis are not published — question raised (Qatar event-licence question; a beer garden is never a yes for a main-club event without a licence statement).",
    "access_note": "No hire window, transit or step-free statement on operator pages. Cvent: 'Wheelchair accessibility is not specified'; paid parking available, no count.",
    "photo_candidates": [
        photo("https://www.dohagolfclub.com/images/thumbs/sites/doha/Jintu/940x0/1/DGC%20Corporate%20Event.jpg", DGE, "captures/venues/golf/golf_corporate_events.html", "corporate-event image on the operator's events page (site asset CDN)"),
        photo("https://doha.designmode.intelligentgolf.co.uk/images/thumbs/sites/doha/2023%20Redesign/940x0/1/carousel-events.jpg", DGE, "captures/venues/golf/golf_corporate_events.html", "events carousel image (site asset CDN)"),
        photo("https://doha.designmode.intelligentgolf.co.uk/images/thumbs/sites/doha/2023%20Redesign/940x0/1/carousel-champ.jpg", DGE, "captures/venues/golf/golf_corporate_events.html", "championship-course carousel image"),
        photo("https://doha.designmode.intelligentgolf.co.uk/images/thumbs/sites/doha/2023%20Redesign/940x0/1/carousel-academy.jpg", DGE, "captures/venues/golf/golf_corporate_events.html", "academy-course carousel image"),
        photo("https://doha.designmode.intelligentgolf.co.uk/images/thumbs/sites/doha/2023%20Redesign/1001x0/1/home-inner-1.jpg", DG, "captures/venues/golf/golf_home.html", "clubhouse interior image on the home page"),
        photo("https://doha.designmode.intelligentgolf.co.uk/images/thumbs/sites/doha/2023%20Redesign/2000x0/1/home-large.jpg", DG, "captures/venues/golf/golf_home.html", "course view image on the home page"),
    ],
    "photo_note": "Six candidate images from the operator's own site (intelligentgolf CDN assets referenced by dohagolfclub.com pages). No image URL invented from a filename pattern; nothing downloaded beyond the capture pages. Room-level identification: none of the images is captioned with a room name — the photo card should treat them as venue imagery, not room imagery.",
    "rights_basis": "operator page (dohagolfclub.com), captured this card",
    "observed_facts": "Doha Golf Club is a private golf club in West Bay Lagoon (est. 1998 per the site) hosting corporate events, team building, weddings and concerts, with a new Doha Sports Park venue inside the club (Clubhouse with beer garden, 3 floodlit pitches). F&B is run by Mayfair Hospitality and open to non-members. No capacity, rate, AV, Wi-Fi, hire-window or accessibility figures are published on operator pages; the Cvent aggregator adds unconfirmed Q&A text.",
    "inference": "For a 50-person, 12-hour CoE event, the club's published event types (meetings, team building, concerts) suggest suitable spaces, but no published capacity confirms 50 seated; the Doha Sports Park Clubhouse (beer garden) is the only published F&B/bar fact. Everything commercial and technical is unknown with questions.",
    "decision_checks": "Reviewer: re-fetch https://www.dohagolfclub.com/corporate_events_and_team_building and confirm no capacity/rate is published; confirm the beer-garden quote is operator text (not aggregator).",
    "candidate_source": {"lead_venue": "Doha Golf Club, Doha",
                         "lead_event": "doha-ev-qm-2027 (Qatar Masters 2027)",
                         "source": EVENTS_LEAD_SOURCE},
})
r["evidence"].update(geo_entry(
    "https://nominatim.openstreetmap.org/search?format=json&limit=3&q=Doha%20Golf%20Club%2C%20Doha%2C%20Qatar",
    "نادي الدوحة للجولف, نادي الدوحة للجولف, شارع 800, الدوحة, الضعاين, قطر",
    "building-tier (leisure=golf_course, exact-name hit)",
    "Arabic name translates to 'Doha Golf Club'; الضعاين (Al Paayin) / West Bay Lagoon area matches the club's printed address.",
    failed=[]))
finish(r,
    ["room_assignment", "availability", "event_window", "final_quote", "cost_unknown",
     "booking_terms", "screen", "wifi", "accessibility", "other_material", "capacity"],
    [
        "Confirm which space (clubhouse, Doha Sports Park Clubhouse, or a meeting room) can host 50 attendees seated for a 12-hour CoE event in 2027; the operator publishes no room inventory or capacities.",
        "Confirm 2027 availability; note the Qatar Masters week (3-6 Feb 2027) per the event pack — no booking calendar is published.",
        "Confirm the access window (earliest access / latest vacate) for a continuous 12-hour booking; no hire window published.",
        "Request a written quote from the events team (+974 4496 0715 / events@dohagolfclub.com); no rate is published.",
        "Confirm the cost for a 50-person, 12-hour booking in QAR; recorded unpublished: no price text on captured pages (Cvent: 'Daily venue rental pricing is not specified').",
        "Confirm deposit, cancellation and insurance terms; none published.",
        "Confirm screen/AV and PA/microphones per space; Cvent: 'specific A/V equipment is not listed'.",
        "Confirm Wi-Fi availability and bandwidth; no statement published.",
        "Confirm step-free access and lift access; Cvent: 'Wheelchair accessibility is not specified'.",
        "Confirm the alcohol policy and licence route: the Doha Sports Park Clubhouse publishes a beer garden, but the main club's licence basis is not published — a beer garden is never a yes for a main-club event without a licence statement.",
        "Confirm the seated capacity for exactly 50 attendees with the operator; the Cvent 'minimum total meeting room capacity is 1,500 people' / '1 meeting room' is aggregator-sourced and unconfirmed.",
    ],
    {"name": "supported", "address": "supported", "neighbourhood": "supported",
     "website": "supported", "contact_route": "supported", "open_status": "supported",
     "rooms_available": "conditional", "capacity_50_seated": "unknown",
     "capacity_50_standing": "unknown", "capacity_basis": "unknown",
     "min_spend_or_numbers": "unknown", "published_rates": "unknown",
     "packages_included": "conditional", "deposit_terms": "unknown",
     "av_screen": "unknown", "pa_mics": "unknown", "recording_streaming": "unknown",
     "wifi": "unknown", "power": "unknown",
     "catering_in_house": "supported", "catering_external": "conditional",
     "bar_liquor": "conditional", "hire_window": "unknown", "transit": "unknown",
     "step_free_lift": "unknown", "parking_loading": "conditional",
     "coordinates": "supported", "photos": "supported"},
    {"rooms_available": "Operator publishes event types (golf days, team building, meetings, weddings, concerts) and the Doha Sports Park, but no room inventory; Cvent aggregator prints '1 meeting room' (unconfirmed).",
     "capacity_50_seated": "No seated capacity published on operator pages; Cvent 'minimum total meeting room capacity is 1,500 people' is aggregator-sourced and unconfirmed.",
     "capacity_50_standing": "No standing capacity published.",
     "capacity_basis": "No published figure to base.",
     "min_spend_or_numbers": "No minimum spend or number published.",
     "published_rates": "No rate published; events-team quote route only. Recorded unpublished with that reason.",
     "packages_included": "'all golf and catering needs will be taken care of' (operator) + Cvent 'Banqueting professionals provide assistance' — service language, not priced inclusions.",
     "deposit_terms": "None published.",
     "av_screen": "Cvent: 'specific A/V equipment is not listed'; no operator specification.",
     "pa_mics": "No statement.",
     "recording_streaming": "No statement.",
     "wifi": "No statement.",
     "power": "No statement.",
     "catering_in_house": "Operator confirms in-house catering (Mayfair Hospitality F&B; Sports Park Clubhouse serves food & drink).",
     "catering_external": "Cvent: 'outside catering is not specified' — conditional; operator never addresses it.",
     "bar_liquor": "Operator publishes a beer garden at the Doha Sports Park Clubhouse; main-club alcohol policy and licence basis unpublished — question raised.",
     "hire_window": "No hire window published.",
     "transit": "No station/transit statement on captured pages.",
     "step_free_lift": "Cvent: 'Wheelchair accessibility is not specified'; no operator statement.",
     "parking_loading": "Cvent: 'Paid parking is available, but the number of parking spots is not provided' — aggregator, unconfirmed."})
RECORDS.append(r)

# ---------------------------------------------------------------- 7. Old Doha Port
ODP = "https://www.odp.qa/"
ODP_T = "Home | Old Doha Port (odp.qa, fetched 2026-12-12)"
ODPE = "https://www.odp.qa/events"
ODPE_T = "Events | Old Doha Port (odp.qa, fetched 2026-12-12)"
QMHE2 = "https://qm.org.qa/en/host-your-event/"
QMHE2_T = "Venue Hire Corporate & Private Events - Qatar Museums (qm.org.qa, fetched 2026-12-12)"
MIAP = "https://qm.org.qa/en/host-your-event/mia-park-venue-hire/"
MIAP_T = "MIA Park Venue Hire - Qatar Museums (qm.org.qa, fetched 2026-12-12)"
NMOR = "https://nmoq.org.qa/en/about-us/venue-rentals/"
NMOR_T = "Host Your Event - NMOQ (nmoq.org.qa, fetched 2026-12-12)"

r = base(
    "Old Doha Port",
    address="Old Doha Port Corniche Street | PO Box 4032 Doha, Qatar",
    capacity_comfortable=0, capacity_basis="unknown",
    screen_status="unknown", wifi_status="unknown",
    catering_policy="unknown", recording_suitability="unknown",
    booking_url=None,
    source_url=ODP, source_title=ODP_T,
    latitude=25.2936506, longitude=51.5456440,
)
r["evidence"]["claims"] = [
    claim("address", "Printed footer address and phone",
          "Old Doha Port Corniche Street | PO Box 4032 Doha, Qatar Contact +974 40 300 730",
          ODP, ODP_T, "captures/venues/old-doha-port/odp_home.txt"),
    claim("rooms_available", "Marine-inspired lifestyle and tourist destination (no hireable room inventory published)",
          "Old Doha Port is a centrally located, easily accessible, marine-inspired lifestyle and tourist destination",
          ODP, ODP_T, "captures/venues/old-doha-port/odp_home.txt"),
    claim("scale", "100+ retail outlets, 50+ F&B experiences, 450+ berths",
          "100+ Retail Outlets",
          ODP, ODP_T, "captures/venues/old-doha-port/odp_home.txt"),
    claim("catering_in_house", "50+ F&B experiences at destination level (not an event catering policy)",
          "50+ F&B Experiences",
          ODP, ODP_T, "captures/venues/old-doha-port/odp_home.txt"),
    claim("season_note", "Winter season programming",
          "As winter arrives, Old Doha Port welcomes you to a season full of experiences you love by the waterfront.",
          ODP, ODP_T, "captures/venues/old-doha-port/odp_home.txt"),
    claim("context_qm_venue_hire", "Qatar Museums runs venue hire across Doha venues (context, not ODP-specific)",
          "Our museums and galleries across the city boast impressive architecture and some of Qatar’s most sought-after locations. From spacious places to intimate settings, our venues are perfect for a range of corporate events and private functions.",
          QMHE2, QMHE2_T, "captures/venues/old-doha-port/qm_host_your_event.txt"),
    claim("context_qm_venue_hire", "QM hires subject to availability and prior approval",
          "All QM venue hires are subject to availability and prior approval.",
          QMHE2, QMHE2_T, "captures/venues/old-doha-port/qm_host_your_event.txt"),
    claim("context_mia_park", "MIA Park: over 20,000 guests, seven days a week (corniche, not ODP)",
          "Capacity: Over 20,000 guests Availability: Seven days a week",
          MIAP, MIAP_T, "captures/venues/old-doha-port/qm_mia_park.txt"),
    claim("context_nmo", "NMO: seated 200 / standing 2,000 'or anything in between' (Museum Park Street, not ODP)",
          "Whether it’s a seated event for 200 guests, a standing reception for 2,000 guests, or anything in between, the National Museum of Qatar has a space that can accommodate your next event.",
          NMOR, NMOR_T, "captures/venues/old-doha-port/nmo_venue_rentals.txt"),
]
r["evidence"].update({
    "venue_status": "open",
    "venue_status_note": "Open. odp.qa live (HTTP 200 home + events captured 2026-12-12); seasonal programming (Al Mina Market 1 December 2026 - 31 March 2027) and Qatar Boat Show 2026 listed; IRONMAN 70.3 Doha 2027 (18-20 Mar) per the event pack (doha-ev-ironman-2027).",
    "slug": "old-doha-port",
    "neighbourhood": "Corniche Street, Doha (printed address)",
    "website": ODP,
    "contact_route": "+974 40 300 730 (printed footer); website 'Contact Us' and 'Get in touch' routes; no booking page published",
    "address_note": "Printed footer: 'Old Doha Port Corniche Street | PO Box 4032 Doha, Qatar'. No venue-level entrance or hire office address published.",
    "capacity_note": "No hireable room inventory or capacity published on captured pages. Old Doha Port is a public waterfront destination (marina, retail, F&B, parks, cruise terminal) — the IRONMAN 70.3 2027 lead venue per the event pack. For 50 pax: no published space fits; capacity unknown with questions. Qatar Museums venue hire (MIA Park 20,000+; NMO 200 seated/2,000 standing) is city-wide context captured for the record, not ODP-specific.",
    "commercial_note": "No rates, packages, deposit or cancellation terms published; contact route is the printed phone. Recorded unpublished: no price text on captured pages.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "No specification published."},
        "pa_mics": {"status": "unknown", "evidence": "No statement."},
        "recording_streaming": {"status": "unknown", "evidence": "No statement."},
        "wifi": {"status": "unknown", "evidence": "No statement."},
        "power": {"status": "unknown", "evidence": "No statement."}},
    "catering_alcohol_note": "Destination-level F&B ('50+ F&B Experiences') is not an event catering policy; catering_in_house unknown. Alcohol not addressed — licence route question raised.",
    "access_note": "No hire window, transit, step-free or parking statement on captured pages ('centrally located, easily accessible' is general marketing, not a locator). No booking page; contact via phone.",
    "photo_candidates": [
        photo("https://www.odp.qa/sites/default/files/2024-11/ODP_Terminal.jpg", ODP, "captures/venues/old-doha-port/odp_home.html", "cruise terminal image on the operator home page"),
        photo("https://www.odp.qa/sites/default/files/2026-12/Winter%20Campaign_website%20image.jpg", ODP, "captures/venues/old-doha-port/odp_home.html", "winter campaign image on the operator home page"),
        photo("https://www.odp.qa/sites/default/files/2026-09/Fireworks---1_0.jpg", ODP, "captures/venues/old-doha-port/odp_home.html", "event/fireworks image on the operator home page"),
        photo("https://www.odp.qa/sites/default/files/2025-01/Recreation%202.png", ODP, "captures/venues/old-doha-port/odp_home.html", "parks & recreational areas image"),
        photo("https://www.odp.qa/sites/default/files/2025-01/Berths%202_1.png", ODP, "captures/venues/old-doha-port/odp_home.html", "marina berths image"),
        photo("https://www.odp.qa/sites/default/files/2024-11/ODP-containers-yard.jpg", ODP, "captures/venues/old-doha-port/odp_home.html", "containers-yard destination image"),
    ],
    "photo_note": "Six candidate images from the operator's home page (relative URLs resolved against www.odp.qa). Destination imagery, not room imagery — no room is identified in any caption. No image URL invented from a filename pattern; nothing downloaded beyond the capture pages.",
    "rights_basis": "operator page (odp.qa), captured this card",
    "observed_facts": "Old Doha Port is a regenerated waterfront destination (marina with 450+ berths, 100+ retail outlets, 50+ F&B experiences, parks, cruise terminal with Minakom 24/7 immigration). It hosts seasonal markets, the Qatar Boat Show and (per the event pack) IRONMAN 70.3 Doha 2027. The site publishes no venue-hire inventory, no capacities, no rates and no technical specifications; the contact route is a phone number.",
    "inference": "For a 50-person, 12-hour CoE event, Old Doha Port publishes no bookable room — the realistic path is an organiser enquiry (+974 40 300 730) or a nearby Qatar Museums venue (MIA Park/NMO, context captured). Everything beyond identity/coordinates/status is unknown with questions.",
    "decision_checks": "Reviewer: re-fetch https://www.odp.qa/ and https://www.odp.qa/events; confirm no hireable-room inventory, capacity or rate is published; confirm the QM/NMO/MIA-Park claims are context only.",
    "candidate_source": {"lead_venue": "Old Doha Port, Doha",
                         "lead_event": "doha-ev-ironman-2027 (IRONMAN 70.3 Doha 2027)",
                         "source": EVENTS_LEAD_SOURCE},
})
r["evidence"].update(geo_entry(
    "https://nominatim.openstreetmap.org/search?format=json&limit=3&q=Doha%20Port%20Qatar",
    "ميناء الدوحة, الدوحة, قطر",
    "district-tier proxy (administrative area 'Doha Port')",
    "The hit is the administrative area 'ميناء الدوحة' (Doha Port); no OSM way for 'Old Doha Port' specifically. Query 'Old Doha Port' (v3/v4) returned empty — failed lookups recorded.",
    failed=["nominatim_old-doha-port.json (query 'Old Doha Port, Doha, Qatar') returned empty",
            "nominatim_old-doha-port_v3.json (query 'Old Doha Port') returned empty"]))
finish(r,
    ["room_assignment", "availability", "event_window", "final_quote", "cost_unknown",
     "booking_terms", "screen", "wifi", "accessibility", "other_material", "capacity", "location"],
    [
        "Confirm with the port operator (+974 40 300 730) whether any space (marina terminal, hospitality venue, F&B premises) can be hired for 50 attendees seated for a 12-hour CoE event in 2027; no room inventory is published.",
        "Confirm 2027 availability; note IRONMAN 70.3 Doha (18-20 Mar 2027) and the Al Mina Market season (1 Dec 2026 - 31 Mar 2027) per captured pages — no booking calendar is published.",
        "Confirm the access window (earliest access / latest vacate); no hire window published.",
        "Request a written quote; no rate is published on captured pages.",
        "Confirm the cost for a 50-person, 12-hour booking in QAR; recorded unpublished: no price text on captured pages.",
        "Confirm deposit, cancellation and insurance terms; none published.",
        "Confirm screen/AV and PA/microphone specification per space; no specification published.",
        "Confirm Wi-Fi availability and bandwidth per space; no statement published.",
        "Confirm step-free access and lift access; no accessibility statement published.",
        "Confirm the alcohol policy and licence route; no statement published (Qatar event-licence question).",
        "Confirm whether a 50-person seated configuration exists at any published space; the destination publishes capacities only at scale (450+ berths, 100+ outlets).",
        "Confirm the exact hire entrance/address (the printed address is the port district; coordinates are an administrative-area proxy) and whether Qatar Museums venues (MIA Park, NMO — context captured) are the realistic hire route instead of the port operator.",
    ],
    {"name": "supported", "address": "supported", "neighbourhood": "supported",
     "website": "supported", "contact_route": "supported", "open_status": "supported",
     "rooms_available": "unknown", "capacity_50_seated": "unknown",
     "capacity_50_standing": "unknown", "capacity_basis": "unknown",
     "min_spend_or_numbers": "unknown", "published_rates": "unknown",
     "packages_included": "unknown", "deposit_terms": "unknown",
     "av_screen": "unknown", "pa_mics": "unknown", "recording_streaming": "unknown",
     "wifi": "unknown", "power": "unknown",
     "catering_in_house": "unknown", "catering_external": "unknown",
     "bar_liquor": "unknown", "hire_window": "unknown", "transit": "unknown",
     "step_free_lift": "unknown", "parking_loading": "unknown",
     "coordinates": "conditional", "photos": "supported"},
    {"rooms_available": "No hireable-room inventory published; the port is a public destination (marina/retail/F&B/parks/cruise terminal).",
     "capacity_50_seated": "No seated capacity published for any bookable space.",
     "capacity_50_standing": "No standing capacity published.",
     "capacity_basis": "No published figure to base.",
     "min_spend_or_numbers": "None published.",
     "published_rates": "No rate published; phone contact route only. Recorded unpublished with that reason.",
     "packages_included": "None published.",
     "deposit_terms": "None published.",
     "av_screen": "No specification published.",
     "pa_mics": "No statement.",
     "recording_streaming": "No statement.",
     "wifi": "No statement.",
     "power": "No statement.",
     "catering_in_house": "'50+ F&B Experiences' is destination-level, not an event catering policy.",
     "catering_external": "Not addressed.",
     "bar_liquor": "No statement; licence route question raised.",
     "hire_window": "No hire window published.",
     "transit": "'centrally located, easily accessible' is general marketing, not a locator; no station published.",
     "step_free_lift": "No accessibility statement published.",
     "parking_loading": "No parking/loading statement on captured pages.",
     "coordinates": "Nominatim hit is the administrative area 'Doha Port'; 'Old Doha Port' queries returned empty (failed lookups recorded).",
     "photos": "Destination imagery only; no room identified in captions."})
RECORDS.append(r)

# ---------------------------------------------------------------- 8. Lusail International Circuit
LIC = "https://lcsc.qa/circuit-and-venue-hire"
LIC_T = "CIRCUIT AND VENUE HIRE | Lusail International Circuit (lcsc.qa, fetched 2026-12-12)"
LICH = "https://lcsc.qa/"
LICH_T = "Home | Lusail International Circuit (lcsc.qa, fetched 2026-12-12)"

r = base(
    "Lusail International Circuit",
    address="Lusail International Circuit, Al Wusail, North Relief Road PO Box 23931 Doha, Qatar",
    capacity_comfortable=0, capacity_basis="unknown",
    screen_status="unknown", wifi_status="unknown",
    catering_policy="unknown", recording_suitability="unknown",
    booking_url=LIC,
    opening_hours="8:00 AM - 4:00 PM",
    source_url=LIC, source_title=LIC_T,
    latitude=25.4896575, longitude=51.4528849,
)
r["evidence"]["claims"] = [
    claim("address", "Printed footer address, hours, phone, email",
          "Address Lusail International Circuit, Al Wusail, North Relief Road PO Box 23931 Doha, Qatar Opening Hours 8:00 AM - 4:00 PM Phone +974 4445 9555 Email info@lcsc.qa",
          LIC, LIC_T, "captures/venues/lusail-circuit/lcsc_venue_hire.txt"),
    claim("contact_route", "Booking route via email",
          "For more information or to book your event, contact us at info@lcsc.qa",
          LIC, LIC_T, "captures/venues/lusail-circuit/lcsc_venue_hire.txt"),
    claim("rooms_available", "Grandstands and premium hospitality spaces for corporate functions",
          "The circuit features modern grandstands and premium hospitality spaces, offering versatile areas, state-of-the-art amenities, and professional support to meet your needs.",
          LIC, LIC_T, "captures/venues/lusail-circuit/lcsc_venue_hire.txt"),
    claim("rooms_available", "Published venue areas: VIP areas, villas, press room, pit garages",
          "Press Room: 400 seats",
          LIC, LIC_T, "captures/venues/lusail-circuit/lcsc_venue_hire.txt"),
    claim("rooms_available", "VIP areas and villas counts",
          "VIP Area: 2 Independent VIP areas Villas: 15 Team Villas",
          LIC, LIC_T, "captures/venues/lusail-circuit/lcsc_venue_hire.txt"),
    claim("step_free_lift", "Universal accessibility claim (general marketing)",
          "Our commitment to universal accessibility ensures all visitors can enjoy world-class events comfortably.",
          LIC, LIC_T, "captures/venues/lusail-circuit/lcsc_venue_hire.txt"),
    claim("open_status", "FIA Grade 1 / FIM Grade A circuit; 2027 calendar (MotoGP 12-14 Mar, Qatar 1812 KM 25-27 Mar, F1 3-5 Dec)",
          "Lusail International Circuit (LIC) is Qatar’s premier motorsport and entertainment destination featuring a world-class FIA Grade 1 and FIM Grade A circuit, bespoke hospitality lounges, and state-of-the-art facilities",
          LICH, LICH_T, "captures/venues/lusail-circuit/lcsc_home.txt"),
]
r["evidence"].update({
    "venue_status": "open",
    "venue_status_note": "Open. lcsc.qa live (HTTP 200 home + venue-hire captured 2026-12-12); 2027 race calendar published (MotoGP 12-14 Mar, WEC 25-27 Mar, F1 3-5 Dec — F1 per the event pack doha-ev-f1-2027).",
    "slug": "lusail-circuit",
    "neighbourhood": "Lusail (Al Wusail), Doha — printed address",
    "website": LICH,
    "contact_route": "info@lcsc.qa; +974 4445 9555; 'Contact Us' on the venue-hire page",
    "address_note": "Printed footer address: Lusail International Circuit, Al Wusail, North Relief Road PO Box 23931 Doha, Qatar.",
    "capacity_note": "No 50-person room capacity published. The venue-hire page publishes venue areas: 2 independent VIP areas, 15 villas + team villas, press room 400 seats, 50 pit garages (15x6 m, A/C), medical centre. The home page's 'CORPORATE & TEAM-BUILDING EVENTS (Coming Soon)' section mentions 'modern conference rooms' (search-result snippet of the about page; the about/club/rent article URLs returned HTTP 404 at access time — uncaptured, recorded). For 50 pax: no published room figure; capacity unknown with questions.",
    "commercial_note": "No rates published; booking routes to info@lcsc.qa. Recorded unpublished: no price text on captured pages.",
    "technical_facts": {
        "screen": {"status": "unknown", "evidence": "No AV specification published; 'state-of-the-art amenities' is general language."},
        "pa_mics": {"status": "unknown", "evidence": "No statement."},
        "recording_streaming": {"status": "unknown", "evidence": "Media Centre exists (nav: Filming Request / Interview Request) but no recording statement captured."},
        "wifi": {"status": "unknown", "evidence": "No statement."},
        "power": {"status": "unknown", "evidence": "No statement."}},
    "catering_alcohol_note": "No catering statement on the captured venue-hire page; the club page (404 at access) reportedly offers 'furniture, catering services, event planning and management' (search snippet, uncaptured). Alcohol not addressed — licence route question raised.",
    "access_note": "Printed opening hours 8:00 AM - 4:00 PM (office/visit hours, not a hire window; the circuit hosts night races per 2026 news). No transit, step-free (beyond the marketing claim) or parking statement on captured pages.",
    "photo_candidates": [
        photo("https://i.ytimg.com/vi/4QSA8Fzd644/hqdefault.jpg", LICH, "captures/venues/lusail-circuit/lcsc_home.html", "YouTube video thumbnail embedded on the operator home page"),
        photo("https://i.ytimg.com/vi/KciZ4QwGeK0/hqdefault.jpg", LICH, "captures/venues/lusail-circuit/lcsc_home.html", "YouTube video thumbnail embedded on the operator home page"),
    ],
    "photo_note": "Stated per venue: the captured operator pages expose no still venue photography — only social/video embeds (YouTube thumbnails, TikTok/Instagram/Facebook CDN images). The two YouTube thumbnails are listed as candidates with that note; no image URL invented from a filename pattern; nothing downloaded beyond the capture pages.",
    "rights_basis": "operator page (lcsc.qa), captured this card",
    "observed_facts": "Lusail International Circuit is an FIA Grade 1 / FIM Grade A motorsport venue in Lusail (est. 2004 per the site) hosting F1, MotoGP and WEC, with a 'Circuit and Venue Hire' operation for corporate functions, product launches and conferences. Published areas: grandstands, hospitality spaces, 2 VIP areas, 15 villas, press room (400 seats), pit garages, medical centre. Contact: info@lcsc.qa / +974 4445 9555. Opening hours 8:00 AM - 4:00 PM.",
    "inference": "For a 50-person, 12-hour CoE event, the VIP lounges/villas or the (uncaptured) conference rooms are the plausible spaces, but no published capacity confirms 50 seated; the press room's 400 seats is a spectator-type figure. Cost, AV, Wi-Fi, catering, alcohol, hire window, transit and parking are unpublished — questions raised.",
    "decision_checks": "Reviewer: re-fetch https://lcsc.qa/circuit-and-venue-hire and https://lcsc.qa/; confirm no 50-pax room capacity or rate is published; confirm the 'modern conference rooms' snippet is uncaptured (about/club/rent URLs 404 at access).",
    "candidate_source": {"lead_venue": "Lusail International Circuit, Lusail",
                         "lead_event": "doha-ev-f1-2027 (Formula 1 Qatar Grand Prix 2027)",
                         "source": EVENTS_LEAD_SOURCE},
})
r["evidence"].update(geo_entry(
    "https://nominatim.openstreetmap.org/search?format=json&limit=3&q=Lusail%20International%20Circuit%2C%20Qatar",
    "حلبة لوسيل الدولية, حلبة لوسيل الدولية, شارع زعفران, لوسيل, الضعاين, قطر",
    "building-tier (leisure=sports_centre, exact-name hit)",
    "Arabic name translates to 'Lusail International Circuit'; لوسيل (Lusail) matches the printed address.",
    failed=[]))
finish(r,
    ["room_assignment", "availability", "event_window", "final_quote", "cost_unknown",
     "booking_terms", "screen", "wifi", "accessibility", "other_material", "capacity"],
    [
        "Confirm which space (VIP lounge, villa, press room, or the 'modern conference rooms' announced on the about page) can host 50 attendees seated for a 12-hour CoE event in 2027; no room capacities are published.",
        "Confirm 2027 availability; note the F1 sprint weekend (3-5 Dec 2027) and MotoGP/WEC dates per the site — no booking calendar is published.",
        "Confirm the access window (earliest access / latest vacate); printed opening hours are 8:00 AM - 4:00 PM (office/visit hours), not a hire window.",
        "Request a written quote via info@lcsc.qa / +974 4445 9555; no rate is published.",
        "Confirm the cost for a 50-person, 12-hour booking in QAR; recorded unpublished: no price text on captured pages.",
        "Confirm deposit, cancellation and insurance terms; none published.",
        "Confirm screen/AV, PA/microphones and recording per space; no specification published (media centre exists but is tournament infrastructure).",
        "Confirm Wi-Fi availability and bandwidth; no statement published.",
        "Confirm step-free access and lift access; only the general 'universal accessibility' marketing claim is published.",
        "Confirm the alcohol policy and licence route; no statement published (Qatar event-licence question).",
        "Confirm the seated capacity for exactly 50 attendees with the operator; the press room's 400 seats is a spectator-type figure, not a hireable-room capacity.",
    ],
    {"name": "supported", "address": "supported", "neighbourhood": "supported",
     "website": "supported", "contact_route": "supported", "open_status": "supported",
     "rooms_available": "conditional", "capacity_50_seated": "unknown",
     "capacity_50_standing": "unknown", "capacity_basis": "unknown",
     "min_spend_or_numbers": "unknown", "published_rates": "unknown",
     "packages_included": "conditional", "deposit_terms": "unknown",
     "av_screen": "unknown", "pa_mics": "unknown", "recording_streaming": "unknown",
     "wifi": "unknown", "power": "unknown",
     "catering_in_house": "unknown", "catering_external": "unknown",
     "bar_liquor": "unknown", "hire_window": "conditional", "transit": "unknown",
     "step_free_lift": "conditional", "parking_loading": "unknown",
     "coordinates": "supported", "photos": "conditional"},
    {"rooms_available": "Venue areas published (VIP areas, villas, press room, pit garages) but no room inventory or per-room capacities; the 'modern conference rooms' text is on an uncaptured about page (404 at access).",
     "capacity_50_seated": "No 50-pax room capacity published; press room 400 seats is spectator-type.",
     "capacity_50_standing": "No standing capacity published.",
     "capacity_basis": "No published room figure to base.",
     "min_spend_or_numbers": "None published.",
     "published_rates": "No rate published; email/phone quote route only. Recorded unpublished with that reason.",
     "packages_included": "Hospitality/villa/press-room areas are described, not priced; the club page's 'furniture, catering services, event planning' offer is uncaptured (404).",
     "deposit_terms": "None published.",
     "av_screen": "No specification; 'state-of-the-art amenities' is general language.",
     "pa_mics": "No statement.",
     "recording_streaming": "Media centre nav links exist; no statement captured.",
     "wifi": "No statement.",
     "power": "No statement.",
     "catering_in_house": "No catering statement on the captured venue-hire page.",
     "catering_external": "Not addressed.",
     "bar_liquor": "No statement; licence route question raised.",
     "hire_window": "Printed opening hours 8:00 AM - 4:00 PM are office/visit hours; night races imply later operation, but no hire window is published — conditional.",
     "transit": "No station/transit statement on captured pages.",
     "step_free_lift": "'Our commitment to universal accessibility...' is a general marketing claim, not a locator; question raised.",
     "parking_loading": "No parking/loading statement on the captured venue-hire page ('VIP car park 4th Floor' is on the uncaptured rent page).",
     "photos": "No still venue photography on captured pages; video thumbnails only — stated per venue."})
RECORDS.append(r)

# ---------------------------------------------------------------- 9-12. FIBA arenas
FIBA_BASE = "https://www.fiba.basketball/en/events/fiba-basketball-world-cup-2027/event-guide/venues/"
FIBA_TAIL = " (FIBA Basketball World Cup Qatar 2027 venue guide, fiba.basketball, fetched 2026-12-12)"

def arena_rec(name, slug, addr, hood, site_url, site_title, cap_quote, cap_value,
              desc_quote, desc_value, cap_url, cap_title, cap_capture,
              desc_url, desc_title, desc_capture,
              lat, lon, geo_url, geo_disp, geo_tier, geo_note,
              geo_failed, photos, photo_note, rights, status_note, inference, checks,
              lead_venue, lead_event, coord_status="supported", photos_status="supported"):
    r = base(
        name, address=addr,
        capacity_comfortable=0, capacity_basis="unknown",
        screen_status="unknown", wifi_status="unknown",
        catering_policy="unknown", recording_suitability="unknown",
        booking_url=None,
        source_url=site_url, source_title=site_title,
        latitude=lat, longitude=lon,
    )
    r["evidence"]["claims"] = [
        claim("capacity_basis", cap_value, cap_quote, cap_url, cap_title, cap_capture),
        claim("rooms_available", desc_value, desc_quote, desc_url, desc_title, desc_capture),
    ]
    r["evidence"].update({
        "venue_status": "open",
        "venue_status_note": status_note,
        "slug": slug,
        "neighbourhood": hood,
        "website": site_url + " (no standalone operator site found; contact route question raised)",
        "contact_route": "None printed on captured pages; FIBA venue guide and federation/organiser pages carry no hire contact — question raised.",
        "address_note": "City/district printed by FIBA/QFA pages; no street number published. " + geo_note,
        "capacity_note": "Published capacity is a spectator figure, not a room-hire capacity: " + cap_value + ". No hireable room inventory is published on captured pages — capacity_50 unknown with questions.",
        "capacity_public_stated": [{"space": name, "capacity": cap_value,
                                    "capture": cap_capture,
                                    "locator": "venue guide capacity line"}],
        "commercial_note": "No rates, packages, deposit or cancellation terms published; no booking route on captured pages. Recorded unpublished: no price text.",
        "technical_facts": {
            "screen": {"status": "unknown", "evidence": "No specification published."},
            "pa_mics": {"status": "unknown", "evidence": "No statement."},
            "recording_streaming": {"status": "unknown", "evidence": "No statement."},
            "wifi": {"status": "unknown", "evidence": "No statement."},
            "power": {"status": "unknown", "evidence": "No statement."}},
        "catering_alcohol_note": "No catering or alcohol statement on captured pages; licence route question raised.",
        "access_note": "No hire window, transit, step-free or parking statement on captured pages.",
        "photo_candidates": photos,
        "photo_note": photo_note,
        "rights_basis": rights,
        "observed_facts": desc_value + " Spectator capacity: " + cap_value + ".",
        "inference": inference,
        "decision_checks": checks,
        "candidate_source": {"lead_venue": lead_venue, "lead_event": lead_event,
                             "source": EVENTS_LEAD_SOURCE},
    })
    r["evidence"].update(geo_entry(geo_url, geo_disp, geo_tier, geo_note, failed=geo_failed))
    kinds = ["room_assignment", "availability", "event_window", "final_quote",
             "cost_unknown", "booking_terms", "screen", "wifi", "accessibility",
             "other_material", "capacity", "location"]
    questions = [
        "Confirm with the venue operator whether any hireable room (VIP/function room) can host 50 attendees seated for a 12-hour CoE event in 2027; the published capacity is a spectator figure only.",
        "Confirm 2027 availability; the FIBA Basketball World Cup Qatar 2027 runs 27 Aug - 12 Sep 2027 (group phase at this venue per the FIBA guide) — no booking calendar is published.",
        "Confirm the access window (earliest access / latest vacate) for a continuous 12-hour booking; no hire window published.",
        "Request a written quote; no rate is published on captured pages and no booking route is printed.",
        "Confirm the cost for a 50-person, 12-hour booking in QAR; recorded unpublished: no price text on captured pages.",
        "Confirm deposit, cancellation and insurance terms; none published.",
        "Confirm the screen/AV and PA/microphone specification per room; no specification published.",
        "Confirm Wi-Fi availability and bandwidth per room; no statement published.",
        "Confirm step-free access and lift access; no accessibility statement published.",
        "Confirm the alcohol policy and licence route; no statement published (Qatar event-licence question).",
        "Confirm whether any room exists at all for a non-spectator event; the spectator capacity is not room capacity.",
        "Confirm the exact street address/entrance and a direct contact route (phone/email) — no street number or contact is published on captured pages; coordinates come from Nominatim" + (" (proxy anchor hit — see geo note)" if coord_status == "conditional" else "") + ".",
    ]
    audit = {"name": "supported", "address": "conditional", "neighbourhood": "supported",
             "website": "conditional", "contact_route": "unknown", "open_status": "supported",
             "rooms_available": "unknown", "capacity_50_seated": "unknown",
             "capacity_50_standing": "unknown", "capacity_basis": "unknown",
             "min_spend_or_numbers": "unknown", "published_rates": "unknown",
             "packages_included": "unknown", "deposit_terms": "unknown",
             "av_screen": "unknown", "pa_mics": "unknown", "recording_streaming": "unknown",
             "wifi": "unknown", "power": "unknown",
             "catering_in_house": "unknown", "catering_external": "unknown",
             "bar_liquor": "unknown", "hire_window": "unknown", "transit": "unknown",
             "step_free_lift": "unknown", "parking_loading": "unknown",
             "coordinates": coord_status, "photos": photos_status}
    notes = {
        "address": "City/district printed by FIBA/QFA; no street number on captured pages.",
        "website": "Only the federation/organiser venue page was found; no standalone operator site.",
        "contact_route": "No phone/email printed on captured pages.",
        "rooms_available": "No hireable-room inventory published; spectator venue only.",
        "capacity_50_seated": "Spectator capacity published; no seated room figure.",
        "capacity_50_standing": "No standing room figure published.",
        "capacity_basis": "Published figure is spectators, not a room basis.",
        "min_spend_or_numbers": "None published.",
        "published_rates": "No rate published. Recorded unpublished with that reason.",
        "packages_included": "None published.",
        "deposit_terms": "None published.",
        "av_screen": "No specification published.",
        "pa_mics": "No statement.",
        "recording_streaming": "No statement.",
        "wifi": "No statement.",
        "power": "No statement.",
        "catering_in_house": "No statement.",
        "catering_external": "Not addressed.",
        "bar_liquor": "No statement; licence route question raised.",
        "hire_window": "No hire window published.",
        "transit": "No station/transit statement on captured pages.",
        "step_free_lift": "No accessibility statement published.",
        "parking_loading": "No parking/loading statement on captured pages.",
        "coordinates": geo_note,
        "photos": photo_note,
    }
    finish(r, kinds, questions, audit, notes)
    return r

RECORDS.append(arena_rec(
    "Al Janoub Arena (Al Janoub Stadium)", "al-janoub",
    "Al Wakrah city, Qatar (QFA: 'Located in Al Wakrah city'; Nominatim: شارع 531, الوكرة)",
    "Al Wakrah, Qatar (FIBA/QFA pages; Nominatim display: الوكرة)",
    "https://www.qfa.qa/en/stadium-venue/al-janoub-stadium",
    "Al Janoub Stadium - Qatar Football Association (qfa.qa, fetched 2026-12-12)",
    "Capacity: 8,200 seats",
    "8,200 seats for FIBA WC 2027 (roof closed); 44,325 currently",
    "Located in Al Wakrah city. The first FIFA World Cup stadium to be built entirely from scratch, featuring a unique design, it hosted important matches during the 2022 World Cup and other major events. Total Seating Capacity: 44,325",
    "Al Janoub Stadium: Zaha Hadid design, inaugurated 2019, 2022 World Cup venue, 44,325 seats; roof closes for 2027 reducing capacity to 8,200 (FIBA).",
    FIBA_BASE + "al-janoub-arena",
    "Venues - Al Janoub Arena - FIBA Basketball World Cup 2027 (fiba.basketball, fetched 2026-12-12)",
    "captures/venues/al-janoub/aljanoub_fiba.txt",
    "https://www.qfa.qa/en/stadium-venue/al-janoub-stadium",
    "Al Janoub Stadium - Qatar Football Association (qfa.qa, fetched 2026-12-12)",
    "captures/venues/al-janoub/aljanoub_qfa.txt",
    25.1597079, 51.5742271,
    "https://nominatim.openstreetmap.org/search?format=json&limit=3&q=Al%20Janoub%20Stadium%2C%20Al%20Wakrah%2C%20Qatar",
    "استاد الجنوب, شارع 531, الوكرة, قطر",
    "building-tier (leisure=stadium, name match)",
    "Arabic name 'استاد الجنوب' translates to 'Al Janoub Stadium'; الوكرة (Al Wakrah) matches the QFA/FIBA pages.",
    [],
    [photo("https://www.qfa.qa/storage/21631/696506f243b06_Da1D9q_qatar_tourism__al_janoub_stadium1.jpg",
           "https://www.qfa.qa/en/stadium-venue/al-janoub-stadium",
           "captures/venues/al-janoub/aljanoub_qfa.html",
           "stadium image on the QFA stadium-venue page (Stadium Gallery)")],
    "One candidate from the QFA page's stadium gallery; the FIBA venue guide exposes only event branding. No image URL invented from a filename pattern.",
    "federation/organiser page (qfa.qa), captured this card",
    "Open. qfa.qa stadium-venue page and FIBA 2027 venue guide live (HTTP 200 captured 2026-12-12); FIBA WC 2027 group-phase venue per the guide.",
    "For a 50-person, 12-hour CoE event, no hireable room is published at Al Janoub; the spectator capacity (8,200 for 2027) is not a room basis. Everything beyond identity/coordinates/status is unknown with questions.",
    "Reviewer: re-fetch https://www.qfa.qa/en/stadium-venue/al-janoub-stadium and the FIBA al-janoub-arena venue page; confirm the 8,200/44,325 spectator figures and that no room hire is published.",
    "Doha (Duhail Arena, Al Attiyah Arena, Al Janoub Arena, Lusail Arena) — FIBA lead",
    "doha-ev-fiba-2027 (FIBA Basketball World Cup Qatar 2027)"))

RECORDS.append(arena_rec(
    "Lusail Stadium (Lusail Arena)", "lusail-stadium",
    "Lusail, Doha, Qatar (Nominatim: شارع 130, Inland Residential District, الضعاين)",
    "Lusail, Doha (FIBA guide; Nominatim display: لوسيل, الضعاين)",
    "https://www.qfa.qa/en/stadium-venue/lusail-stadium",
    "Lusail Stadium - Qatar Football Association (qfa.qa, fetched 2026-12-12)",
    "Capacity: 15,227 seats",
    "15,227 seats (FIBA 2027 guide)",
    "The impressive Lusail Arena is a state-of-the-art multipurpose sports facility inaugurated in 2015. It has hosted several home games of Qatar’s men national basketball team, as well as the FIBA West Asia Super League Final-8 tournament in the 2023-24 season.",
    "Lusail Arena: multipurpose sports facility, inaugurated 2015; FIBA WC 2027 final phase venue in Lusail (FIBA).",
    FIBA_BASE + "lusail-arena",
    "Venues - Lusail Arena - FIBA Basketball World Cup 2027 (fiba.basketball, fetched 2026-12-12)",
    "captures/venues/lusail-stadium/lusailstadium_fiba.txt",
    FIBA_BASE + "lusail-arena",
    "Venues - Lusail Arena - FIBA Basketball World Cup 2027 (fiba.basketball, fetched 2026-12-12)",
    "captures/venues/lusail-stadium/lusailstadium_fiba.txt",
    25.4207910, 51.4903763,
    "https://nominatim.openstreetmap.org/search?format=json&limit=3&q=Lusail%20Stadium",
    "استاد لوسيل, شارع 130, Inland Residential District, الضعاين, قطر",
    "building-tier (leisure=stadium, name match)",
    "Arabic name 'استاد لوسيل' translates to 'Lusail Stadium'; لوسيل (Lusail) matches. The v1 query returned 'Lusail Stadium Street' (a highway) — the v2 exact-name stadium hit is the recorded source.",
    ["nominatim_lusail-stadium.json (query 'Lusail Stadium, Lusail, Qatar') returned a street, not the stadium"],
    [photo("https://www.qfa.qa/storage/21625/696503a7adfa3_OtG66H__lusail_qatar_01.jpg",
           "https://www.qfa.qa/en/stadium-venue/lusail-stadium",
           "captures/venues/lusail-stadium/lusailstadium_qfa.html",
           "stadium image on the QFA stadium-venue page (Stadium Gallery)")],
    "One candidate from the QFA page's stadium gallery; the FIBA venue guide exposes only event branding. No image URL invented from a filename pattern.",
    "federation/organiser page (qfa.qa), captured this card",
    "Open. qfa.qa stadium-venue page and FIBA 2027 venue guide live (HTTP 200 captured 2026-12-12); FIBA WC 2027 final-phase venue per the guide; also the QIFF 2027 lead venue ('Lusail Stadium Precinct', doha-ev-qiff-2027).",
    "For a 50-person, 12-hour CoE event, no hireable room is published at Lusail Stadium; the spectator capacity (15,227) is not a room basis. Everything beyond identity/coordinates/status is unknown with questions.",
    "Reviewer: re-fetch https://www.qfa.qa/en/stadium-venue/lusail-stadium and the FIBA lusail-arena venue page; confirm the 15,227 spectator figure and that no room hire is published.",
    "Lusail Stadium Precinct, Lusail (QIFF lead) + Doha (... Lusail Arena) (FIBA lead)",
    "doha-ev-qiff-2027 (Qatar International Food Festival 2027) + doha-ev-fiba-2027 (FIBA Basketball World Cup Qatar 2027)"))

RECORDS.append(arena_rec(
    "Al Attiyah Arena", "al-attiyah",
    "Al Soudan district of downtown Doha, Qatar (FIBA: 'an indoor sports arena in the Al Soudan district of downtown Doha and is fully integrated with the Al Sadd Sports Club')",
    "Al Soudan (Freij Al Soudan), downtown Doha (FIBA guide)",
    FIBA_BASE + "al-attiyah-arena",
    "Venues - Al Attiyah Arena - FIBA Basketball World Cup 2027" + FIBA_TAIL,
    "Capacity: 8,600 seats",
    "8,600 seats (FIBA 2027 guide)",
    "Al Attiyah Arena is an indoor sports arena in the Al Soudan district of downtown Doha and is fully integrated with the Al Sadd Sports Club that maintains football, basketball, handball, badminton, and volleyball teams. Previously, Al Attiyah Arena was the venue for the 2015 World Boxing Championships and the 2023 World Judo Championships.",
    "Al Attiyah Arena: indoor sports arena, Al Soudan district, integrated with Al Sadd Sports Club; 2015 World Boxing Championships and 2023 World Judo Championships venue (FIBA).",
    FIBA_BASE + "al-attiyah-arena",
    "Venues - Al Attiyah Arena - FIBA Basketball World Cup 2027 (fiba.basketball, fetched 2026-12-12)",
    "captures/venues/al-attiyah/attiyah_fiba.txt",
    FIBA_BASE + "al-attiyah-arena",
    "Venues - Al Attiyah Arena - FIBA Basketball World Cup 2027 (fiba.basketball, fetched 2026-12-12)",
    "captures/venues/al-attiyah/attiyah_fiba.txt",
    25.2671035, 51.4828830,
    "https://nominatim.openstreetmap.org/search?format=json&limit=3&q=Al%20Sadd%20Sports%20Club",
    "Al-Sadd Sports Club, شارع احمد بن تيمية, فريج السودان, الريان, قطر",
    "anchor-tier proxy (leisure=sports_centre: Al-Sadd Sports Club)",
    "The FIBA guide states the arena is 'fully integrated with the Al Sadd Sports Club', so the club hit is the recorded anchor; no standalone OSM hit for 'Al Attiyah Arena' or 'Ali Bin Hamad Al Attiyah Arena' (three failed queries recorded).",
    ["nominatim_al-attiyah.json (query 'Ali Bin Hamad Al Attiyah Arena, Doha, Qatar') returned empty",
     "nominatim_al-attiyah_v2.json (query 'Al Sadd Sports Club Doha') returned empty",
     "nominatim_al-attiyah_v3.json (query 'Al Attiyah Arena Doha') returned empty"],
    [],
    "Stated per venue: the captured FIBA venue guide exposes only event-branding assets (competition logo); no venue photograph is available. No image URL invented from a filename pattern.",
    "organiser page (fiba.basketball), captured this card",
    "Open. FIBA 2027 venue guide live (HTTP 200 captured 2026-12-12); FIBA WC 2027 group-phase venue per the guide. NOTE: the venuewise/karlobag aggregator snippets (search results, NOT captured) call it 'Ali Bin Hamad Al Attiyah Arena' with 'approximately 7,700 spectators' — a capacity conflict against the FIBA 8,600 figure, recorded in the discovery log.",
    "For a 50-person, 12-hour CoE event, no hireable room is published at Al Attiyah Arena; the spectator capacity (8,600 per FIBA) is not a room basis. The Al Sadd Sports Club integration suggests club facilities exist but publish no room data. Everything beyond identity/coordinates/status is unknown with questions.",
    "Reviewer: re-fetch https://www.fiba.basketball/en/events/fiba-basketball-world-cup-2027/event-guide/venues/al-attiyah-arena; confirm the 8,600 spectator figure, the Al Sadd integration text, and that no room hire or contact is published.",
    "Doha (Duhail Arena, Al Attiyah Arena, Al Janoub Arena, Lusail Arena) — FIBA lead",
    "doha-ev-fiba-2027 (FIBA Basketball World Cup Qatar 2027)",
    coord_status="conditional", photos_status="unknown"))

RECORDS.append(arena_rec(
    "Duhail Arena", "duhail",
    "Duhail district of Doha, Qatar (FIBA: 'built in 2014 in the Duhail district of Doha')",
    "Duhail district, Doha (FIBA guide; near Qatar University)",
    FIBA_BASE + "duhail-arena",
    "Venues - Duhail Arena - FIBA Basketball World Cup 2027" + FIBA_TAIL,
    "Capacity: 5,500 seats",
    "5,500 seats (FIBA 2027 guide)",
    "The most compact of the World Cup venues was built in 2014 in the Duhail district of Doha. The venue is built to provide the fans a unique experience due to the close proximity of the tribunes to the court. Mainly used for handball it is located adjacent the Abdullah bin Khalifa Stadium and close to Qatar University. Duhail Arena was used for the 2015 men’s handball World Cup.",
    "Duhail Arena: handball-focused arena, built 2014, Duhail district, adjacent Abdullah bin Khalifa Stadium, close to Qatar University; 2015 handball World Cup venue (FIBA).",
    FIBA_BASE + "duhail-arena",
    "Venues - Duhail Arena - FIBA Basketball World Cup 2027 (fiba.basketball, fetched 2026-12-12)",
    "captures/venues/duhail/duhail_fiba.txt",
    FIBA_BASE + "duhail-arena",
    "Venues - Duhail Arena - FIBA Basketball World Cup 2027 (fiba.basketball, fetched 2026-12-12)",
    "captures/venues/duhail/duhail_fiba.txt",
    25.3730764, 51.4690497,
    "https://nominatim.openstreetmap.org/search?format=json&limit=3&q=Abdullah%20bin%20Khalifa%20Stadium%20Doha",
    "استاد عبدالله بن ناصر بن خليفة, شارع السمور, الدوحة, قطر",
    "anchor-tier proxy (leisure=stadium: Abdullah bin Nasser bin Khalifa Stadium)",
    "The FIBA guide places Duhail Arena 'adjacent the Abdullah bin Khalifa Stadium', so the adjacent-stadium hit is the recorded anchor; no standalone OSM hit for 'Duhail Arena' (two failed queries recorded).",
    ["nominatim_duhail.json (query 'Duhail Arena, Doha, Qatar') returned an error shell (629)",
     "nominatim_duhail_v4.json (query 'Duhail Sports City') returned empty"],
    [],
    "Stated per venue: the captured FIBA venue guide exposes only event-branding assets (competition logo); no venue photograph is available. No image URL invented from a filename pattern.",
    "organiser page (fiba.basketball), captured this card",
    "Open. FIBA 2027 venue guide live (HTTP 200 captured 2026-12-12); FIBA WC 2027 group-phase venue per the guide.",
    "For a 50-person, 12-hour CoE event, no hireable room is published at Duhail Arena; the spectator capacity (5,500) is not a room basis. Everything beyond identity/coordinates/status is unknown with questions.",
    "Reviewer: re-fetch https://www.fiba.basketball/en/events/fiba-basketball-world-cup-2027/event-guide/venues/duhail-arena; confirm the 5,500 spectator figure, the adjacency text, and that no room hire or contact is published.",
    "Doha (Duhail Arena, Al Attiyah Arena, Al Janoub Arena, Lusail Arena) — FIBA lead",
    "doha-ev-fiba-2027 (FIBA Basketball World Cup Qatar 2027)",
    coord_status="conditional", photos_status="unknown"))

# ---------------------------------------------------------------- dump
SLUGS = ["decc", "qncc", "msheireb-downtown", "aspire-dome", "khalifa-complex",
         "doha-golf-club", "old-doha-port", "lusail-circuit", "al-janoub-arena",
         "lusail-stadium", "al-attiyah-arena", "duhail-arena"]
for i, r in enumerate(RECORDS):
    if "slug" not in r["evidence"]:
        r["evidence"]["slug"] = SLUGS[i]

with open("venues.raw.json", "w", encoding="utf-8") as f:
    json.dump(RECORDS, f, indent=2, ensure_ascii=False)
print("venues.raw.json:", len(RECORDS), "records written")

pc = {
    "manifest": "captures/venues/photo_candidates/1",
    "generated_on": ACC,
    "note": ("Candidate image URLs for the DOHA V2 venue card (t_ac57226c). Every URL was extracted from a "
             "captured page (no filename-pattern invention); up to 6 per venue; nothing downloaded beyond the "
             "capture pages themselves (the photo card is a later card in the chain). Rights basis is recorded "
             "per venue; jina-reader captures are noted where the live page returned HTTP 502/403 at access time. "
             "Venues with no usable photograph are stated explicitly."),
    "venues": [
        {"slug": r["evidence"]["slug"], "name": r["name"],
         "candidates": r["evidence"].get("photo_candidates", []),
         "photo_note": r["evidence"].get("photo_note", ""),
         "rights_basis": r["evidence"].get("rights_basis", "")}
        for r in RECORDS
    ],
}
with open("captures/venues/photo_candidates.json", "w", encoding="utf-8") as f:
    json.dump(pc, f, indent=2, ensure_ascii=False)
print("photo_candidates.json:", len(pc["venues"]), "venues")