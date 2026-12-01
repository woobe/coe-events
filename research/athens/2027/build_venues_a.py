import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
GEO = json.loads((BASE / 'captures/geo/summary.json').read_text())
ACCESS = '2026-12-01'
CITY = 'athens-gr'

def geo(key):
    g = GEO[key]
    return g['lat'], g['lon'], f"https://photon.komoot.io/api/?limit=1&lang=en&q={g['query']}"

def dchecks(catering, delivery, alcohol):
    return {'catering': catering, 'food_delivery': delivery, 'alcohol': alcohol}

V = []

def add(**kw):
    V.append(kw)

# ---------------------------------------------------------------- Cycladic
cyc_geo = geo('cycladic')
cyc_src = 'https://cycladic.gr/en/diathesi-choron/'
cyc_title = 'Venue hire — Museum of Cycladic Art (fetched 2026-12-01)'
cyc_brochure = 'https://cycladic.gr/wp-content/uploads/2025/12/CORPORATE-EVENTS-BROCHURE-2025_ENG.pdf'

add(name='Museum of Cycladic Art — Auditorium', address='Neofytou Douka 4 & Vasilissis Sofias, 10674 Athens',
    capacity_comfortable=120, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='in_house_only', recording_suitability='likely_good',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://cycladic.gr/en/diathesi-choron/', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=cyc_geo[0], longitude=cyc_geo[1],
    verification_question_kinds=['cost_unknown', 'availability', 'event_window', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Auditorium at 120 theatre seats, or 59 school seats; the brochure publishes capacity and equipment but no rate.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027; the venue-hire page prints only an events@cycladic.gr enquiry route.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible; no hire window is published.',
        'Confirm the written quote, VAT treatment and any staffing or security charge beyond the room fee.'],
    source_url=cyc_src, source_title=cyc_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The 2025 corporate-events brochure prints for THE AUDITORIUM: "Capacity per layout: | theatre, up to 120pax | school, up to 59pax | cabaret (half round tables), up to 42pax" and "equipped with modern audiovisual technology including two projectors, projection screens, sound system and microphone installation. It also provides the option of live streaming your event at other Museum spaces." The audiovisual annex prints "Two (2) motorized projection screens", "Two (2) Full HD projectors (1920x1080 resolution)" and "High-speed wired and wireless internet connection (100 Mbps download / 25 Mbps upload)". The brochure prints "Catering services are undertaken by the Museum\'s exclusive partner \'Begnis Catering\'" and that presentation spaces are equipped with "cameras and microphones". The venue-hire page prints "For further information or to inquire about availability, please reach out to our team at events@cycladic.gr or call us at (+30) 210 7228321-3 (ext. 150)". No rate and no hire window are published.',
              'inference': 'The strongest central-acropolis auditorium found in this run: a 120-seat theatre with projection, microphones and 100 Mbps connectivity, in a museum that rents its spaces for conferences and corporate meetings. Cost is quote-only, so the record carries a cost unknown rather than an estimate.',
              'geo': cyc_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'The brochure names an exclusive catering partner, Begnis Catering, and states catering services are undertaken by that partner.'},
                  {'state': 'unknown', 'basis': 'No captured Museum page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured Museum page prints an alcohol rule; alcohol is an event-licence question, not a published permission.'})},
    city_slug=CITY)

add(name='Museum of Cycladic Art — Private Gallery', address='Neofytou Douka 4 & Vasilissis Sofias, 10674 Athens',
    capacity_comfortable=60, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='in_house_only', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://cycladic.gr/en/diathesi-choron/', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=cyc_geo[0], longitude=cyc_geo[1],
    verification_question_kinds=['cost_unknown', 'availability', 'event_window', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Private Gallery at 60 theatre seats; the brochure prints capacity and equipment but no rate.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible; no hire window is published.',
        'Confirm the written quote and any charge for using the Gallery together with the Auditorium.'],
    source_url=cyc_src, source_title=cyc_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The brochure prints for THE PRIVATE GALLERY: "Capacity per layout: | theatre, up to 60pax | school, up to 35pax | cabaret, up to 35pax | U-Shape, up to 30pax | cocktail reception, up to 80pax", describes it as "an open plan space with natural light and access to a spacious balcony" and notes it "can also be used in conjunction with the Auditorium". The audiovisual annex prints "One (1) Full HD projector (1920x1080) with direct wall projection, or one (1) 75\'\' monitor" and "High-speed wired and wireless internet connection (100 Mbps download / 25 Mbps upload)". Catering is by the Museum\'s exclusive partner Begnis Catering.',
              'inference': 'A 60-seat room that fits the brief exactly and can be paired with the auditorium for a plenary-plus-breakout shape; cost remains quote-only.',
              'geo': cyc_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'Begnis Catering is named as the Museum\'s exclusive catering partner.'},
                  {'state': 'unknown', 'basis': 'No captured Museum page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured Museum page prints an alcohol rule.'})},
    city_slug=CITY)

