import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
A = '2026-12-01'
V = json.loads((BASE / 'venues.raw.json').read_text())

photos = {
 'generated_on': A,
 'note': ('Operator-published images only. view_kind is asserted only where the operator\'s own alt text or filename names '
          'the building, room or setting; nothing is labelled from a visual inspection. Images are hotlinked from the operator '
          'page that offers the room and are not copied into the repository.'),
 'venues': {
   'B & M Theocharakis Foundation — Auditorium': [{
     'url': 'https://thf.gr/wp-content/uploads/2025/09/αμφιθέατρο-scaled.jpg',
     'source_page': 'https://thf.gr/en/venue-hire',
     'alt': '',
     'alt_basis': 'no alt text on the operator page',
     'view_kind': 'interior',
     'view_kind_basis': 'operator filename "αμφιθέατρο" (amphitheatre/auditorium) on the venue-hire page section for the Auditorium',
     'hotlink_ok': True,
     'verified': {'status': 200, 'content_type': 'image/jpeg', 'checked_on': A},
     'rights': 'Operator-published image; hotlinked from the Foundation venue-hire page, not copied into the repository and no further licence claimed',
     'rights_basis': 'operator_page', 'withheld': False}],
   'Athens Meeting Rooms — Agora Lounge': [{
     'url': 'https://images.squarespace-cdn.com/content/v1/6772acab62cac66213b2094b/57c8512e-3c5e-476e-b01b-b8f23d49b82b/AGORA+-+CLASSROOM+SET+UP.jpg',
     'source_page': 'https://www.athensmeetingrooms.com/agora',
     'alt': 'AGORA - CLASSROOM SET UP.jpg',
     'alt_basis': 'operator alt text',
     'view_kind': 'interior',
     'view_kind_basis': 'operator alt text and filename name the Agora room in a classroom layout',
     'hotlink_ok': True,
     'verified': {'status': 200, 'content_type': 'image/webp', 'checked_on': A},
     'rights': 'Operator-published image; hotlinked from the Agora Lounge page, not copied into the repository and no further licence claimed',
     'rights_basis': 'operator_page', 'withheld': False}],
   'MEROPION (COCO-MAT Athens BC) — Event Venue': [{
     'url': 'https://www.meropion.com/sites/default/files/teaser/dionysiou_aeropagitou_45_event_space_details_01.jpg',
     'source_page': 'https://www.meropion.com/services',
     'alt': 'The Details Of MEROPION',
     'alt_basis': 'operator alt text',
     'view_kind': 'unknown',
     'view_kind_basis': 'operator filename names the address and "event space details" only; it does not state interior or exterior',
     'hotlink_ok': True,
     'verified': {'status': 200, 'content_type': 'image/jpeg', 'checked_on': A},
     'rights': 'Operator-published image; hotlinked from the MEROPION details page, not copied into the repository and no further licence claimed',
     'rights_basis': 'operator_page', 'withheld': False}],
 },
}
named = set(photos['venues'])
photos['rooms_without_image'] = [v['name'] for v in V if v['name'] not in named]
(BASE / 'photos.raw.json').write_text(json.dumps(photos, ensure_ascii=False, indent=1))
print('imaged rooms', len(named), 'without', len(photos['rooms_without_image']))

