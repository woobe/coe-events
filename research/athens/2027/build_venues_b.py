import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
GEO = json.loads((BASE / 'captures/geo/summary.json').read_text())
ACCESS = '2026-12-01'
CITY = 'athens-gr'
V = json.loads((BASE / 'venues.raw.json').read_text())

def geo(key):
    g = GEO[key]
    return g['lat'], g['lon'], f"https://photon.komoot.io/api/?limit=1&lang=en&q={g['query']}"

def dchecks(catering, delivery, alcohol):
    return {'catering': catering, 'food_delivery': delivery, 'alcohol': alcohol}

def add(**kw):
    V.append(kw)

# ---------------------------------------------------------------- Athens Meeting Rooms
amr_geo = geo('amr_athinas')
amr_hours = {'url': 'https://www.athensmeetingrooms.com/booknow',
             'title': 'Book now — Athens Meeting Rooms (fetched 2026-12-01)',
             'accessed_on': ACCESS,
             'claim': 'The booking page prints "Working Hours — Monday-Sunday 08:00 - 24:00", so a 09:00 start and a 21:00 finish fall inside the published booking window.'}

add(name='Athens Meeting Rooms — Agora Lounge', address='Athinas 59, 10552 Athens',
    capacity_comfortable=60, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='unknown',
    catering_policy='in_house_available', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://www.athensmeetingrooms.com/booknow', cost_rate_unit='unknown',
    opening_hours='Monday-Sunday 08:00-24:00 (booking page working hours)', closing_time='24:00', max_booking_hours=None,
    event_window_status='allows_to_6', event_window_evidence=amr_hours,
    latitude=amr_geo[0], longitude=amr_geo[1],
    verification_question_kinds=['cost_unknown', 'wifi', 'availability', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Agora Lounge at 60 auditorium seats; the site advertises spaces "from 20€/hr" but publishes no room-day rate.',
        'Confirm whether guest Wi-Fi is provided; the room page lists presentation equipment but no internet service.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm the written quote and whether the published 08:00-24:00 booking window applies to a full 12-hour hire.'],
    source_url='https://www.athensmeetingrooms.com/agora', source_title='Agora Lounge — Athens Meeting Rooms (fetched 2026-12-01)',
    accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The room page prints "Agora Lounge is a striking open-plan meeting space ... At the heart of the space is a state-of-the-art video wall" and the layout table "U-shape — up to 28 guests / Classroom (with F&B) — up to 30 guests / Classroom (without F&B) — up to 36 guests / Auditorium (with F&B) — up to 40 guests / Auditorium (without F&B) — up to 60 guests". Presentation equipment is listed as "Video Wall Projector / Screencast & HDMI available / User-friendly presentation clicker / Flip-charts". Food is listed as "Coffee Break & Food", "Buffet Station". The address is "Athinas 59, 10552" and "Neaby Metro Stations: Panepistimiou - 6 minutes / Monastiraki - 8 minutes." The booking page prints "Monday-Sunday 08:00 - 24:00". No room rate and no Wi-Fi statement are printed.',
              'inference': 'A 60-seat auditorium layout with a video wall in the Omonia/Monastiraki office core; the 08:00-24:00 booking window is the only captured window in this set that covers the preferred 09:00-21:00 day.',
              'geo': amr_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'The room page lists "Coffee Break & Food" and a "Buffet Station".'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule; a coffee-and-buffet service is not a drinks licence.'})},
    city_slug=CITY)

