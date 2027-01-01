# Riyadh 2027 venue discovery log (search ledger)

Every row names the source page/capture it came from. Counts refer to `venues.raw.json` (26 rooms) and `fetchlog_all.json` (123 fetch entries). Access date 2026-12-30.

## Al Olaya (7 rooms)
- `captures/hirespace_braira_olaya.html` — Hire Space Conference Room at Braira Al Olaya, printed 50 Theatre, SAR 5,000 minimum spend.
- `captures/hirespace_braira_suites.html` — Hire Space Suites at Braira Al Olaya, printed 50 Boardroom, SAR 2,250 minimum spend (also SAR 5,000 tier).
- `captures/hirespace_olaya_towers.html` — Hire Space Meeting Rooms at Olaya Towers, 50 Theatre, SAR 875 minimum spend.
- `captures/hirespace_hyatt_faurouz1.html` — Hire Space Al Faurouz 1 at Hyatt Regency Riyadh Olaya, 100 Classroom, SAR 1,000 minimum spend.
- `captures/attnd_royal1_77.html` — Attnd Royal1 at Novotel Riyadh Al Anoud, Capacity 50, "4,500 / day" (no currency symbol printed), Onsite catering, Projector, "SUN - SAT : 9:00 AM - 5:00 PM".
- `captures/attnd_royal2_73.html` — Attnd Royal2 at Novotel Riyadh Al Anoud, Capacity 45, "4,500 / day", Onsite catering, Projector.
- `captures/nearu_regus-hamad-tower-cptlrg.html` — NearU Regus Hamad Tower Extra Large Meeting Room, 25 seats, "from SAR 362.65 / hr", Disabled access, External food and drink allowed; coordinate unsourced because Nominatim matched Al Olaya in Al Quwayiyah, not Riyadh.

## KAFD (6 rooms)
- `captures/hirespace_kafd_meeting_rooms.html` — Hire Space Meeting Rooms at KAFD, 50 Theatre, SAR 500 / Venue Fee per day, SAR 100 hourly and SAR 50 / Per Person delegate packages.
- `captures/hirespace_kafd_servcorp_cowork.html` — Hire Space Coworking Spaces at King Abdullah Financial District, 50 Reception / 70 Standing, SAR 500 / Venue Fee per day.
- `captures/hirespace_kafd_exhibition.html` — Hire Space Exhibition Hall at KAFD, 600 Theatre / 800 Standing, SAR 20,000 minimum spend (over USD 5,000 soft budget).
- `captures/enterprisehub_event.html` — Enterprise Hub KAFD Event Space, "Capacity: Up to 40 People", "SAR 1,150 / Hour"; no opening hours printed.
- `captures/executivecentre_kafd.html` — The Executive Centre KAFD 28-seat room, "SAR 1,003.00 / Hour", Sunday–Thursday 8:30 AM–6:00 PM, closed Fri/Sat, TV Set, Wi-Fi, Video Conference, catering options.
- `captures/nearu_riyadh-kafd-qg3kfe.html` — NearU Regus KAFD Extra Large Meeting Room, 25 seats, "from SAR 3,848.74 / day", Disabled access, External food and drink allowed.

## Diplomatic Quarter (7 rooms)
- `captures/hirespace_courtyard_dq.html` — Hire Space Meeting room at Courtyard Riyadh Diplomatic Quarter, 50 Theatre, SAR 500 / Venue Fee per day.
- `captures/hirespace_courtyard_alconsul1.html` — Hire Space Al Consul 1 at Courtyard Riyadh Diplomatic Quarter, 70 Standing, SAR 2,750 minimum spend.
- `captures/hirespace_radisson_dq_conference.html` — Hire Space Conference Room at Radisson Blu Hotel & Residence, Riyadh Diplomatic Quarter, 50 Theatre, SAR 500 / Venue Fee per day.
- `captures/hirespace_vivienda_vlounge.html` — Hire Space V Lounge at Vivienda DQ Riyadh, 50 Classroom / 50 Theatre / 50 U-Shaped, SAR 5,000 minimum spend.
- `captures/hirespace_marriott_alrimth.html` — Hire Space Al Rimth at Marriott Riyadh Diplomatic Quarter, 50 Standing, NO PRICE PRINTED.
- `captures/hirespace_marriott_alnafil.html` — Hire Space Al Nafil at Marriott Riyadh Diplomatic Quarter, "Up to 50 standing", NO PRICE PRINTED.
- `captures/nearu_riyadh-spaces-dq-dzvf9l.html` — NearU Spaces DQ Extra Large Meeting Room, 25 seats, "from SAR 362.65 / hr", Disabled access, External food and drink allowed.