add(name='Museum of Cycladic Art — Cycladic Café', address='Neofytou Douka 4 & Vasilissis Sofias, 10674 Athens',
    capacity_comfortable=50, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='in_house_only', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://cycladic.gr/en/diathesi-choron/', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=cyc_geo[0], longitude=cyc_geo[1],
    verification_question_kinds=['cost_unknown', 'availability', 'event_window', 'booking_terms', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Cycladic Café at 50 presentation seats.',
        'Confirm Saturday availability and whether a full-day hire is possible; the brochure prints "*Available for hire outside the Museum\'s opening hours".',
        'Confirm the permitted start and finish times for a daytime hire on a Saturday.',
        'Confirm the booking terms for a space that is also the Museum café, including set-up and clear-down windows.',
        'Confirm the written quote including catering and any service charge.'],
    source_url=cyc_src, source_title=cyc_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The brochure prints for THE CYCLADIC CAFÉ: "Capacity per layout: | seated reception dinner, up to 72pax [up to 120pax if the Foyer is used as well] | cocktail reception, up to 130pax | presentation, up to 50pax" and "*Available for hire outside the Museum\'s opening hours." The audiovisual annex prints "One (1) Full HD projector (1920x1080) with direct wall projection, or one (1) 75\'\' monitor", "Built-in sound system", "Microphone system: Up to three (3) wireless handheld microphones" and "High-speed wired and wireless internet connection (100 Mbps download / 25 Mbps upload)".',
              'inference': 'A 50-seat presentation room inside the museum with full AV, but only available outside public opening hours, which is exactly the constraint a daytime conference hire must resolve.',
              'geo': cyc_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'The Café is served by the Museum\'s exclusive partner Begnis Catering.'},
                  {'state': 'unknown', 'basis': 'No captured Museum page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured Museum page prints an alcohol rule; a café space does not imply a hire permission.'})},
    city_slug=CITY)

add(name='Museum of Cycladic Art — Educational Lab', address='Neofytou Douka 4 & Vasilissis Sofias, 10674 Athens',
    capacity_comfortable=40, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='in_house_only', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://cycladic.gr/en/diathesi-choron/', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=cyc_geo[0], longitude=cyc_geo[1],
    verification_question_kinds=['cost_unknown', 'capacity', 'availability', 'event_window', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Educational Lab.',
        'Confirm that the room holds 50 people in any layout; the brochure prints a maximum of 40 theatre seats.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible; no hire window is published.',
        'Confirm the written quote.'],
    source_url=cyc_src, source_title=cyc_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The brochure prints for THE EDUCATIONAL LAB: "Capacity per layout: | theatre, up to 40pax | cabaret, up to 25pax | U-Shape, up to 25pax" and that it "is equipped with a Professional Display 75\'\' monitor as well as sound and microphone installation (1 wireless handheld microphone)". The audiovisual annex prints "High-speed wired and wireless internet connection (100 Mbps download / 25 Mbps upstream)".',
              'inference': 'A well-equipped workshop room but capped at 40 theatre seats, so it sits below the 50-person brief and is retained as a breakout or overflow option.',
              'geo': cyc_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'Begnis Catering is the Museum\'s exclusive partner.'},
                  {'state': 'unknown', 'basis': 'No captured Museum page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured Museum page prints an alcohol rule.'})},
    city_slug=CITY)

# ---------------------------------------------------------------- Theocharakis
thf_geo = geo('thf')
thf_src = 'https://thf.gr/en/venue-hire'
thf_title = 'Venue Hire — B & M Theocharakis Foundation for the Fine Arts and Music (fetched 2026-12-01)'