add(name='Athens Meeting Rooms — Halls 2 & 3', address='Athinas 59, 10552 Athens',
    capacity_comfortable=70, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='unknown',
    catering_policy='in_house_available', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://www.athensmeetingrooms.com/booknow', cost_rate_unit='unknown',
    opening_hours='Monday-Sunday 08:00-24:00 (booking page working hours)', closing_time='24:00', max_booking_hours=None,
    event_window_status='allows_to_6', event_window_evidence=amr_hours,
    latitude=amr_geo[0], longitude=amr_geo[1],
    verification_question_kinds=['cost_unknown', 'wifi', 'availability', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 hire fee for Halls 2 & 3 at 70 auditorium seats.',
        'Confirm whether guest Wi-Fi is provided; the room page lists presentation equipment but no internet service.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm the written quote and whether the two halls are hired together or divided.'],
    source_url='https://www.athensmeetingrooms.com/hall2-3', source_title='Hall 2 & 3 — Athens Meeting Rooms (fetched 2026-12-01)',
    accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The room page prints the layout table "U-shape — up to 25 guests / Cabaret — up to 32 guests / Classroom — up to 40 guests / Auditorium — up to 70 guests", the location "Hall 2 & 3 is located on the heart of Athens at Athinas 59, 10552" and "Neaby Metro Stations: Panepistimiou - 6 minutes / Monastiraki - 8 minutes". Presentation equipment lists "Video Wall Projector", "Screencast & HDMI available" and a "User-friendly presentation clicker". Food is listed as "Coffee Break & Food" with a coffee station. The booking page prints "Monday-Sunday 08:00 - 24:00". No rate is printed.',
              'inference': 'The largest divisible room in this operator\'s set at 70 auditorium seats, in the same building as the Agora Lounge; the pair could serve as plenary plus breakout if hired together.',
              'geo': amr_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'The room page lists "Coffee Break & Food" and a coffee station.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

# ---------------------------------------------------------------- Capital Business Center
cap_geo = geo('capital_bc')
add(name='Athens Capital Business Center — Conference Hall (3rd Septemvriou)', address='3is Septemvriou 8, 4th floor, 10432 Athens',
    capacity_comfortable=50, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='unknown',
    catering_policy='in_house_available', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://capitalbusinesscenter.gr/meeting-rooms/', cost_rate_unit='hour',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=cap_geo[0], longitude=cap_geo[1],
    verification_question_kinds=['cost_unknown', 'wifi', 'availability', 'event_window', 'final_quote'],
    verification_questions=[
        'Confirm the hourly 2027 rate; the page prints only "Ενοικίαση χώρων meeting – € + ΦΠΑ / την ώρα" without an amount.',
        'Confirm whether Wi-Fi is included; the page lists LED screens, whiteboards and optional teleconferencing but no internet service.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether the conference hall can be hired for a full day and from 09:00; the page states only that rooms are available by the hour or by the day.',
        'Confirm the written quote and the VAT treatment.'],
    source_url='https://capitalbusinesscenter.gr/meeting-rooms/', source_title='Αίθουσες συνεδριάσεων — Athens Capital Business Center (fetched 2026-12-01)',
    accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The page prints "Η Athens Capital Business Center διαθέτει άνετες και ευρύχωρες αίθουσες συμβουλίων χωρητικότητας από 2 έως 50 άτομα" (meeting rooms from 2 to 50 people), that the rooms "Περιλαμβάνουν κομψό εξοπλισμό (μεγάλα γραφεία και άνετα καθίσματα), μεγάλες LED οθόνες/τηλεόραση και λευκούς πίνακες σεμιναρίων" and "Είναι διαθέσιμες για χρήση με την ώρα ή την ημέρα". It prints "Προαιρετικά, υπάρχει η δυνατότητα τηλεδιάσκεψης, επιπλέον οπτικοακουστικού εξοπλισμού, καθώς και υπηρεσίες εστίασης (catering)" and the price line "Ενοικίαση χώρων meeting – € + ΦΠΑ / την ώρα" with no number. The conference space is described as "Συνεδριακός χώρος – Γ’ Σεπτεμβρίου 4ος όροφος".',
              'inference': 'The only captured room that prints a per-hour pricing basis (euro plus VAT) in the Omonia/Patission office belt, but the amount is withheld, so it stays a quote request.',
              'geo': cap_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'The page prints "υπηρεσίες εστίασης (catering)" as an optional service with costs by arrangement.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

# ---------------------------------------------------------------- Technopolis
tech_geo = geo('technopolis')
tech_cat = 'https://athens-technopolis.gr/images/etairikos_katalogos/ETAIRIKOS_105X210_ENG_2024.pdf'
tech_src = 'https://athens-technopolis.gr/index.php/en/event-space-rental'

add(name='Technopolis City of Athens — INNOVATHENS Ground Floor', address='Pireos 100, 11854 Gazi, Athens',
    capacity_comfortable=50, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='in_house_available', recording_suitability='likely_good',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://athens-technopolis.gr/index.php/en/contact-us-eng', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=tech_geo[0], longitude=tech_geo[1],
    verification_question_kinds=['cost_unknown', 'availability', 'event_window', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 lease fee for the INNOVATHENS ground floor; the catalogue publishes areas and equipment but no rate.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible; no hire window is published.',
        'Confirm the written quote, including any charge for the live-streaming service and technical staff.'],
    source_url=tech_cat, source_title='Technopolis City of Athens — Event venues for lease (catalogue, fetched 2026-12-01)',
    accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The Technopolis events catalogue prints under INNOVATHENS: "Ground floor 199.63m2 ... sound system equipment, microphone system equipment, 120 pax seating capacity, 50 pax seating capacity with tables, video wall (110\'\'), 10-channel console, 4 table-top microphones, 2 wireless hand-held microphones, 3 sound monitors ... live streaming available upon request". The catalogue\'s equipment page lists "WiFi", "accessibility for the disabled persons" and "air conditioning" among the venue equipment. The events-venues page states "Our industrial-aesthetics venues, 7 buildings and 2 open spaces of the old Athens gasworks plant, can accommodate all types of cultural and corporate events". The catalogue prints "Contact us to lease our venues: E. info@athens-technopolis.gr T. (+30) 213 0109300". The catalogue also prints that the Technopolis café serves "a quick coffee break ... a drink or light lunch".',
              'inference': 'The one captured room that prints exactly "50 pax seating capacity with tables" together with a 110-inch video wall and live-streaming on request: the closest evidence-backed fit to a 50-person seated day in the Gazi cluster.',
              'geo': tech_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'The catalogue prints that the Technopolis café in the Old Watergas building serves coffee breaks and light lunches on site.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

add(name='Technopolis City of Athens — Gasholder 1 Auditorium "Miltiadis Evert"', address='Pireos 100, 11854 Gazi, Athens',
    capacity_comfortable=306, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='in_house_available', recording_suitability='likely_good',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://athens-technopolis.gr/index.php/en/contact-us-eng', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=tech_geo[0], longitude=tech_geo[1],
    verification_question_kinds=['cost_unknown', 'availability', 'event_window', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 lease fee for the 306-seat Gasholder 1 auditorium.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible.',
        'Confirm the written quote and whether the translation system and stage cameras are included.'],
    source_url='https://athens-technopolis.gr/index.php/en/gasholder-1-auditorium-miltiadis-evert',
    source_title='Gasholder 1 - Auditorium Miltiadis Evert — Technopolis City of Athens (fetched 2026-12-01)',
    accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The venue page prints "Capacity : 306 seats". The events catalogue prints "306 seats / 6 spots for people with disabilities", a "Stage: 60m²", "Lighting System — 12 x FRESNEL, 10 x PROFILE, 6 x LEDPARRGBW, 7 x LED BARS", "Sound System — 4x Arraystack units ... 3x wireless hand-held, 2x flap & 1x gooseneck microphones", "Conference system (5+1 units)", "Translation system (4 units)" and "Visual System — WUXGA high definition laser projector, 5X3.3m display screen, 2x stage cameras, 2x live streaming monitors at the foyer". The catalogue equipment page lists "WiFi" among the venue equipment.',
              'inference': 'A fully equipped 306-seat auditorium at the Gazi gasworks: technically the strongest room in the set but three times the target audience, so it is retained as a market reference rather than a 50-person fit.',
              'geo': tech_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'The Technopolis café in the Old Watergas building serves coffee breaks and light lunches.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

# ---------------------------------------------------------------- ViOS
vd_geo = geo('vios_downtown')
vm_geo = geo('vios_marousi')
vios_src = 'https://vios.gr/event-spaces/'
vios_title = 'Event Spaces — ViOS (fetched 2026-12-01)'

add(name='ViOS — Downtown Hall', address='Fidiou 9, 10678 Athens',
    capacity_comfortable=70, capacity_basis='venue_claim', screen_status='unknown', wifi_status='unknown',
    catering_policy='unknown', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://vios.gr/contact/', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=vd_geo[0], longitude=vd_geo[1],
    verification_question_kinds=['cost_unknown', 'screen', 'wifi', 'availability', 'event_window'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Downtown Hall at 70 people.',
        'Confirm what screen and sound equipment the Hall provides; the event-spaces page lists no AV for it.',
        'Confirm whether guest Wi-Fi is included in an event hire.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible.'],
    source_url=vios_src, source_title=vios_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The event-spaces page prints "ViOS Downtown Hall — A unique place in the center of Athens suitable for large gatherings of up to 70 people. Ideal for workshops, meetings, seminars, training sessions, media events, and any educational, recreational or cultural events. This is a unique, ergonomic space that has been biophilically designed, with indoor air cleaning and sanitary protocols, as well as next door parking." The location footer prints "Downtown Fidiou 9, Athens 10678" and the page prints that the Downtown site sits "in close proximity of Metro stations Panepistimiou and Omonia" and "5 minutes away from the Panepistimio or Omonia stop". No rate, AV or Wi-Fi statement is printed for the Hall.',
              'inference': 'A 70-person central hall with a sourced two-station metro claim, but the operator publishes event-space capacity only and keeps equipment and price behind a tour request.',
              'geo': vd_geo[2],
              'decision_checks': dchecks(
                  {'state': 'unknown', 'basis': 'No catering rule is printed for the event spaces; the site sells meeting-room and event bookings without a catering statement.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

add(name='ViOS — Lounge, Autograph Marousi', address='Patmou 14, Marousi 15123',
    capacity_comfortable=50, capacity_basis='venue_claim', screen_status='unknown', wifi_status='unknown',
    catering_policy='unknown', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://vios.gr/contact/', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=vm_geo[0], longitude=vm_geo[1],
    verification_question_kinds=['cost_unknown', 'screen', 'wifi', 'availability', 'event_window'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Lounge at 50 people.',
        'Confirm what screen and sound equipment the Lounge provides.',
        'Confirm whether guest Wi-Fi is included in an event hire.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible.'],
    source_url=vios_src, source_title=vios_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The event-spaces page prints "Lounge Autograph Marousi — A space flooded with natural light, equipped with ergonomically designed furniture and bioclimatic architecture, as well as green touches provided by our indoor plants. Ideal for lectures, book presentations, corporate events, presentation of new products, etc. Suitable for up to 50 people." The location footer prints "Autograph Marousi Patmou 14, Marousi 15123". The event-spaces page prints no rate, AV or Wi-Fi statement for the Lounge.',
              'inference': 'A 50-seat room in the Marousi business district, the only captured Marousi room that matches the brief exactly; equipment and price are unpublished.',
              'geo': vm_geo[2],
              'decision_checks': dchecks(
                  {'state': 'unknown', 'basis': 'No catering rule is printed for the event spaces.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

add(name='ViOS — Green Rooftop, Autograph Marousi', address='Patmou 14, Marousi 15123',
    capacity_comfortable=40, capacity_basis='venue_claim', screen_status='unknown', wifi_status='unknown',
    catering_policy='unknown', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://vios.gr/contact/', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=vm_geo[0], longitude=vm_geo[1],
    verification_question_kinds=['cost_unknown', 'capacity', 'screen', 'availability', 'event_window'],
    verification_questions=[
        'Confirm the 2027 hire fee for the Green Rooftop.',
        'Confirm whether the Rooftop can hold 50 people; the page prints a capacity of up to 40.',
        'Confirm what screen and sound equipment is available outdoors on the Rooftop.',
        'Confirm Saturday availability and a wet-weather alternative.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible.'],
    source_url=vios_src, source_title=vios_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The event-spaces page prints "Green Rooftop Autograph Marousi — With views of the Olympic stadium, this space sports tables and a bar. It is ideal for a relaxing afternoon, social events, night-time events/private parties or even work! The space has a capacity of up to 40 people." The same page describes the Downtown terrace as "half-open half-closed" with "a capacity of up to 55 people". No rate or equipment statement is printed for the Rooftop.',
              'inference': 'An outdoor 40-person roof space, below the brief and without weather protection; retained as an overflow or reception option only.',
              'geo': vm_geo[2],
              'decision_checks': dchecks(
                  {'state': 'unknown', 'basis': 'No catering rule is printed for the event spaces.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

# ---------------------------------------------------------------- Piraeus
pir_geo = geo('piraeus_bc')
add(name='Piraeus Business Center — Orange Conference Hall', address='41 Ag. Dimitriou Street, 18546 Piraeus',
    capacity_comfortable=50, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='in_house_available', recording_suitability='likely_good',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://serviced-office.gr/services/conference-hall/?lang=en', cost_rate_unit='unknown',
    opening_hours='M-F: 09.00 - 17.00 GMT+2', closing_time='17:00', max_booking_hours=None,
    event_window_status='allows_to_5',
    event_window_evidence={'url': 'https://serviced-office.gr/services/conference-hall/?lang=en',
                           'title': 'Conference Hall — Piraeus Business Center (fetched 2026-12-01)',
                           'accessed_on': ACCESS,
                           'claim': 'The page prints "Hours of operation — M-F: 09.00 – 17.00 GMT+2", which covers a 09:00 start and a 17:00 finish but not the 21:00 preference.'},
    latitude=pir_geo[0], longitude=pir_geo[1],
    verification_question_kinds=['cost_unknown', 'availability', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 hire fee; the page prints "Rental cost — By arrangement with helpdesk@serviced-office.gr" and "Rental duration — From 4 hours".',
        'Confirm Saturday availability; the published hours of operation are Monday-Friday only.',
        'Confirm the written quote and whether catering, live streaming and parking are charged separately.'],
    source_url='https://serviced-office.gr/services/conference-hall/?lang=en',
    source_title='Conference Hall (Orange Conference Hall) — Piraeus Business Center (fetched 2026-12-01)',
    accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The page prints "The Orange Conference Hall is a luxurious and modern conference room equipped with the latest audiovisual technology, with a capacity of 50 people", "Up to 50 people in Theater arrangement / Up to 40 people in Classroom arrangement", "Rental cost — By arrangement with helpdesk@serviced-office.gr" and "Rental duration — From 4 hours". Included equipment is listed as "Roof Projector HITACHI 5200, Smart TV, Ceiling Speakers – Toa, ... Wireless Microphone System, ... Wired and Wireless Internet". Extra services include "Live Streaming", "Video Conference", "Catering Organization" and "Parking Services", and the page prints "Packages available that include anything from coffee and cookies to a full menu." The address is "41 Ag. Dimitriou Str., 18546 Piraeus" in "the Multicontainer building at the Port of Piraeus" and "Hours of operation — M-F: 09.00 – 17.00 GMT+2".',
              'inference': 'A exactly-50-seat theatre with projector, smart TV, mics and wired/wireless internet inside the port building: the one Piraeus room that matches the brief, though its published hours stop at 17:00 and it is a weekday office setting.',
              'geo': pir_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'The page lists "Catering Organization" and packages "from coffee and cookies to a full menu".'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

# ---------------------------------------------------------------- Koukaki / Acropolis
mer_geo = geo('meropion')
add(name='MEROPION (COCO-MAT Athens BC) — Event Venue', address='Dionysiou Areopagitou 45, 11742 Athens',
    capacity_comfortable=50, capacity_basis='venue_claim', screen_status='unknown', wifi_status='unknown',
    catering_policy='unknown', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://www.meropion.com/contact', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=mer_geo[0], longitude=mer_geo[1],
    verification_question_kinds=['cost_unknown', 'screen', 'wifi', 'availability', 'event_window'],
    verification_questions=[
        'Confirm the 2027 hire fee for the MEROPION venue in the cabaret or classroom-with-desks layout for 50 people.',
        'Confirm what screen, projection and sound equipment the venue provides.',
        'Confirm whether guest Wi-Fi is included.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible for an indoor plus outdoor venue.'],
    source_url='https://www.meropion.com/services',
    source_title='Details & Services — MEROPION Event Venue Athens (fetched 2026-12-01)',
    accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The services page prints "The MEROPION event venue in the center of Athens extends over 109 square meters and has an outdoor area for even more comfort" and, for corporate events, "Boardroom layout: 90 pax in 2 rows of banquet tables. U-shape layout: 50 pax. Classroom set-up (chairs only): 120 pax. Cabaret layout or classroom set-up (with desks): 50 pax." The contact details print "Dionysiou Areopagitou 45, Athina 117 42" and "T. +30 2107230000 / events@staycocomat.com". The home page prints "on the most beautiful pedestrian street in Athens ... lies the new event space MEROPION". No AV, internet, catering or hire-window statement is printed.',
              'inference': 'The only captured venue on the Dionysiou Areopagitou pedestrian street by the Acropolis Museum, and the only one printing a 50-person corporate layout in the Koukaki/Acropolis cluster; equipment and price are unpublished.',
              'geo': mer_geo[2],
              'decision_checks': dchecks(
                  {'state': 'unknown', 'basis': 'No captured page prints a catering rule for MEROPION; the venue belongs to COCO-MAT Athens BC and takes enquiries at events@staycocomat.com.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

loc_geo = geo('loco')
add(name='This is Loco — Ground Floor', address='Falirou 47, 11742 Athens',
    capacity_comfortable=50, capacity_basis='venue_claim', screen_status='unknown', wifi_status='unknown',
    catering_policy='in_house_only', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://www.thisisloco.gr/events-page/', cost_rate_unit='unknown',
    opening_hours='Mon-Fri 08:00-16:00; Sat-Sun 08:00-17:00', closing_time='16:00', max_booking_hours=None,
    event_window_status='cannot_to_5',
    event_window_evidence={'url': 'https://www.thisisloco.gr/events-page/',
                           'title': 'Events — This is Loco Athens (fetched 2026-12-01)',
                           'accessed_on': ACCESS,
                           'claim': 'The page prints opening hours "Monday - Friday 8:00am - 16:00pm, Saturday - Sunday 8:00am - 17:00pm", so a weekday 09:00-17:00 hire cannot run to 17:00 and no 21:00 finish is possible.'},
    latitude=loc_geo[0], longitude=loc_geo[1],
    verification_question_kinds=['cost_unknown', 'screen', 'wifi', 'availability'],
    verification_questions=[
        'Confirm the 2027 hire fee for the ground floor at 50-60 seated guests.',
        'Confirm what screen and sound equipment can be provided for a presentation.',
        'Confirm whether guest Wi-Fi is available.',
        'Confirm Saturday availability, given the published weekend closing time of 17:00.'],
    source_url='https://www.thisisloco.gr/events-page/', source_title='Events — This is Loco Athens (fetched 2026-12-01)',
    accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The events page prints "Our ground floor is a bright and open space of 150 m2 ... it is fully equipped for private events, dinners, catering, tasting, and even business meetings; seating up to 50 – 60 persons, and 150 standing" and "The 75 m2 multifunctional space ... accommodates up to 20-25 persons". The page prints the address "47, Falirou Str. Koukaki, Athens 11742" and the hours "Monday - Friday 8:00am - 16:00pm, Saturday - Sunday 8:00am - 17:00pm".',
              'inference': 'A 150 m2 Koukaki restaurant floor that seats 50-60, but it is a hospitality room with a 16:00 weekday close and no published AV, so it cannot host a full 09:00-17:00 programme on a weekday.',
              'geo': loc_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'The page prints the venue\'s own "American and Mexican influence cuisine" and catering for private events.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule; the venue serves its own beverages.'})},
    city_slug=CITY)

# ---------------------------------------------------------------- Golden Age
ga_geo = geo('golden_age')
ga_src = 'https://hotelgoldenage.com/el/athens-synedria-ekdiloseis/'
ga_title = 'Συνέδρια & Εκδηλώσεις — The Golden Age Hotel of Athens (fetched 2026-12-01)'
ga_av = 'Προβολείς οροφής, οθόνες, μικρόφωνοι, ασύρματα μικρόφωνα, ηχοσύστημα, βίντεο, οθόνες τηλεόρασης, γρήγορο WiFi'

add(name='Golden Age Hotel — Sapfo', address='Michalakopoulou 57, 11528 Athens',
    capacity_comfortable=150, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='in_house_available', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://hotelgoldenage.com/el/athens-synedria-ekdiloseis/', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=ga_geo[0], longitude=ga_geo[1],
    verification_question_kinds=['cost_unknown', 'availability', 'event_window', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 room-hire or day-delegate fee for Sapfo; the page prints only "ειδική τιμολογιακή πολιτική" on request.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible.',
        'Confirm the written quote and whether the in-house banquet catering is mandatory for a room hire.'],
    source_url=ga_src, source_title=ga_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The conferences page prints a room table with "Sapfo | Ημιόροφος | 140 τ.μ. | 2,4 | Theater 150 | School 90 | U-Shape 41 | Round Table 80 | Cabaret 48 | Cocktail 130" and a note "Sapfo: Αίθουσα με φυσικό φωτισμό & ανοιγόμενα παράθυρα". The audiovisual list prints "' + ga_av + '". The page prints "Συνεδριακές αίθουσες δεξιώσεων με χωρητικότητα από 5 έως 380 άτομα" and "Παρακαλείσθε να ρωτήσετε σχετικά με ειδική τιμολογιακή πολιτική μας" (ask about special pricing). The address is "Μιχαλακοπούλου 57, 115 28 Αθήνα" and the banquet contact is "banquet@hotelgoldenage.com".',
              'inference': 'A 150-seat hotel conference room with a published capacity table, natural light and AV including fast Wi-Fi; the 150 scale is larger than 50 but divisible, and the operator sells pricing on request.',
              'geo': ga_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'The hotel publishes a banquet department address for events, which implies in-house catering; the page prints no catering policy terms.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

add(name='Golden Age Hotel — Erato', address='Michalakopoulou 57, 11528 Athens',
    capacity_comfortable=50, capacity_basis='venue_claim', screen_status='confirmed', wifi_status='confirmed',
    catering_policy='in_house_available', recording_suitability='unknown',
    estimated_cost_usd=None, cost_basis='unknown', cost_local_amount=None, cost_local_currency=None,
    hourly_rate_usd=None, estimated_hours=None, rate_estimate_note=None, hourly_rate_local=None, rate_currency=None,
    booking_url='https://hotelgoldenage.com/el/athens-synedria-ekdiloseis/', cost_rate_unit='unknown',
    opening_hours=None, closing_time=None, max_booking_hours=None,
    event_window_status='unknown', event_window_evidence=None,
    latitude=ga_geo[0], longitude=ga_geo[1],
    verification_question_kinds=['cost_unknown', 'availability', 'event_window', 'final_quote'],
    verification_questions=[
        'Confirm the 2027 room-hire or day-delegate fee for Erato.',
        'Confirm Saturday availability for a 09:00-21:00 hire in 2027.',
        'Confirm whether a 09:00 start and a 21:00 finish are possible.',
        'Confirm the written quote and the minimum catering spend, if any.'],
    source_url=ga_src, source_title=ga_title, accessed_on=ACCESS, needs_human_verify=True,
    evidence={'observed_facts': 'The conferences page prints "Erato | Ημιόροφος | 56 τ.μ. | 2,4 | Theater 50 | School 30 | U-Shape 22 | Round Table 30 | Cabaret 18 | Cocktail 25" and notes "Erato: Αίθουσα με φυσικό φωτισμό". The audiovisual list prints "' + ga_av + '". The page prints "Συνεδριακές αίθουσες δεξιώσεων με χωρητικότητα από 5 έως 380 άτομα" and pricing on request. The address is "Μιχαλακοπούλου 57, 115 28 Αθήνα".',
              'inference': 'A 50-theatre-seat hotel room with natural light in Ilisia: the exact headcount, but the operator prints no rate and the room is small enough that catering space may be outside it.',
              'geo': ga_geo[2],
              'decision_checks': dchecks(
                  {'state': 'yes', 'basis': 'The hotel publishes a banquet department address for events.'},
                  {'state': 'unknown', 'basis': 'No captured page prints a food-delivery rule.'},
                  {'state': 'unknown', 'basis': 'No captured page prints an alcohol rule.'})},
    city_slug=CITY)

json.dump(V, open(BASE / 'venues.raw.json', 'w'), ensure_ascii=False, indent=1)
print('total records', len(V))