city_input = {
 'city_slug': 'athens-gr',
 'city_name': 'Athens',
 'country': 'Greece',
 'target_date': None,
 'date_window': '2027-01-01 to 2027-12-31',
 'target_attendance': 50,
 'currency': 'EUR',
 'currency_assumptions': [
   'No venue in the captured set publishes a room-day rate, so no euro amount is converted to USD and no venue carries an estimated cost. Every priced-looking line (an hourly floor, "€ + ΦΠΑ / την ώρα", or "by arrangement") is recorded as evidence text with cost_basis unknown rather than converted.',
   'The published hourly floors that do exist are meeting-room rates, not 50-person room rates: Athens Meeting Rooms advertises spaces "from 20€/hr" and ViOS meeting rooms start at 20€/hr (Downtown) and 25€/hr (Marousi) with a four-hour billing cap. Neither is treated as the rate for the rooms recorded here.',
   'Scoring therefore runs with a null cost for all 23 records; the scorer gives the deterministic 0.5 budget factor to a null cost. A USD conversion will be added in the store-build card if a written quote is obtained.',
   'Scoring uses the 8-hour fallback window (09:00-17:00), matching the period bundle contract that accepts only 8 or 9 hours. The scorer event date is the research access date 2026-12-01 because no 2027 date is selected. No 2027 date is selected, ranked or recommended.'],
 'workflow_phase': 'venue',
 'budget_usd': 5000.0,
 'research_completed_on': A,
 'holiday_and_school_context_note': (
   'Only the GR (Greek public holidays) and GR:attica (Attica prefecture school calendar) rows in the plan-event holiday registry edition '
   'school_holidays (installed copy, sha256 a76f6ff1c13ce486ffcb1a6f61daf586644cb318e23c22835b0648a0c2ae9aa5, read 2026-12-01) are used for date context; no other holiday source is cited. '
   'GR covers 2027-01-01..2028-01-07. GR:attica covers 2026-09-01..2027-06-21 and the summer 2027-06-22..2027-08-31; the 2027-28 school year (2027-09-01..2028-01-07) is an audited unpublished unknown because the 2027/28 operation circular was not published at access. '
   'No Saturday is selected, ranked or recommended.'),
 'open_questions': [
   'No date is selected, ranked or recommended in this run. The whole 2027 calendar year was swept and the venue set is date-independent.',
   '23 rooms from 12 operators were assessed across Koukaki/Acropolis (2), Syntagma/Kolonaki (6), Ilisia (2), Psirri/Omonia/Patission (7), Gazi (2), Marousi (2) and Piraeus (1). Twenty are shortlist_ready and three are leads because their published capacity is 40, below the 50-person brief.',
   'No operator in the captured set publishes a room-day rate for a 50-person room. Pricing is quote-only across the museum, hotel, co-working and municipal segments; the only printed numbers are hourly meeting-room floors (Athens Meeting Rooms from 20€/hr, ViOS 20-25€/hr) and a per-hour basis without an amount (Capital Business Center "€ + ΦΠΑ / την ώρα"). Every record therefore carries a cost unknown and a written-quote question.',
   'The 09:00-21:00 window is published in writing by only two operators: Athens Meeting Rooms prints "Monday-Sunday 08:00 - 24:00" and covers the full 12-hour day; Piraeus Business Center prints "M-F: 09.00 – 17.00", which covers the 8-hour fallback only. Every other record prints no hire window at all.',
   'Transit is the weakest field: 3 of 23 rooms name a station on their own captured page. Athens Meeting Rooms\' Agora Lounge and Halls 2 & 3 print "Panepistimiou - 6 minutes / Monastiraki - 8 minutes"; ViOS Downtown prints "5 minutes away from the Panepistimio or Omonia stop". The other 18 records carry an explicit per-record unknown and no stop is inferred from an address.',
   'Catering is answered on 13 of 23 records (all in-house or in-house-available): eight by an explicit operator rule or menu, and the hotel records by a published banquet route. Food delivery is unknown on all 23. Alcohol is unknown on all 23: no Athens venue page captured here publishes an alcohol rule for a rented room.',
   'Screen is confirmed on 12 rooms and Wi-Fi on 10. Recording suitability is confirmed_good on one room (Theocharakis Auditorium: "livestreaming, recording, and video facilities") and likely_good on three (Cycladic Auditorium, Technopolis INNOVATHENS, Technopolis Gasholder 1, Piraeus Orange Hall); it is unknown on the rest.',
   'Five operator lanes were blocked and are declared rather than recorded: the Acropolis Museum (Cloudflare "Just a moment" on curl and headless), Benaki Museum Pireos 138 (HTTP 403), Onassis Stegi (HTTP 403), SNFCC (HTTP 403) and Zappeion (HTTP 403). The Acropolis Museum auditorium (204 seats) and Benaki Pireos amphitheatre (300 seats) are therefore declared gaps, not records.',
   'Eleven communities are recorded: three have dated in-person events on 2026-12-02 (Athens Python Meetup), 2026-12-12 (GDG Athens DevFest) and across December 2026 (SuiHub Athens, 22 dated events) and all fall just after the research access date, so all eleven are graded intermittent under the schema rule that counts only dates on or before accessed_on. Each carries a public contact route.',
   'Six organiser-dated 2027 rows are recorded: ECAI 2027 (2-7 October, Megaron and NKUA), Devoxx Greece 2027 (15-17 April, Megaron), EACL 2027 (9-14 March, venue not printed), Athens SEO 2027 (12-15 May, Ellinikon Experience Centre), HAICAI 2027 (15-16 April, University of West Attica) and Panathēnea 2027 (26-28 May, venue not printed; logistics flag only).',
   'The Athens Authentic Marathon 2027 is widely reported for 13-14 November 2027 but the race organiser\'s own page did not print a 2027 date at access, so no row is asserted.',
   'The Greek public-holiday layer puts Orthodox Easter Monday on 2027-05-03, and the Attica school Easter break runs 2027-04-26..2027-05-07: April and May are the two months where a weekday event collides with both a national holiday cluster and a two-week school closure.',
   'No venue is a booking, a hold or a partner commitment; every price is unpublished or a published hourly floor, never a written quote.'],
 'recommendation': {
   'selected_venue': None,
   'rationale': 'Run A evidence package only. No venue is selected and no date is proposed; Joe decides both from the evidence. The scorer\'s tiers are recorded in venues.shortlist.json at the 8-hour fallback window.'}
}
(BASE / 'city_input.json').write_text(json.dumps(city_input, ensure_ascii=False, indent=1))
print('city_input written')