## Al Malaz / King Saud University area (6 rooms)
- `captures/hirespace_intercity_meeting.html` — Hire Space Meeting Room at IntercityHotel Riyadh Malaz, 50 Theatre, SAR 500 / Venue Fee per day.
- `captures/hirespace_intercity_conference.html` — Hire Space Conference Room at IntercityHotel Riyadh Malaz, 50 Theatre, SAR 500 / Venue Fee per day.
- `captures/hirespace_intercity_suites.html` — Hire Space Suites at IntercityHotel Riyadh Malaz, 50 Theatre, SAR 2,125 minimum spend.
- `captures/makanat_listing_T3653.json` — Makanat listing T3653, Sard Cultural Center, "capacity":50, "rate":"from SAR 300 / hour", wifi, projector, wheelchair, "booking_path":"request".
- `captures/hirespace_corporate_governance.html` — Hire Space Corporate Governance Center at Alfaisal University, 50 Boardroom, SAR 2,000 minimum spend.
- `captures/nearu_riyadh-east-blvd-u2nzk7.html` — NearU East Blvd Extra Large Meeting Room, 25 seats, "from SAR 3,848.74 / day", Ar Rabwah (Al Malaz eastern fringe), Disabled access, External food and drink allowed.

## Discovery queries and dead ends
- Web searches targeted Makanat, Attnd, NearU, Workey, Spaces, Regus, Executive Centre, Enterprise Hub, Hire Space, Workin, Barceló, Meetat, Flaash across Al Olaya, KAFD, Diplomatic Quarter and Al Malaz / KSU. `captures/workin_riyadh.html`, `captures/workey_search.html`, `captures/spaces_riyadh.html`, `captures/regus_riyadh.html`, `captures/barcelo_olaya.html` and `captures/meetat_hall57.html` were saved but did not yield additional claim-bearing rooms with printed 50-person capacity and SAR price; no room was invented from them.
- `captures/nearu_*.html` listing pages generated 20 NearU detail captures; 4 with the printed "Extra Large Meeting Room / 25 seats" profile are included above, all flagged for capacity shortfall.
- Attnd listing `captures/attnd_listing.html` and page 2 `captures/attnd_listing_p2.html` were used to discover Royal1/Royal2/Paris75/Latifa74; only Royal1/Royal2 were retained with complete printed capacity, price and hours.

## Geocoder provenance
- Saved Photon/Nominatim responses in `captures/geo/` and `captures/geo/geo_manifest.json` back 23 of 26 rooms across 15 distinct non-empty capture files (each cited file contains the room's coordinate; two rooms sharing one capture counts once); 3 rooms are unsourced (`Royal1` and `Royal2` at Novotel Riyadh Al Anoud, `nearu_hamad_xl`). `braira_olaya.json`, `novotel_al_anoud.json` and `radisson_dq.json` are empty (`[]`) and marked `empty_response` in `geo_manifest.json`; Braira rooms cite `hyatt_regency_olaya.json` (nearest named Olaya landmark), Radisson Blu DQ cites `courtyard_dq.json` (DQ district), and Novotel has no saved geocoder response. District/neighborhood/landmark precision is declared per room; listing-text house numbers were not used as coordinates.