add(name='B & M Theocharakis Foundation — Auditorium', address='9 Vasilissis Sofias Avenue & 1 Merlin Street, 10671 Athens',
    capacity_comfortable=155, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='unknown', recording_suitability='confirmed_good',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://thf.gr/en/venue-hire', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=thf_geo[0], longitude=thf_geo[1],
    verification_question_kinds=['cost_unknown', 'availability', 'event_window', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 hire fee for the 155-seat Auditorium.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible; the venue-hire page prints no hire window.',
        'Confirm the written quote and whether the in-house AV, livestream and recording facilities are included or charged separately.'],
    source_url=thf_src, source_title=thf_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The venue-hire page prints "Auditorium — Capacity: 155 seats — Fully equipped with sound system, full HD projector and screen, fiber-optic internet, livestreaming, recording, and video facilities. The Auditorium also features a grand Steinway piano." It also lists "the Auditorium, KADRO Café-Restaurant, the Roof Garden, and the Reception Hall" as spaces offered "for a wide range of events: conferences, book presentations, lectures, press conferences, corporate meetings, or private dinners." No rate and no hire window are printed.',
              'inference': 'The only captured Athens room that states recording and livestreaming facilities in writing, which is what the brief needs for a recorded 12-hour day; the 155-seat scale is larger than 50 but not unusable.',
              'geo': thf_geo[2],
              'decision_checks': dchecks(
                  {'state': 'unknown', 'basis': 'The page lists a KADRO Café-Restaurant as a hireable space but prints no catering rule for the Auditorium.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

add(name='B & M Theocharakis Foundation — Reception Hall', address='9 Vasilissis Sofias Avenue & 1 Merlin Street, 10671 Athens',
    capacity_comfortable=75, capacity_basis='venue_claim', screen_status='unknown', wifi_status='unknown',
    catering_policy='unknown', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://thf.gr/en/venue-hire', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=thf_geo[0], longitude=thf_geo[1],
    verification_question_kinds=['cost_unknown', 'screen', 'wifi', 'availability', 'event_window'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Reception Hall at 75 seated guests.',
        'Confirm whether the Reception Hall has its own screen or projection; the page describes it only as the registration and welcome space.',
        'Confirm whether guest Wi-Fi covers the Reception Hall.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible.'],
    source_url=thf_src, source_title=thf_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The venue-hire page prints "Reception Hall — Located on the ground floor, the Reception Hall serves as a welcoming space for event registration, signage, and guest information" with "Capacity: up to 130 (standing) or 75 (seated)." No AV, internet, catering or hire-window statement is printed for this room.',
              'inference': 'A registration and catering-break space rather than a plenary room; useful only alongside the Auditorium.',
              'geo': thf_geo[2],
              'decision_checks': dchecks(
                  {'state': 'unknown', 'basis': 'No catering rule is printed for the Reception Hall.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

# ---------------------------------------------------------------- Impact Hub
ih_geo = geo('impacthub')
ih_src = 'https://athens.impacthub.net/our-spaces?lang=en'
ih_title = 'Our spaces — Impact Hub Athens (fetched 2026-12-01)'

add(name='Impact Hub Athens — Open Space', address='Karaiskaki 28, 10554 Athens',
    capacity_comfortable=150, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='in_house_available', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://athens.impacthub.net/book-a-space?lang=en', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=ih_geo[0], longitude=ih_geo[1],
    verification_question_kinds=['cost_unknown', 'availability', 'event_window', 'room_assignment', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Open Space at 150 guests; the site publishes capacities and AV but no rate.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible; no hire window is published.',
        'Confirm whether the Open Space is hired exclusively or shares the building with co-working members on a Saturday.',
        'Confirm the written quote including the catering, photography/video and interpretation extras listed on the booking form.'],
    source_url=ih_src, source_title=ih_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The spaces page prints "Open Space – Co-Working Spaces — Capacity: 90-120 chairs / 150 persons — Size: 125 m2 ... it can swiftly be transformed from a open coworking space into a space for conferences and big events that can host up to 150 guests" and "Extras of space — Scene, projector, PA system, air condition, fiber internet connection of 50mbps, flipcharts, access to the terrace, possibility of interpreting chamber mounting." The event-spaces page prints "Open Space ... can host large events, seminars, presentations, workshops, corporate meetings and conferences of up to 200 visitors ... Stage, projector, PA system, fiber internet connection of 50mbps". The booking form lists extras "Catering", "Photography & Video", "Interpretation".',
              'inference': 'The most bookable 50-plus room in the Psirri/Monastiraki cluster: a 125 m2 hall with a stage, projector and fibre, priced by quote but with a public booking form.',
              'geo': ih_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'The booking form lists Catering as an extra the venue provides.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

add(name='Impact Hub Athens — Hub Deck', address='Karaiskaki 28, 10554 Athens',
    capacity_comfortable=100, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='in_house_available', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://athens.impacthub.net/book-a-space?lang=en', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=ih_geo[0], longitude=ih_geo[1],
    verification_question_kinds=['cost_unknown', 'availability', 'event_window', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Hub Deck at 100+ people.',
        'Confirm weekend availability, given the page states the Deck is used as an event space "on weekends".',
        'Confirm whether a 09:00 start and a 21:00 finish are possible.',
        'Confirm the written quote including the catering extra.'],
    source_url=ih_src, source_title=ih_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The spaces page prints "Hub Deck — Capacity: 100+ chairs / persons — Size: 170 m2 ... On weekends it gets some \'rest\' and can be used as an additional event space with a capacity of 100+ people, natural light, fully equipped and completely accessible for people with mobility difficulties" with extras "Stage, projector, PA system, fiber internet connection of 50mbps, flipcharts, access to the terrace/garden". The event-spaces page repeats "Hub Deck ... capacity of 100+ people, natural light, fully equipped and completely accessible".',
              'inference': 'A weekend-only 170 m2 room, which suits the brief only if the 2027 date falls on a Saturday.',
              'geo': ih_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'Catering is offered as a booking extra.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

add(name='Impact Hub Athens — Garden', address='Karaiskaki 28, 10554 Athens',
    capacity_comfortable=60, capacity_basis='venue_claim', screen_status='unknown', wifi_status='unknown',
    catering_policy='in_house_available', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://athens.impacthub.net/book-a-space?lang=en', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=ih_geo[0], longitude=ih_geo[1],
    verification_question_kinds=['cost_unknown', 'screen', 'wifi', 'availability', 'event_window'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Garden at 60-70 chairs.',
        'Confirm what screen and sound equipment can be brought into or provided in the Garden; the spaces page lists no AV for it.',
        'Confirm whether guest Wi-Fi reaches the Garden.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible for an outdoor space.'],
    source_url=ih_src, source_title=ih_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The spaces page prints "Garden — Capacity: 60-70 chairs / 100-120 persons — Size: 95 m2 ... Our Athenian garden is perfect for social and professional events, cocktails, meet-ups, concerts and much much more." The event-spaces page lists the Garden Meeting Room (12 m2) separately; the outdoor Garden is listed without AV or internet extras.',
              'inference': 'An outdoor 95 m2 garden for 60-70 chairs; usable for catering breaks or a warm-season session but with no published screen, Wi-Fi or weather plan.',
              'geo': ih_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'Catering is offered as a booking extra.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

add(name='Impact Hub Athens — Workshop Room', address='Karaiskaki 28, 10554 Athens',
    capacity_comfortable=40, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='in_house_available', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://athens.impacthub.net/book-a-space?lang=en', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=ih_geo[0], longitude=ih_geo[1],
    verification_question_kinds=['cost_unknown', 'capacity', 'availability', 'event_window', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Workshop Room.',
        'Confirm whether the room can seat 50; the spaces page prints 30-40 chairs.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible.',
        'Confirm the written quote.'],
    source_url=ih_src, source_title=ih_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The spaces page prints "Workshop Room — Capacity: 30-40 chairs — Size: 40 m2 — The workshop room is perfect for meetings, speaker events, workshops, seminars, focus groups, presentations and press conferences" with extras "Projector, fiber internet connection of 50mbps, air condition, flipchart". The event-spaces page prints "The workshop room ... has the possibility of alternative set ups" and that it "is accessible and friendly for people with mobility disabilities".',
              'inference': 'A breakout room for 30-40, not a 50-person plenary; retained because it pairs with the Open Space.',
              'geo': ih_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'Catering is offered as a booking extra.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

json.dump(V, open(BASE / 'venues.raw.json', 'w'), ensure_ascii=False, indent=1)
print('records so far', len(V))
