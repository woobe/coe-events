#!/usr/bin/env python3
"""Build research/boston/2027/venues.raw.json from captured operator evidence.

Every fact below is transcribed from a file in captures/ that was fetched on
2026-12-01. Nothing is inferred: unknown fields stay null and carry a
verification question.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ACCESS = "2026-12-01"
CITY = "boston-ma-us"

INV = ("https://www.cambridgema.gov/-/media/files/cdd/planning/neighborhoods/"
       "communityspaceinventory/communityspaceinventory_20260309.pdf")
INV_TITLE = ("Cambridge Public Spaces Inventory, Cambridge Community Development "
             "Department (published March 2026, fetched 2026-12-01)")

GEO = {}


def geo(key):
    path = os.path.join(HERE, "geo", key + ".json")
    with open(path) as fh:
        d = json.load(fh)
    m = d["result"]["addressMatches"][0]
    return round(m["coordinates"]["y"], 7), round(m["coordinates"]["x"], 7), m["matchedAddress"]


RECORDS = []


def add(**v):
    RECORDS.append(v)


# ---------------------------------------------------------------- Cambridge
add(
    name="CIC Cambridge — Venture Café",
    address="One Broadway, Cambridge, MA 02142",
    cap=150, cap_basis="venue_claim",
    screen="confirmed", wifi="confirmed", catering="unknown", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://cic.com/cambridge/events-spaces/",
    source="https://cic.com/cambridge/events-spaces/",
    source_title="Event Space — CIC Cambridge (fetched 2026-12-01)",
    facts=("The CIC Cambridge event-space page prints \"Venture Café ... Capacity: 150\" and "
           "describes the room as having \"three interior breakout rooms\", \"ample bar space\" and "
           "a terrace. It prints \"basic AV is included in the cost of room rentals ... Each space "
           "comes with an HDMI cord and USB C adapter to connect to the TV screens\". The same "
           "site prints \"The closest public transit station is Kendall on the Red Line.\" Room "
           "rates are not published: the page routes pricing to an events team. Alcohol and "
           "outside-food rules are not printed on the captured page."),
    inference=("A 150-capacity Kendall Square event room with included basic AV and a sourced "
               "Red Line station; the open items are price, the alcohol and food rules, and "
               "whether a Saturday or evening hire is offered."),
    transit="Kendall station on the MBTA Red Line, named on the CIC Cambridge site.",
    questions=[("availability", "Confirm 2027 availability for Venture Café, including Saturday and after-17:00 hire; the page publishes no hire calendar."),
               ("cost_unknown", "Confirm the room rate and any minimum spend for a 50-person, 8-hour booking; CIC publishes no event-space price."),
               ("final_quote", "Request a written quote for the room, AV support and any staffing."),
               ("booking_terms", "Confirm cancellation, deposit and insurance terms; the page publishes only the 48-hour meeting-room cancellation rule."),
               ("event_window", "Confirm whether an event may run 09:00-21:00, since the site states only that meeting rooms operate 09:00-17:00 on business days.")],
    checks={"catering": ("unknown", "No captured CIC page prints an outside-catering rule for event spaces."),
            "food_delivery": ("unknown", "No captured CIC page prints a delivery rule."),
            "alcohol": ("unknown", "No captured CIC page prints an alcohol permission; the venue's own bar space is not a licence for a rented room.")},
    lat_key=None,
)

add(
    name="CIC Cambridge — Mosaic",
    address="One Broadway, Cambridge, MA 02142",
    cap=70, cap_basis="venue_claim",
    screen="confirmed", wifi="confirmed", catering="unknown", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://cic.com/cambridge/events-spaces/",
    source="https://cic.com/cambridge/events-spaces/",
    source_title="Event Space — CIC Cambridge (fetched 2026-12-01)",
    facts=("The CIC Cambridge event-space page prints \"More than just a meeting room, Mosaic "
           "offers an outstanding venue for lectures, classroom-style discussions ... Capacity: "
           "70\". It prints that basic AV is included with an HDMI cord and USB-C adapter, and "
           "that \"The closest public transit station is Kendall on the Red Line.\" No room rate, "
           "alcohol rule or food rule is published."),
    inference="A 70-capacity lecture room in Kendall Square; price and the food/alcohol rules are the open items.",
    transit="Kendall station on the MBTA Red Line, named on the CIC Cambridge site.",
    questions=[("availability", "Confirm 2027 availability for Mosaic, including Saturday hire."),
               ("cost_unknown", "Confirm the Mosaic room rate and minimum spend for a 50-person, 8-hour booking."),
               ("final_quote", "Request a written quote including AV support."),
               ("booking_terms", "Confirm deposit, insurance and cancellation terms."),
               ("event_window", "Confirm whether Mosaic can be hired 09:00-21:00, since the site states business-day meeting-room hours only.")],
    checks={"catering": ("unknown", "No captured CIC page prints an outside-catering rule."),
            "food_delivery": ("unknown", "No captured CIC page prints a delivery rule."),
            "alcohol": ("unknown", "No captured CIC page prints an alcohol permission.")},
    lat_key=None,
)

add(
    name="CIC Cambridge — Santo Domingo",
    address="One Broadway, Cambridge, MA 02142",
    cap=50, cap_basis="venue_claim",
    screen="confirmed", wifi="confirmed", catering="unknown", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://cic.com/cambridge/events-spaces/",
    source="https://cic.com/cambridge/events-spaces/",
    source_title="Event Space — CIC Cambridge (fetched 2026-12-01)",
    facts=("The CIC Cambridge event-space page prints \"Santo Domingo is the ideal space to host "
           "an all-day session, or pair this space with Havana for breakout collaborative "
           "workshops. Capacity: 50.\" Basic AV is included (HDMI and USB-C to the TV screens) and "
           "the site names \"Kendall on the Red Line\" as the closest station. No price is "
           "published."),
    inference="A 50-capacity all-day room that matches the brief's headcount exactly; price and the food/alcohol rules are unknown.",
    transit="Kendall station on the MBTA Red Line, named on the CIC Cambridge site.",
    questions=[("availability", "Confirm 2027 availability for Santo Domingo, including Saturday hire."),
               ("cost_unknown", "Confirm the Santo Domingo room rate and any minimum spend."),
               ("final_quote", "Request a written quote including AV support."),
               ("booking_terms", "Confirm deposit, insurance and cancellation terms."),
               ("event_window", "Confirm whether Santo Domingo can be hired 09:00-21:00.")],
    checks={"catering": ("unknown", "No captured CIC page prints an outside-catering rule."),
            "food_delivery": ("unknown", "No captured CIC page prints a delivery rule."),
            "alcohol": ("unknown", "No captured CIC page prints an alcohol permission.")},
    lat_key=None,
)

add(
    name="MIT Samberg Conference Center — Conference I (7th floor)",
    address="50 Memorial Drive, Cambridge, MA 02142",
    cap=125, cap_basis="venue_claim",
    screen="unknown", wifi="unknown", catering="in_house_only", recording="unknown",
    cost=725.0, cost_basis="published_rate", rate_unit="day", hourly=None,
    hours="Day fee covers more than 4 hours between 08:00 and 17:00", closing="17:00",
    window="allows_to_5",
    window_ev=("The MIT Samberg fee schedule prints \"Day Fee applies to use of the room(s) for "
               "more than 4 hours anytime between 8AM and 5PM\" and \"External Fees $ 725.00\" for "
               "Conference I on the 7th floor.",
               "https://scheduling.mit.edu/static/samberg-use-fees.pdf"),
    booking="https://scheduling.mit.edu/",
    source="https://scheduling.mit.edu/static/samberg-use-fees.pdf",
    source_title="Samberg Conference Center Room Rates (MIT schedule, fetched 2026-12-01)",
    facts=("The MIT Samberg fee schedule lists the 7th-floor rooms Salon West, Conference M, "
           "Conference I, Conference T and Salon East with square footage and separate Institute "
           "and External rates. Conference I (1,830 NSF) carries an External Day fee of $725.00, "
           "Half Day $362.00 and Evening $380.00, and an F&B minimum of \"$600 1/2 day - $1000 "
           "FullDay\". The notes print \"External Fees apply to non-MIT organizations that use the "
           "space and who are sponsored by an MIT DLC\" and \"Weekend Events will Require a Minimum "
           "Spend of $3,500.00 on Food & Beverage\". The schedule does not print a seat count; the "
           "125 figure is carried from the operator's room description, not this PDF."),
    inference=("A priced MIT conference room whose external rate is far inside the budget, but the "
               "booking needs an MIT department, lab or centre sponsor and a $3,500 weekend F&B "
               "minimum, so the real constraint is sponsorship, not cost."),
    transit=None,
    questions=[("capacity", "Confirm Conference I's seated capacity for a 50-person theatre setup; the fee PDF prints square footage but no seat count."),
               ("availability", "Confirm 2027 Saturday availability for Conference I and whether an MIT DLC sponsor is required for a community event."),
               ("booking_terms", "Confirm the MIT DLC sponsorship route, insurance and deposit terms for an external non-profit."),
               ("final_quote", "Confirm the all-in Saturday cost including the $3,500 weekend food-and-beverage minimum."),
               ("screen", "Confirm whether a projector and screen are included in Conference I or billed separately."),
               ("wifi", "Confirm guest Wi-Fi access for external attendees.")],
    checks={"catering": ("in_house_only", "F&B minimums are printed per room and weekend events carry a $3,500 F&B minimum, so catering runs through the conference centre."),
            "food_delivery": ("unknown", "The fee schedule prints no outside-food or delivery rule."),
            "alcohol": ("unknown", "The fee schedule prints no alcohol rule.")},
    lat_key="samberg",
)

add(
    name="The Foundry — Red Multi Room",
    address="101 Rogers Street, Cambridge, MA 02142",
    cap=100, cap_basis="venue_claim",
    screen="confirmed", wifi="unknown", catering="outside_allowed", recording="unknown",
    cost=2400.0, cost_basis="estimated_from_rate", rate_unit="hour", hourly=300.0,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://cambridgefoundry.org/rooms/red-multi-room",
    source="https://cambridgefoundry.org/rooms/red-multi-room",
    source_title="Red Multi Room — The Foundry, Cambridge (fetched 2026-12-01)",
    facts=("The Foundry room page for the Red Multi Room prints \"Capacity: 100 people\" and "
           "\"Mounted ceiling projector that projects onto a medium-sized white board. The "
           "projector can connect to laptops via HDMI cord + necessary adapters.\" The event-rental "
           "page prints small private event rentals at \"$300/hr | $600/hr after closing\" and says "
           "\"If you are looking to bring in catering for an event, we do not have any restrictions "
           "on who you work with.\" No Wi-Fi statement or alcohol rule is printed on the captured "
           "pages. The event-rental page prints the transit directions: \"The building is 0.4 miles "
           "away from the Kendall MIT stop where you can catch the red line ... The building is 0.5 "
           "miles away from the Lechmere stop where you can catch the green line ...\""),
    inference=("A 100-person room with a ceiling projector at a published $300/hour small-event "
               "rate; the 8-hour figure is a multiplication of that printed rate and is not a "
               "quoted Saturday price."),
    transit=("Kendall/MIT station on the MBTA Red Line (0.4 miles) and Lechmere on the Green Line "
             "(0.5 miles), both named on The Foundry event-rentals page."),
    questions=[("availability", "Confirm 2027 Saturday availability for the Red Multi Room."),
               ("final_quote", "Confirm the all-in Saturday quote; the $2,400 is $300/hour x 8 hours, not a published day rate."),
               ("booking_terms", "Confirm deposit, insurance and cancellation terms for a private event rental."),
               ("wifi", "Confirm whether guest Wi-Fi is provided in the Red Multi Room."),
               ("event_window", "Confirm the hire window and whether a 09:00-21:00 event is possible."),
               ("other_material", "Confirm whether alcohol may be served and under what licence or in-house arrangement.")],
    checks={"catering": ("outside_allowed", "The Foundry prints \"we do not have any restrictions on who you work with\" for event catering."),
            "food_delivery": ("unknown", "No captured Foundry page prints a delivery-specific rule."),
            "alcohol": ("unknown", "No captured Foundry page prints an alcohol rule.")},
    lat_key="foundry",
)

add(
    name="Multicultural Arts Center — Theater",
    address="41 Second Street, Cambridge, MA 02141",
    cap=150, cap_basis="venue_claim",
    screen="unknown", wifi="unknown", catering="unknown", recording="unknown",
    cost=2200.0, cost_basis="published_rate", rate_unit="day", hourly=None,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://multiculturalartscenter.org/venue",
    source="https://multiculturalartscenter.org/venue",
    source_title="Venue Rental — Multicultural Arts Center, Cambridge (fetched 2026-12-01)",
    facts=("The venue page prints \"The two-story theater accommodates approximately 150 people "
           "for a seated dinner ... or 200 people for a standing reception\", and \"Non-Profit "
           "Events ... $375/hour for 4+ hour events; $2,200 / 8 hour day | $150 / additional hour "
           "beyond 8 hours\". Commercial rates are \"Monday - Thursday: $375/hour for 4-8h "
           "rentals\" and \"Friday and Saturday: $6,900 / 8hr day\". Rentals include the Theater, "
           "Gallery, kitchen, green room, Centanni Hallway and two studios. No screen, Wi-Fi, "
           "alcohol or catering rule is printed on the captured page."),
    inference=("A 150-seat historic theatre at a $2,200 non-profit 8-hour day, which is the "
               "strongest published price in the Boston set; the commercial Friday/Saturday rate "
               "is $6,900 and would exceed the soft budget, so the non-profit rate has to be "
               "confirmed in writing."),
    transit=None,
    questions=[("availability", "Confirm 2027 Saturday availability for the Theater."),
               ("booking_terms", "Confirm that a free, Numerai-funded community event qualifies for the $2,200 non-profit 8-hour rate rather than the $6,900 commercial Friday/Saturday rate."),
               ("final_quote", "Request a written quote including any staffing, security or courtyard permit fee ($50)."),
               ("screen", "Confirm whether a projector and screen are included in the Theater rental."),
               ("wifi", "Confirm guest Wi-Fi availability in the Theater."),
               ("event_window", "Confirm whether the Theater can be hired 09:00-21:00.")],
    checks={"catering": ("unknown", "The page includes a kitchen but prints no outside-catering rule."),
            "food_delivery": ("unknown", "No captured page prints a delivery rule."),
            "alcohol": ("unknown", "No captured page prints an alcohol permission; a kitchen is not a licence.")},
    lat_key="cmac",
)

add(
    name="Multicultural Arts Center — Gallery",
    address="41 Second Street, Cambridge, MA 02141",
    cap=45, cap_basis="seated",
    screen="unknown", wifi="unknown", catering="unknown", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours="Weekday evenings only for private meetings or gatherings", closing=None,
    window="cannot_to_5",
    window_ev=("The venue page prints \"Our gallery space is available for rental on weekday "
               "evenings for private meetings or gatherings. $100/hour for events without "
               "refreshments | $200/hour for events with refreshments. Rental window must include "
               "1 hour for set up and 1 hour for breakdown.\"",
               "https://multiculturalartscenter.org/venue"),
    booking="https://multiculturalartscenter.org/venue",
    source="https://multiculturalartscenter.org/venue",
    source_title="Venue Rental — Multicultural Arts Center, Cambridge (fetched 2026-12-01)",
    facts=("The venue page prints \"Located on the second floor and featuring a rotation of local "
           "artists, the gallery accommodates 40-50 people seated\" and that the gallery is "
           "\"available for rental on weekday evenings\" at \"$100/hour for events without "
           "refreshments | $200/hour for events with refreshments\", with a rental window that "
           "must include one hour set-up and one hour breakdown. Because the gallery is offered on "
           "weekday evenings only, a 09:00-17:00 hire is not supported; no day rate is printed, so "
           "no cost is recorded."),
    inference="A 40-50 seat gallery that fits the headcount but only in the evening, which rules out a daytime programme.",
    transit=None,
    questions=[("availability", "Confirm 2027 weekday-evening availability for the Gallery."),
               ("cost_unknown", "Confirm the total cost for an evening hire including the one-hour set-up and one-hour breakdown blocks."),
               ("event_window", "Confirm the earliest start and latest end of a weekday-evening Gallery hire."),
               ("screen", "Confirm whether a projector or screen is available in the Gallery."),
               ("wifi", "Confirm guest Wi-Fi in the Gallery.")],
    checks={"catering": ("unknown", "The page prints refreshment surcharges but no outside-catering rule."),
            "food_delivery": ("unknown", "No captured page prints a delivery rule."),
            "alcohol": ("unknown", "No captured page prints an alcohol permission.")},
    lat_key="cmac",
)

add(
    name="Microsoft New England (NERD) Conference Center",
    address="1 Memorial Drive, Cambridge, MA 02142",
    cap=430, cap_basis="venue_claim",
    screen="confirmed", wifi="unknown", catering="unknown", recording="unknown",
    cost=0.0, cost_basis="free", rate_unit="unknown", hourly=None,
    hours="Mon-Fri 08:00-21:00; Sat 08:00-18:00", closing="18:00",
    window="allows_to_6",
    window_ev=("The City of Cambridge public-spaces inventory footnote prints for the Microsoft "
               "New England Conference Center: \"M-F 8-9pm, Sat 8-6pm\" and \"Conference center has "
               "4 rooms, whole thing 430 ppl (with no furniture)\".",
               INV),
    booking="https://microsoftnewengland.com/conference-center/",
    source="https://microsoftnewengland.com/conference-center/",
    source_title="Conference Center — Microsoft New England (fetched 2026-12-01)",
    facts=("The Microsoft New England page prints that the conference center \"is offered free of "
           "charge\" to \"Computer Science, Artificial Intelligence, Data Science, Machine Learning, "
           "and Biomedical Research conferences\" and local university and tech meetups, provided "
           "\"All external events must be open to public registration/invitation ... and be free of "
           "charge. If there is a fee, it must be nominal (under $100)\". The City of Cambridge "
           "inventory records the same centre at 1 Memorial Drive with \"no fee\", max group size "
           "430, hours \"M-F 8-9pm, Sat 8-6pm\", \"Microphones, projectors, handheld, mic, HDMI "
           "cables, adapters, speakers\" and \"4 rooms, whole thing 430 ppl (with no furniture)\"."),
    inference=("A free, AV-equipped Kendall conference centre that is an unusually good fit for a "
               "free AI community day; the open items are the per-room capacity (only the 430-person "
               "whole-centre figure is printed) and the reservation window, which the city inventory "
               "caps at three months ahead."),
    transit=None,
    questions=[("capacity", "Confirm the capacity of the individual room that would be assigned to a 50-person event; only the whole-centre 430-person figure is published."),
               ("availability", "Confirm 2027 Saturday availability and the three-month reservation window recorded in the city inventory."),
               ("wifi", "Confirm guest Wi-Fi for external attendees."),
               ("booking_terms", "Confirm the reservation form requirements, including government-issued ID for guests and any parking cost ($37 all-day is recorded by the city)."),
               ("screen", "Confirm the AV package assigned to the room, since the city inventory describes centre-wide equipment rather than per-room kit.")],
    checks={"catering": ("unknown", "Neither the Microsoft page nor the city inventory prints an outside-catering rule."),
            "food_delivery": ("unknown", "No captured page prints a delivery rule."),
            "alcohol": ("unknown", "No captured page prints an alcohol permission.")},
    lat_key="nerd",
)

add(
    name="Cambridge Center for Adult Education — Multipurpose Room",
    address="42 Brattle Street, Cambridge, MA 02138",
    cap=60, cap_basis="venue_claim",
    screen="unknown", wifi="confirmed", catering="unknown", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours="Normal hours of operation; rentals beyond them carry a staffing fee", closing=None,
    window="unknown", window_ev=None,
    booking="https://ccae.org/about/rentals",
    source="https://ccae.org/about/rentals",
    source_title="Space Rentals — Cambridge Center for Adult Education (fetched 2026-12-01)",
    facts=("The CCAE rentals page prints \"Cambridge Center for Adult Education offers a variety of "
           "classroom and meeting spaces in two historic properties at 42 and 56 Brattle Street, "
           "conveniently located near the Harvard Square station in Cambridge\", \"The classroom and "
           "meeting spaces can serve groups of 10-60 people\" and \"Free WiFi access\". It adds "
           "\"Rentals beyond normal hours of operation are subject to an additional staffing fee\" "
           "and \"All multipurpose room rentals require a 2 hour minimum\". No room price, screen, "
           "alcohol or catering rule is printed."),
    inference="A 60-person room with free Wi-Fi next to Harvard Square; the open items are price, the evening staffing fee and the A/V kit.",
    transit="Harvard Square station, named on the CCAE rentals page.",
    questions=[("availability", "Confirm 2027 availability for a multipurpose room sized for 50 people."),
               ("cost_unknown", "Confirm the hourly rate and the staffing fee that applies outside normal hours."),
               ("final_quote", "Request a written quote for an 8-hour Saturday rental."),
               ("screen", "Confirm whether a projector or screen is included."),
               ("event_window", "Confirm whether a Saturday 09:00-17:00 hire is possible, since the page describes normal hours plus a staffing fee for extras.")],
    checks={"catering": ("unknown", "No captured CCAE page prints an outside-catering rule."),
            "food_delivery": ("unknown", "No captured page prints a delivery rule."),
            "alcohol": ("unknown", "No captured page prints an alcohol permission.")},
    lat_key="ccae",
)

add(
    name="Cambridge Public Library — Valente Branch Program Room",
    address="826 Cambridge Street, Cambridge, MA 02141",
    cap=50, cap_basis="venue_claim",
    screen="unknown", wifi="unknown", catering="unknown", recording="unknown",
    cost=0.0, cost_basis="free", rate_unit="unknown", hourly=None,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://www.cambridgema.gov/Departments/cambridgepubliclibrary/iwantto/bookaroomatalibrary",
    source="https://www.cambridgema.gov/Departments/cambridgepubliclibrary/iwantto/bookaroomatalibrary",
    source_title="Book a Room at the Library — Cambridge Public Library (fetched 2026-12-01)",
    facts=("The library booking page prints that rooms serve \"an educational, cultural, or civic "
           "purpose\" and that \"to reserve a meeting room in the Library your organization must be "
           "a Cambridge-based 501 (c) (3) or be engaged in work that is demonstrably not for "
           "profit\". It adds \"All room bookings must be submitted 7 business days prior ... up to "
           "two months in advance\", \"Groups may book one room per quarter of the calendar year\" "
           "and \"All meetings taking place in Library rooms are open and free to the public\". The "
           "City of Cambridge inventory records the Valente Branch Program Room at 826 Cambridge "
           "Street with \"no fee\" and max group size 50."),
    inference=("A free 50-person room that matches the brief's headcount exactly, but the "
               "Cambridge-501(c)(3) eligibility rule and the one-room-per-quarter cap are real "
               "constraints that have to be checked before treating it as available."),
    transit=None,
    questions=[("booking_terms", "Confirm whether a Numerai-funded free event can book through a Cambridge-based 501(c)(3) partner, since the library requires that status or demonstrably non-profit work."),
               ("availability", "Confirm 2027 availability for the Valente Branch Program Room and which quarter it can be booked."),
               ("screen", "Confirm whether a projector or screen is available in the Valente Program Room."),
               ("wifi", "Confirm guest Wi-Fi access in the room."),
               ("event_window", "Confirm the room's bookable hours and whether a 09:00-17:00 Saturday hire is possible.")],
    checks={"catering": ("unknown", "The library page prints no catering rule."),
            "food_delivery": ("unknown", "No captured library page prints a delivery rule."),
            "alcohol": ("unknown", "No captured library page prints an alcohol permission.")},
    lat_key="valente",
)

add(
    name="Cambridge Community Center — Common Room",
    address="5 Callender Street, Cambridge, MA 02139",
    cap=75, cap_basis="venue_claim",
    screen="unknown", wifi="unknown", catering="unknown", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://www.cambridgecc.org/rent-space.html",
    source="https://www.cambridgecc.org/rent-space.html",
    source_title="Rent Space — Cambridge Community Center (fetched 2026-12-01)",
    facts=("The Cambridge Community Center rentals page prints \"Cambridge Community Center offers "
           "two large rooms for rent: Our full-size gymnasium is 5500 sq. feet and can easily seat "
           "up to 250 people; Our common room is smaller (measuring 900 sq. feet) and can seat up to "
           "75 people.\" The City of Cambridge inventory records the centre at 5 Callender Street "
           "with a \"$35 - $175/hr\" fee range and max group size 250. No Wi-Fi, screen, alcohol or "
           "catering rule is printed on the captured page."),
    inference="A 75-person common room with a published hourly range; the exact rate and the A/V kit are unknown.",
    transit=None,
    questions=[("cost_unknown", "Confirm the exact hourly rate for the common room, since the city inventory publishes only a $35-$175/hour range for the centre."),
               ("availability", "Confirm 2027 Saturday availability for the common room."),
               ("final_quote", "Request a written quote for an 8-hour booking."),
               ("screen", "Confirm whether a projector or screen is available."),
               ("wifi", "Confirm guest Wi-Fi access."),
               ("event_window", "Confirm the bookable hours and whether a 09:00-17:00 Saturday hire is possible.")],
    checks={"catering": ("unknown", "No captured page prints an outside-catering rule; a kitchen is available for an additional fee."),
            "food_delivery": ("unknown", "No captured page prints a delivery rule."),
            "alcohol": ("unknown", "No captured page prints an alcohol permission.")},
    lat_key="camcc",
)

# ---------------------------------------------------------------- Boston
add(
    name="Boston Public Library — McKim Conference Room B",
    address="700 Boylston Street, Boston, MA 02116",
    cap=100, cap_basis="seated",
    screen="unknown", wifi="unknown", catering="in_house_available", recording="unknown",
    cost=1600.0, cost_basis="published_rate", rate_unit="day", hourly=None,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://www.bpl.org/conference-room-rentals/",
    source="https://www.bpl.org/conference-room-rentals/",
    source_title="Conference Room Rentals — Boston Public Library (fetched 2026-12-01)",
    facts=("The BPL conference-room page prints \"McKim Building: McKim Conference Room B ... this "
           "space can accommodate lecture seating for up to 100 attendees, banquet seating for up to "
           "100 attendees, or conference table seating for up to 30 attendees ... access to private "
           "restrooms and ample space outside of the room for registration or catering set-up\". "
           "The library's Conference Room Pricing Guide prints for McKim Conference Room B \"Full "
           "Day: Corporate: $2,000 Non-profit: $1,600\" with \"Capacities subject to change based on "
           "set-up\" and \"Non-profit organizations must provide 501(c) letter to qualify for "
           "discounted fee\". The pricing guide is dated January 2020 and must be re-confirmed. The "
           "library links The Catered Affair as its conference caterer."),
    inference=("A 100-seat McKim room at a $1,600 non-profit full day, which is inside the budget; "
               "the price is from a 2020 guide, so a current quote is the main open item."),
    transit=None,
    questions=[("final_quote", "Confirm the current 2027 non-profit full-day rate, since the published pricing guide is dated January 2020."),
               ("availability", "Confirm 2027 Saturday availability for McKim Conference Room B."),
               ("booking_terms", "Confirm the 501(c) documentation, deposit and insurance terms."),
               ("screen", "Confirm whether a projector or screen is included in the room."),
               ("wifi", "Confirm guest Wi-Fi access for attendees."),
               ("event_window", "Confirm the room's bookable hours and whether a 09:00-17:00 Saturday hire is possible.")],
    checks={"catering": ("in_house_available", "The library links The Catered Affair as its conference caterer and the room has catering set-up space."),
            "food_delivery": ("unknown", "No captured BPL page prints a delivery rule."),
            "alcohol": ("unknown", "No captured BPL page prints an alcohol permission.")},
    lat_key="bpl",
)

add(
    name="Boston Public Library — Orientation Room",
    address="700 Boylston Street, Boston, MA 02116",
    cap=60, cap_basis="seated",
    screen="unknown", wifi="unknown", catering="in_house_available", recording="unknown",
    cost=1000.0, cost_basis="published_rate", rate_unit="day", hourly=None,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://www.bpl.org/conference-room-rentals/",
    source="https://www.bpl.org/conference-room-rentals/",
    source_title="Conference Room Rentals — Boston Public Library (fetched 2026-12-01)",
    facts=("The BPL conference-room page prints \"McKim Building: Orientation Room ... can accommodate "
           "lecture seating for up to 60 attendees, classroom seating for up to 32 attendees, or a "
           "conference table for up to 20 attendees. Library furniture is included with the rental of "
           "this space.\" The Conference Room Pricing Guide prints \"Orientation Room ... Full Day: "
           "Corporate: $1,250 Non-profit: $1,000\" and the 501(c) discount condition. The guide is "
           "dated January 2020."),
    inference="A 60-seat room at a $1,000 non-profit day, inside budget; the 2020 guide and the missing A/V detail are the open items.",
    transit=None,
    questions=[("final_quote", "Confirm the current 2027 non-profit full-day rate, since the published guide is dated January 2020."),
               ("availability", "Confirm 2027 Saturday availability for the Orientation Room."),
               ("booking_terms", "Confirm the 501(c) documentation and deposit terms."),
               ("screen", "Confirm whether a projector or screen is included."),
               ("wifi", "Confirm guest Wi-Fi access."),
               ("event_window", "Confirm the room's bookable hours and whether a 09:00-17:00 Saturday hire is possible.")],
    checks={"catering": ("in_house_available", "The library links The Catered Affair as its conference caterer."),
            "food_delivery": ("unknown", "No captured BPL page prints a delivery rule."),
            "alcohol": ("unknown", "No captured BPL page prints an alcohol permission.")},
    lat_key="bpl",
)

add(
    name="Boston Public Library — Commonwealth Salon",
    address="700 Boylston Street, Boston, MA 02116",
    cap=80, cap_basis="venue_claim",
    screen="unknown", wifi="unknown", catering="unknown", recording="unknown",
    cost=0.0, cost_basis="free", rate_unit="unknown", hourly=None,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://www.bpl.org/central-library-community-rooms-application/",
    source="https://www.bpl.org/community-rooms/",
    source_title="Community Rooms — Boston Public Library (fetched 2026-12-01)",
    facts=("The BPL Community Rooms page prints \"McKim Building: Commonwealth Salon ... has the "
           "capacity to seat 80 attendees lecture style, a podium, riser and built in sound system. "
           "Organizers must provide their own laptop and adapter for HDMI cord if required\". The "
           "same page prints that \"A community room is available to 501(c) non-profit organizations "
           "holding meetings that are free and open to the public\", may be requested \"up to 90-days "
           "in advance\", and \"All requests should be submitted at least 4 weeks prior\"."),
    inference=("A free 80-seat community room for a non-profit, free, open meeting, which matches the "
               "event model exactly; the eligibility review and the missing projector are the open "
               "items."),
    transit=None,
    questions=[("booking_terms", "Confirm that a free AI community day meets the 501(c) non-profit and open-meeting conditions, and whether a fiscal sponsor is acceptable."),
               ("availability", "Confirm 2027 availability; requests open at most 90 days ahead and must be filed at least 4 weeks before."),
               ("screen", "Confirm whether a projector is available for the room, since the page mentions a built-in sound system and an HDMI adapter requirement."),
               ("wifi", "Confirm guest Wi-Fi access."),
               ("event_window", "Confirm the room's bookable hours and whether a 09:00-17:00 Saturday meeting is possible.")],
    checks={"catering": ("unknown", "The community-rooms page prints no catering rule."),
            "food_delivery": ("unknown", "No captured BPL page prints a delivery rule."),
            "alcohol": ("unknown", "The community-rooms page prints no alcohol permission.")},
    lat_key="bpl",
)

add(
    name="NonProfit Center — Jonathan Spack Conference Center East",
    address="89 South Street, Boston, MA 02111",
    cap=80, cap_basis="seated",
    screen="confirmed", wifi="confirmed", catering="unknown", recording="unknown",
    cost=600.0, cost_basis="published_rate", rate_unit="day", hourly=None,
    hours="Full-day 08:00-16:00; Saturday 08:00-16:00", closing="16:00",
    window="cannot_to_5",
    window_ev=("The NonProfit Center page prints \"Rates are based on half-day rentals (up to 4 "
               "hours) or full-day rentals (up to 8 hours) ... Full-day rental: up to 8 hours "
               "beginning at 8:00 a.m. ... Weekend (Saturday only) rental: 8:00 a.m. to 4:00 p.m.\"",
               "https://tsne.org/the-nonprofit-center/"),
    booking="https://tsne.org/the-nonprofit-center/",
    source="https://tsne.org/the-nonprofit-center/",
    source_title="The NonProfit Center — TSNE (fetched 2026-12-01)",
    facts=("The NonProfit Center page prints \"Conference Center East (80 theater style, 48 table "
           "seating)\", \"East Room (1,166 s.f.)\", \"Half-day or evening rentals: $450\" and "
           "\"Full-day: $600\". Amenities include \"Three screens and ceiling mounted projectors\", "
           "\"Wireless internet access\" and \"Access to a shared kitchen and mini-fridge storage\". "
           "It prints \"We're one block from South Station, a major public transportation hub\" and "
           "\"Exit the train at South Station.\" The Saturday rental window is \"8:00 a.m. to 4:00 "
           "p.m.\" and \"Building and technical assistance services ... will not be available for "
           "evening or weekend rentals\"."),
    inference=("An 80-seat room with three screens, Wi-Fi and a one-block walk from South Station at "
               "$600 a day, but the Saturday window ends at 16:00, so a 09:00-17:00 hire does not fit "
               "and no weekend technical support is provided."),
    transit="South Station, one block away, named on the NonProfit Center page.",
    questions=[("availability", "Confirm 2027 Saturday availability for Conference Center East."),
               ("booking_terms", "Confirm the weekend terms, since the page states that building and technical assistance are not available for weekend rentals."),
               ("final_quote", "Confirm the all-in Saturday cost including any $50 set-up fee."),
               ("event_window", "Confirm the latest vacate time on a Saturday, since the printed window is 08:00-16:00.")],
    checks={"catering": ("unknown", "The page prints access to a shared kitchen but no outside-catering rule."),
            "food_delivery": ("unknown", "No captured page prints a delivery rule."),
            "alcohol": ("unknown", "No captured page prints an alcohol permission.")},
    lat_key="npc",
)

add(
    name="NonProfit Center — Wayne Glynn Community Room",
    address="89 South Street, Boston, MA 02111",
    cap=75, cap_basis="seated",
    screen="confirmed", wifi="unknown", catering="unknown", recording="unknown",
    cost=700.0, cost_basis="published_rate", rate_unit="day", hourly=None,
    hours="Full-day 08:00-16:00; Saturday 08:00-16:00", closing="16:00",
    window="cannot_to_5",
    window_ev=("The NonProfit Center page prints \"Wayne Glynn Community Room (75 theater style, "
               "42 table seating) ... Half-day or evening rentals: $500 ... Full-day: $700\" and "
               "\"Weekend (Saturday only) rental: 8:00 a.m. to 4:00 p.m.\"",
               "https://tsne.org/the-nonprofit-center/"),
    booking="https://tsne.org/the-nonprofit-center/",
    source="https://tsne.org/the-nonprofit-center/",
    source_title="The NonProfit Center — TSNE (fetched 2026-12-01)",
    facts=("The page prints \"Wayne Glynn Community Room (75 theater style, 42 table seating)\", "
           "\"Half-day or evening rentals: $500\" and \"Full-day: $700\", and states that all rooms "
           "have \"the audio and visual capabilities for virtual and hybrid meetings\". It prints "
           "\"We're one block from South Station\" and gives a Saturday window of \"8:00 a.m. to 4:00 "
           "p.m.\" No Wi-Fi statement is attached to this first-floor room."),
    inference="A 75-seat first-floor room at $700 a day near South Station; the Saturday window ends at 16:00.",
    transit="South Station, one block away, named on the NonProfit Center page.",
    questions=[("availability", "Confirm 2027 Saturday availability for the Wayne Glynn Community Room."),
               ("booking_terms", "Confirm weekend staffing and access terms, since the page states that building and technical assistance are not available on weekends."),
               ("final_quote", "Confirm the all-in Saturday cost including any $50 set-up fee."),
               ("wifi", "Confirm guest Wi-Fi in the first-floor room."),
               ("event_window", "Confirm the latest vacate time, since the printed Saturday window is 08:00-16:00.")],
    checks={"catering": ("unknown", "The page prints no outside-catering rule for this room."),
            "food_delivery": ("unknown", "No captured page prints a delivery rule."),
            "alcohol": ("unknown", "No captured page prints an alcohol permission.")},
    lat_key="npc",
)

add(
    name="NonProfit Center — Jonathan Spack Conference Center West",
    address="89 South Street, Boston, MA 02111",
    cap=140, cap_basis="seated",
    screen="confirmed", wifi="confirmed", catering="unknown", recording="unknown",
    cost=800.0, cost_basis="published_rate", rate_unit="day", hourly=None,
    hours="Full-day 08:00-16:00; Saturday 08:00-16:00", closing="16:00",
    window="cannot_to_5",
    window_ev=("The NonProfit Center page prints \"Conference Center West (140 theater style, 80 "
               "table seating) ... Full-day: $800\" and \"Weekend (Saturday only) rental: 8:00 a.m. "
               "to 4:00 p.m.\"",
               "https://tsne.org/the-nonprofit-center/"),
    booking="https://tsne.org/the-nonprofit-center/",
    source="https://tsne.org/the-nonprofit-center/",
    source_title="The NonProfit Center — TSNE (fetched 2026-12-01)",
    facts=("The page prints \"Conference Center West (140 theater style, 80 table seating)\", \"West "
           "Room (2,354 s.f.)\", \"Half-day or evening rentals: $600\" and \"Full-day: $800\". "
           "Amenities list \"Three screens and ceiling mounted projectors\" and \"Wireless internet "
           "access\". It prints \"We're one block from South Station\" and a Saturday window of "
           "\"8:00 a.m. to 4:00 p.m.\""),
    inference="A 140-seat room at $800 a day, larger than the brief but inside budget; the Saturday window ends at 16:00.",
    transit="South Station, one block away, named on the NonProfit Center page.",
    questions=[("availability", "Confirm 2027 Saturday availability for Conference Center West."),
               ("booking_terms", "Confirm weekend access and staffing terms."),
               ("final_quote", "Confirm the all-in Saturday cost including any $50 set-up fee."),
               ("room_assignment", "Confirm the seated capacity at a 50-person theatre setup and whether the operable partition changes the room."),
               ("event_window", "Confirm the latest vacate time, since the printed Saturday window is 08:00-16:00.")],
    checks={"catering": ("unknown", "The page prints no outside-catering rule."),
            "food_delivery": ("unknown", "No captured page prints a delivery rule."),
            "alcohol": ("unknown", "No captured page prints an alcohol permission.")},
    lat_key="npc",
)

add(
    name="CIC Boston — Event Space (50 Milk Street)",
    address="50 Milk Street, Boston, MA 02109",
    cap=150, cap_basis="venue_claim",
    screen="confirmed", wifi="confirmed", catering="unknown", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours="Meeting rooms Mon-Fri 09:00-17:00; event-space hours not printed", closing=None,
    window="unknown", window_ev=None,
    booking="https://cic.com/boston/meeting-rooms/",
    source="https://cic.com/boston/meeting-rooms/",
    source_title="Boston Meeting Room Rental at 50 Milk Street — CIC Boston (fetched 2026-12-01)",
    facts=("The CIC Boston page prints \"Meet at CIC Boston at 50 Milk Street: professional, "
           "polished, fully equipped conference rooms with easy access to downtown and the T\" and "
           "\"CIC offers flexible event spaces for up to 150+ people that can adapt to your needs\". "
           "It prints that meeting rooms include \"high-speed Wi-Fi, whiteboards, large screen "
           "displays\" and that \"Our meeting rooms are available during business days (Mon-Fri) "
           "between 9AM-5PM EST.\" Event-space rates and the event-space hours are not published, "
           "and no station is named."),
    inference="A 150-person downtown event space with Wi-Fi and screens; the price, the event-space hours and the nearest station are all unpublished.",
    transit=None,
    questions=[("availability", "Confirm 2027 availability for a 150-person event space at 50 Milk Street."),
               ("cost_unknown", "Confirm the event-space rate and any minimum spend."),
               ("event_window", "Confirm whether the event space can be hired 09:00-21:00, since only the meeting-room 09:00-17:00 window is printed."),
               ("location", "Confirm the nearest MBTA station and walking route; the page says only 'easy access to downtown and the T'."),
               ("final_quote", "Request a written quote including AV support.")],
    checks={"catering": ("unknown", "No captured CIC page prints an outside-catering rule."),
            "food_delivery": ("unknown", "No captured page prints a delivery rule."),
            "alcohol": ("unknown", "No captured page prints an alcohol permission.")},
    lat_key="cicbos",
)

add(
    name="Workbar Back Bay — Event Space",
    address="399 Boylston Street, 6th Floor, Boston, MA 02116",
    cap=100, cap_basis="venue_claim",
    screen="unknown", wifi="confirmed", catering="unknown", recording="unknown",
    cost=2000.0, cost_basis="estimated_from_rate", rate_unit="hour", hourly=250.0,
    hours="Events after 17:00 on weekdays or anytime at weekends", closing=None,
    window="unknown", window_ev=None,
    booking="https://www.workbar.com/event-space-rental",
    source="https://www.workbar.com/event-space-rental",
    source_title="Event Space Rentals in Boston — Workbar (fetched 2026-12-01)",
    facts=("The Workbar event page prints \"Rates start at $250/hr and vary by size, location, and "
           "day of week. Events can be hosted after 5PM on weekdays or anytime on the weekends\" and "
           "\"Workbar event spaces accommodate gatherings from 20 people for intimate events up to "
           "100 people for larger open venue formats. It prints Reliable WiFi and, on the Back Bay "
           "location page, the address 399 Boylston Street, 6th Floor, Boston, MA, 02116 and the "
           "sentence: The Arlington T Station (Green Line) is 0.2 miles away, and the Yellow Line "
           "bus stop is 0.1 miles from the location. No screen, alcohol or catering rule is printed."),
    inference=("A 100-person Back Bay event space at a published $250/hour starting rate, weekends "
               "included; the $2,000 figure is 8 hours at that starting rate and is not a quoted "
               "Saturday price."),
    transit=("Arlington station on the MBTA Green Line, 0.2 miles away, named on the Workbar Back Bay "
             "location page."),
    questions=[("availability", "Confirm 2027 Saturday availability for the Back Bay event space."),
               ("final_quote", "Confirm the Saturday rate; $2,000 is $250/hour x 8 hours at the published starting rate, and Workbar says rates vary by location and day."),
               ("screen", "Confirm whether a projector or screen is included."),
               ("event_window", "Confirm the earliest weekend access time and whether a 09:00-21:00 hire is possible.")],
    checks={"catering": ("unknown", "No captured Workbar page prints an outside-catering rule."),
            "food_delivery": ("unknown", "No captured page prints a delivery rule."),
            "alcohol": ("unknown", "No captured page prints an alcohol permission.")},
    lat_key="workbar",
)

add(
    name="Hampshire House — Third Floor (Thayer, Abbott and Codman rooms)",
    address="84 Beacon Street, Boston, MA 02108",
    cap=60, cap_basis="seated",
    screen="unknown", wifi="unknown", catering="in_house_only", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://www.hampshirehouse.com/faq/",
    source="https://www.hampshirehouse.com/faq/",
    source_title="Private Events FAQs — Hampshire House, Boston (fetched 2026-12-01)",
    facts=("The Hampshire House FAQ prints \"Our third-floor space, consisting of the Thayer, "
           "Abbott, and Codman rooms; can seat 60 guests for a plated meal and up to 100 for a "
           "reception-style event.\" It prints \"Hampshire House is located in the heart of Beacon "
           "Hill, overlooking the Boston Public Garden. 84 Beacon St, Boston MA O2108\" and the "
           "venue is \"handicap accessible ... with a wheelchair lift at the front entrance\". Room "
           "dimensions are listed (Baker Bar 575 sq ft, Abbott Bar 286 sq ft). No room rate, screen, "
           "Wi-Fi or hire-window statement is printed. Bar rooms are part of the venue's own "
           "hospitality operation."),
    inference=("A 60-seat Beacon Hill function floor with an in-house bar and kitchen, which fits "
               "the headcount but is priced by enquiry and is oriented to plated dinners rather than "
               "a daytime conference."),
    transit=None,
    questions=[("cost_unknown", "Confirm the room-hire fee and food-and-beverage minimum for a 50-person daytime event."),
               ("availability", "Confirm 2027 Saturday availability for the third floor."),
               ("event_window", "Confirm whether a 09:00-17:00 daytime hire is offered, since the venue describes plated dinners and receptions."),
               ("screen", "Confirm whether a projector or screen is available."),
               ("wifi", "Confirm guest Wi-Fi access."),
               ("location", "Confirm the nearest MBTA station; the FAQ prints an address but no station.")],
    checks={"catering": ("in_house_only", "Hampshire House is a staffed hospitality venue with its own bar rooms; the FAQ describes plated meals and receptions on site."),
            "food_delivery": ("unknown", "The FAQ prints no delivery rule."),
            "alcohol": ("yes_in_house", "The third floor includes the Abbott Bar and the venue operates its own bar service; the FAQ does not print an outside-alcohol option.")},
    lat_key="hampshire",
)

add(
    name="District Hall — Single Bay",
    address="75 Northern Avenue, Boston, MA 02210",
    cap=50, cap_basis="venue_claim",
    screen="confirmed", wifi="confirmed", catering="in_house_only", recording="unknown",
    cost=920.0, cost_basis="estimated_from_rate", rate_unit="hour", hourly=115.0,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://districthallboston.org/host-an-event/",
    source="https://districthallboston.org/host-an-event/",
    source_title="Book the Space — District Hall, Boston (fetched 2026-12-01)",
    facts=("The District Hall booking page prints under Assembly: \"Full Assembly: 250 standing/200 "
           "theater style; Two Bays: 100 standing/theater style; Single Bay: 50 standing/theater "
           "style\", \"Per bay: $115/hour\", \"Full Assembly: $350/hour\", and \"Included: WiFi, "
           "IdeaPaint walls, Projector, Bose sound system, floor outlets\". It prints \"District Hall "
           "has an exclusive catering partnership with Briar Events\" and \"All hourly rates are "
           "subject to an additional setup and breakdown fee.\" No alcohol rule is printed."),
    inference=("A 50-person single bay at a published $115/hour, the exact headcount and well inside "
               "budget; the $920 figure is 8 hours at that rate before setup and breakdown fees."),
    transit=None,
    questions=[("availability", "Confirm 2027 Saturday availability for a single bay."),
               ("final_quote", "Confirm the all-in cost including the setup and breakdown fee; $920 is $115/hour x 8 hours."),
               ("booking_terms", "Confirm the exclusive-catering terms with Briar Events and whether outside food is excluded."),
               ("event_window", "Confirm the hire window and whether a 09:00-21:00 event is possible."),
               ("location", "Confirm the nearest MBTA station; the page prints 75 Northern Avenue but no station.")],
    checks={"catering": ("in_house_only", "District Hall prints an exclusive catering partnership with Briar Events."),
            "food_delivery": ("unknown", "The page prints no delivery rule; guests may bring Brew café food into meeting rooms but that is not stated for event bays."),
            "alcohol": ("route_only", "The page describes the Brew café counter converting into a private bar for receptions, which is venue bar service; no licence or outside-alcohol rule is printed.")},
    lat_key="districthall",
)

add(
    name="District Hall — Full Assembly",
    address="75 Northern Avenue, Boston, MA 02210",
    cap=250, cap_basis="venue_claim",
    screen="confirmed", wifi="confirmed", catering="in_house_only", recording="unknown",
    cost=2800.0, cost_basis="estimated_from_rate", rate_unit="hour", hourly=350.0,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://districthallboston.org/host-an-event/",
    source="https://districthallboston.org/host-an-event/",
    source_title="Book the Space — District Hall, Boston (fetched 2026-12-01)",
    facts=("The booking page prints \"Full Assembly: 250 standing/200 theater style ... Full "
           "Assembly: $350/hour\" and that the Assembly \"can support 200 seated guests for a "
           "lecture-style presentation\" (meeting-bookings page). Included: \"WiFi, IdeaPaint walls, "
           "Projector, Bose sound system, floor outlets, dimmable high-bays and string lights, "
           "stackable chairs\". Catering is exclusively Briar Events. No alcohol rule is printed."),
    inference=("A 250-person hall at $350/hour, well above the brief's headcount but inside budget "
               "for an 8-hour hire; it would only make sense if the event needed breakout space."),
    transit=None,
    questions=[("availability", "Confirm 2027 Saturday availability for the Full Assembly."),
               ("final_quote", "Confirm the all-in cost including setup and breakdown; $2,800 is $350/hour x 8 hours."),
               ("room_assignment", "Confirm the seated capacity for a 50-person event and whether the space can be partitioned to a smaller configuration."),
               ("event_window", "Confirm the hire window and whether a 09:00-21:00 event is possible."),
               ("location", "Confirm the nearest MBTA station; the page prints 75 Northern Avenue but no station.")],
    checks={"catering": ("in_house_only", "District Hall prints an exclusive catering partnership with Briar Events."),
            "food_delivery": ("unknown", "The page prints no delivery rule."),
            "alcohol": ("route_only", "The page describes a private bar at the Brew café counter for receptions; no licence or outside-alcohol rule is printed.")},
    lat_key="districthall",
)

add(
    name="District Hall — Lounge",
    address="75 Northern Avenue, Boston, MA 02210",
    cap=150, cap_basis="venue_claim",
    screen="confirmed", wifi="confirmed", catering="in_house_only", recording="unknown",
    cost=2800.0, cost_basis="estimated_from_rate", rate_unit="hour", hourly=350.0,
    hours="Weekday 08:00-17:00 free public workspace; private events evenings and weekends",
    closing=None, window="cannot_to_5",
    window_ev=("The booking page prints \"During weekdays, our lounge operates as free, public "
               "workspace. In the evenings and on weekends, it is available to book for cocktail "
               "receptions, networking events, pop-up shops, expos, and more\" and prices the Lounge "
               "at \"$350/hour\".",
               "https://districthallboston.org/host-an-event/"),
    booking="https://districthallboston.org/host-an-event/",
    source="https://districthallboston.org/host-an-event/",
    source_title="Book the Space — District Hall, Boston (fetched 2026-12-01)",
    facts=("The booking page prints \"CAPACITY 50-150 standing\" for the Lounge and \"$350/hour\", "
           "with \"Included: WiFi, IdeaPaint walls, Projector, Bose sound system, Wall-mounted touch "
           "screen monitor\". It prints that on weekdays the Lounge is free public workspace and that "
           "\"In the evenings and on weekends, it is available to book for cocktail receptions, "
           "networking events, pop-up shops, expos\". Catering is exclusively Briar Events."),
    inference=("A 150-person lounge at $350/hour that is only bookable in the evening or at weekends, "
               "so a 09:00-17:00 weekday programme is not supported there."),
    transit=None,
    questions=[("availability", "Confirm 2027 weekend availability for the Lounge."),
               ("final_quote", "Confirm the all-in cost including setup and breakdown; $2,800 is $350/hour x 8 hours."),
               ("event_window", "Confirm the earliest weekend start time, since weekday daytime use is reserved for free public workspace."),
               ("room_assignment", "Confirm the capacity for a 50-person seated programme rather than a standing reception."),
               ("location", "Confirm the nearest MBTA station; the page prints 75 Northern Avenue but no station.")],
    checks={"catering": ("in_house_only", "District Hall prints an exclusive catering partnership with Briar Events."),
            "food_delivery": ("unknown", "The page prints no delivery rule."),
            "alcohol": ("route_only", "The page describes a private bar at the Brew café counter for receptions; no licence or outside-alcohol rule is printed.")},
    lat_key="districthall",
)

add(
    name="Artists for Humanity EpiCenter",
    address="100 West 2nd Street, Boston, MA 02127",
    cap=0, cap_basis="unknown",
    screen="unknown", wifi="unknown", catering="unknown", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://www.afhboston.org/event-venue",
    source="https://www.afhboston.org/event-venue",
    source_title="Event Venue — Artists For Humanity EpiCenter (fetched 2026-12-01)",
    facts=("The EpiCenter event page prints \"Membership: Individuals and for-profit entities hosting "
           "an event must become AFH members. Membership Fee: $1,000\" and offers a downloadable "
           "\"Event Rental Kit\". It prints no room capacity, no room rate and no seat count; the "
           "captured page describes the venue as \"one of Boston's 'hottest and greenest' event "
           "venues\" without a capacity figure. No station, screen, Wi-Fi or food rule is printed."),
    inference=("A Seaport-area arts venue with a $1,000 membership requirement and an enquiry-only "
               "rental kit; without a printed capacity it cannot be assessed against a 50-person brief."),
    transit=None,
    questions=[("capacity", "Confirm the capacity of the rentable space for a 50-person seated event; the page prints none."),
               ("cost_unknown", "Confirm the rental fee beyond the $1,000 membership, which the page prints without a room rate."),
               ("availability", "Confirm 2027 availability and whether the venue is used for AFH programmes on weekends."),
               ("event_window", "Confirm the hire window and whether a 09:00-21:00 event is possible."),
               ("screen", "Confirm whether a projector or screen is available."),
               ("wifi", "Confirm guest Wi-Fi access."),
               ("location", "Confirm the nearest MBTA station; the page prints no station.")],
    checks={"catering": ("unknown", "The page prints no catering rule."),
            "food_delivery": ("unknown", "The page prints no delivery rule."),
            "alcohol": ("unknown", "The page prints no alcohol permission.")},
    lat_key="afh",
)

# ---------------------------------------------------------------- Somerville
add(
    name="Arts at the Armory — ROOTED Café",
    address="191 Highland Avenue, Somerville, MA 02143",
    cap=52, cap_basis="venue_claim",
    screen="unknown", wifi="unknown", catering="outside_allowed", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours="Rates vary; quote from events@artsatthearmory.org", closing=None,
    window="unknown", window_ev=None,
    booking="https://artsatthearmory.org/venue-rental/rental-faqs/",
    source="https://artsatthearmory.org/venue-rental/rental-faqs/",
    source_title="Venue Rental FAQ — Arts at the Armory, Somerville (fetched 2026-12-01)",
    facts=("The Armory rental FAQ prints \"spaces ranging in size from the Rooted Café (capacity 52) "
           "to the Mezzanine (capacity 100) to the Performance Hall (capacity 395)\" and \"Rates vary "
           "according to many factors ... Please contact events@artsatthearmory.org to determine "
           "pricing\". It prints \"You can bring in any professionally prepared food (from a caterer, "
           "restaurant, supermarket, deli etc. - but nothing homemade)\" and \"Drinks need to be bought "
           "through us ... the Armory only has a beer & wine license. We cannot do a full liquor "
           "service. Events cannot bring in their own alcohol.\" The Café has \"a smaller sound system "
           "with mixer, speakers, monitors, and a limited number of microphones\"; no projector is "
           "listed for the Café."),
    inference=("A 52-seat café that matches the headcount and has unusually clear food and alcohol "
               "rules in writing; the price is a quote, not a published rate."),
    transit="Davis Square on the MBTA Red Line, about a 15-minute walk, and Magoun Square on the Green Line, about a 10-minute walk; both are named on the Armory's Getting Here page.",
    questions=[("cost_unknown", "Request a quote; the FAQ says rates vary and directs enquiries to events@artsatthearmory.org."),
               ("availability", "Confirm 2027 Saturday availability for the Rooted Café."),
               ("screen", "Confirm whether a projector and screen can be added to the Café, since the FAQ lists only a small sound system there."),
               ("wifi", "Confirm guest Wi-Fi access in the Café."),
               ("event_window", "Confirm the hire window and whether a 09:00-21:00 event is possible.")],
    checks={"catering": ("outside_allowed", "The FAQ prints that any professionally prepared food may be brought in, with no restricted caterer list."),
            "food_delivery": ("unknown", "The FAQ prints no delivery-specific rule; a City of Somerville food permit is required for public events."),
            "alcohol": ("route_only", "The Armory holds a beer and wine licence and sells drinks itself; no outside alcohol is allowed and no full-liquor service is offered.")},
    lat_key="armory",
)

add(
    name="Arts at the Armory — Mezzanine",
    address="191 Highland Avenue, Somerville, MA 02143",
    cap=100, cap_basis="venue_claim",
    screen="unknown", wifi="unknown", catering="outside_allowed", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours="Rates vary; quote from events@artsatthearmory.org", closing=None,
    window="unknown", window_ev=None,
    booking="https://artsatthearmory.org/venue-rental/rental-faqs/",
    source="https://artsatthearmory.org/venue-rental/rental-faqs/",
    source_title="Venue Rental FAQ — Arts at the Armory, Somerville (fetched 2026-12-01)",
    facts=("The FAQ prints \"the Mezzanine (capacity 100)\" and that \"Mezzanine performances can use a "
           "smaller portable PA system\". It prints the same food rule (\"any professionally prepared "
           "food ... nothing homemade\") and the same beer-and-wine-only bar rule (\"Events cannot "
           "bring in their own alcohol\"). Rates are by enquiry to events@artsatthearmory.org. No "
           "projector, screen or Wi-Fi statement is printed for the Mezzanine."),
    inference="A 100-seat mezzanine with clear food and alcohol rules; price and A/V are the open items.",
    transit="Davis Square on the MBTA Red Line, about a 15-minute walk, and Magoun Square on the Green Line, about a 10-minute walk.",
    questions=[("cost_unknown", "Request a quote for the Mezzanine; rates are by enquiry."),
               ("availability", "Confirm 2027 Saturday availability."),
               ("screen", "Confirm whether a projector and screen are available on the Mezzanine."),
               ("wifi", "Confirm guest Wi-Fi access."),
               ("event_window", "Confirm the hire window and whether a 09:00-21:00 event is possible.")],
    checks={"catering": ("outside_allowed", "The FAQ allows any professionally prepared food with no restricted caterer list."),
            "food_delivery": ("unknown", "The FAQ prints no delivery-specific rule."),
            "alcohol": ("route_only", "The Armory holds a beer and wine licence and sells drinks itself; outside alcohol is not allowed.")},
    lat_key="armory",
)

add(
    name="Arts at the Armory — Performance Hall",
    address="191 Highland Avenue, Somerville, MA 02143",
    cap=395, cap_basis="venue_claim",
    screen="confirmed", wifi="unknown", catering="outside_allowed", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours="Rates vary; quote from events@artsatthearmory.org", closing=None,
    window="unknown", window_ev=None,
    booking="https://artsatthearmory.org/venue-rental/rental-faqs/",
    source="https://artsatthearmory.org/venue-rental/rental-faqs/",
    source_title="Venue Rental FAQ — Arts at the Armory, Somerville (fetched 2026-12-01)",
    facts=("The FAQ prints \"the Performance Hall (capacity 395)\" and \"The Performance Hall has a "
           "professional-grade sound system, along with stage lights, projector and screen, mics "
           "(with stands and cables) and monitors\". The rental rate \"includes ... use of our "
           "sound/light/video systems, an event tech to run sound/light/video on the day, bar staff, "
           "and an event manager\". Food and alcohol rules are as above (professional catering "
           "allowed; beer and wine only, no outside alcohol). No Wi-Fi statement is printed."),
    inference=("A 395-seat hall with a full AV package and technician included, far larger than the "
               "brief but potentially useful if the event scales; the price is by enquiry."),
    transit="Davis Square on the MBTA Red Line, about a 15-minute walk, and Magoun Square on the Green Line, about a 10-minute walk.",
    questions=[("cost_unknown", "Request a quote; the FAQ says rates vary and directs enquiries to events@artsatthearmory.org."),
               ("availability", "Confirm 2027 Saturday availability for the Performance Hall."),
               ("room_assignment", "Confirm whether the Hall can be curtained or partitioned for a 50-person event, since its printed capacity is 395."),
               ("wifi", "Confirm guest Wi-Fi access."),
               ("event_window", "Confirm the hire window and whether a 09:00-21:00 event is possible.")],
    checks={"catering": ("outside_allowed", "The FAQ allows any professionally prepared food with no restricted caterer list."),
            "food_delivery": ("unknown", "The FAQ prints no delivery-specific rule."),
            "alcohol": ("route_only", "The Armory holds a beer and wine licence and sells drinks itself; outside alcohol is not allowed.")},
    lat_key="armory",
)

add(
    name="Somerville Public Library — Central Library Auditorium",
    address="79 Highland Avenue, Somerville, MA 02143",
    cap=0, cap_basis="unknown",
    screen="confirmed", wifi="unknown", catering="unknown", recording="unknown",
    cost=None, cost_basis="unknown", rate_unit="unknown", hourly=None,
    hours=None, closing=None, window="unknown", window_ev=None,
    booking="https://somervillepubliclibrary.org/how-do-i/reserve-a-room/",
    source="https://somervillepubliclibrary.org/how-do-i/reserve-a-room/",
    source_title="Reserve a Room — Somerville Public Library (fetched 2026-12-01)",
    facts=("The library page prints \"The Board of Library Trustees allows the use of the Auditorium in "
           "the Central Library for civic, educational, philanthropic, and recreational purposes "
           "having a substantial nexus to the Somerville community. It is equipped with a "
           "ceiling-mounted projector, speakers, pull-down screen, and laptop, for your use.\" It "
           "then prints \"We are not currently accepting reservation requests for the Central Library "
           "Auditorium ... Requests are expected to reopen on January 19, 2027.\" No capacity, fee or "
           "hire window is printed on the captured page."),
    inference=("A free, AV-equipped civic auditorium whose booking window is closed until 19 January "
               "2027 and whose capacity is unpublished; it cannot be assessed for a 50-person brief "
               "until both are resolved."),
    transit=None,
    questions=[("capacity", "Confirm the Auditorium's seated capacity; the library page prints none."),
               ("availability", "Confirm the booking process when requests reopen on 19 January 2027, and whether a 2027 date can be held."),
               ("booking_terms", "Confirm the fee, if any, and the Somerville-nexus eligibility rule for a Boston-wide AI event."),
               ("cost_unknown", "Confirm whether the Auditorium is free of charge; the captured page prints no fee."),
               ("wifi", "Confirm guest Wi-Fi access."),
               ("event_window", "Confirm the bookable hours and whether a 09:00-17:00 Saturday hire is possible."),
               ("location", "Confirm the nearest MBTA station; the page prints an address but no station.")],
    checks={"catering": ("unknown", "The library page prints no catering rule."),
            "food_delivery": ("unknown", "The page prints no delivery rule."),
            "alcohol": ("unknown", "The page prints no alcohol permission.")},
    lat_key="somlib",
)


def build():
    out = []
    for r in RECORDS:
        kinds = [q[0] for q in r["questions"]]
        texts = [q[1] for q in r["questions"]]
        lat = lon = None
        geo_url = None
        geo_tier = None
        if r["lat_key"]:
            lat, lon, matched = geo(r["lat_key"])
            geo_tier = "building"
            geo_url = ("https://geocoding.geo.census.gov/geocoder/locations/onelineaddress"
                       "?address=" + matched.replace(" ", "%20") +
                       "&benchmark=Public_AR_Current&format=json")
        rec = {
            "name": r["name"],
            "city_slug": CITY,
            "address": r["address"],
            "capacity_comfortable": r["cap"],
            "capacity_basis": r["cap_basis"],
            "screen_status": r["screen"],
            "wifi_status": r["wifi"],
            "catering_policy": r["catering"],
            "recording_suitability": r["recording"],
            "estimated_cost_usd": r["cost"],
            "cost_basis": r["cost_basis"],
            "cost_local_amount": r["cost"],
            "cost_local_currency": ("USD" if r["cost"] is not None else None),
            "hourly_rate_usd": r["hourly"],
            "estimated_hours": (8 if r["cost_basis"] == "estimated_from_rate" else None),
            "rate_estimate_note": ("Printed hourly rate x 8 hours for the 09:00-17:00 fallback window; "
                                   "not a quoted Saturday price." if r["cost_basis"] == "estimated_from_rate" else None),
            "hourly_rate_local": r["hourly"],
            "rate_currency": ("USD" if r["hourly"] is not None else None),
            "booking_url": r["booking"],
            "cost_rate_unit": r["rate_unit"],
            "opening_hours": r["hours"],
            "closing_time": r["closing"],
            "max_booking_hours": None,
            "event_window_status": r["window"],
            "event_window_evidence": ({"url": r["window_ev"][1], "title": r["source_title"],
                                       "accessed_on": ACCESS, "claim": r["window_ev"][0]}
                                      if r["window_ev"] else None),
            "latitude": lat,
            "longitude": lon,
            "verification_question_kinds": kinds,
            "verification_questions": texts,
            "source_url": r["source"],
            "source_title": r["source_title"],
            "accessed_on": ACCESS,
            "needs_human_verify": True,
            "evidence": {
                "observed_facts": r["facts"],
                "inference": r["inference"],
                "geo": geo_url,
                "geo_tier": geo_tier,
                "transit": r["transit"],
                "decision_checks": {
                    "catering": {"state": r["checks"]["catering"][0], "basis": r["checks"]["catering"][1]},
                    "food_delivery": {"state": r["checks"]["food_delivery"][0], "basis": r["checks"]["food_delivery"][1]},
                    "alcohol": {"state": r["checks"]["alcohol"][0], "basis": r["checks"]["alcohol"][1]},
                },
            },
        }
        if not r["transit"] and "location" not in rec["verification_question_kinds"]:
            rec["verification_question_kinds"].append("location")
            rec["verification_questions"].append(
                "Confirm the nearest MBTA station and walking route; no station is printed on the captured operator page.")
        out.append(rec)
    with open(os.path.join(HERE, "..", "venues.raw.json"), "w") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    print("wrote", len(out), "venue records")


if __name__ == "__main__":
    build()
