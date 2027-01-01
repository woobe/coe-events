# Venue discovery log — Raleigh–Durham 2027, Run A

Access date for every fetch: **2026-12-14**. Work root `/home/joe/repo_dev/coe-events`, research only.

## Search floor: 11 distinct web searches

1. "Raleigh downtown event space rental 50 people capacity price"
2. "Durham NC event venue rental small meeting room 50 guests American Tobacco"
3. "Cary Arts Center Chapel Hill event space rental capacity rates"
4. "Chapel Hill NC event space rental room capacity 50 people"
5. "Durham hotel meeting room rental capacity 50 downtown Raleigh Hilton Sheraton Marriott"
6. "Research Triangle Park Raleigh Durham conference room rental hourly rate venue"
7. "Cameron Village Raleigh meeting room event space rental historic"
8. "Raleigh Durham NC event venue permanently closed 2026 closing letter"
9. "\"AI Tinkerers\" Raleigh Durham chapter meetup" (community sweep, also used for venue leads)
10. "Raleigh Durham AI machine learning meetup community group 2026" (community sweep)
11. "Triangle startups community Raleigh Durham Web3 blockchain data science groups contact" (community sweep)

## District sweep (captures taken per district)

- **Raleigh Downtown / Cameron Village (10 records):** Marriott Raleigh City Center (Rye Bar private dining via the PartySlate directory capture + the Marriott operator events page), Sheraton Raleigh Hotel, Nest Raleigh + SPACES, Tucker House (Wayback snapshot; live page 403), The Stockroom at 230 (Empire Events), Historic Market Hall, City of Raleigh Museum (Lobby Gallery + Woman's Club Classroom; raleighnc.gov 403, r.jina.ai capture + Eventective listing for the address), Trophy Brewing Maywood Hall & Garden. The Cameron Village sub-cluster returned no room-level lead: search 7 surfaced only directory indexes (raleighnc.gov parks-rentals, coworkingcafe, giggster, visitraleigh) with no Cameron Village room page, and the gap is declared in `source_uncertainty_notes.md`.
- **Durham Downtown (10 records):** American Tobacco Campus rooms via cbc-events.com (The Bridge, PNC Triangle Club, Interior Spaces Crowe/Fowler corridors; campus address 300 Blackwell St from the Discover Durham capture), Greater Durham Chamber of Commerce (324 Blackwell St), Fullsteam ATC (Theater + Stoker Club, 320 Blackwell St), ReCity Network (Renaissance Lounge + main event space, 112 Broadway; live curl capture JSON-LD only, r.jina.ai capture carries the rate figures), The Durham Hotel (Mezzanine Room, 315 E. Chapel Hill St), Aloft Durham Downtown (Tactic A, 345 Blackwell St).
- **Durham Research Triangle (3 records):** Marriott Raleigh Durham Research Triangle Park (Edison A, 4700 Guardian Dr), Hilton Durham near Duke University (Trustees 1, 3800 Hillsborough Rd, Cvent venue capture), Top Box at Boxyard RTP (900 Park Offices Dr, topbox.vip capture; Census geocoder returned no match, saved Nominatim response backs the pin).
- **Cary / Chapel Hill (5 records):** Cary Arts Center (Principal's Hall, Studio M10, Marcus Dry Room; carync.gov 403, r.jina.ai captures of the rental-information page and the Room Rental Guide PDF updated 8.3.26), AC Hotel Chapel Hill Downtown (Rosemary Room, 214 W Rosemary St), Blue Hill Event Center (Great Hall, 200 S Elliott Rd).

## Closed-venue lane

- Red Hat Amphitheater (current site): WRAL capture (`redhat_wral.html`, HTTP 200, 63,304 bytes) prints the final show on Friday, Oct. 23, 2026 and the replacement "on track to open in June 2027". Kept in `venues.closed.json`, not scored.
- The Cambridge House Raleigh (407 N Person St) surfaced in search 8 as "Permanently closed" on Google Maps, but the captured place page (`cambridge_house_maps.html`, HTTP 200, 205,964 bytes) rendered as a client shell with no readable closure text; declared in `source_uncertainty_notes.md` rather than kept as a closed record. A saved Census geocoder response for the address exists at `captures/geo/cambridge_house-census.json` and backs no scored room.

## Yield

28 venue records + 1 closed record = 29 leads assessed; 28 scored, 1 closed separated. 23 distinct operator source pages were captured (plus directory, Wayback and reader-fallback captures named above). Every record carries a capacity figure or an explicit null-plus-question, three separate catering/food-delivery/alcohol checks in `evidence.decision_checks`, an access value in `evidence.access`, a transit value in `evidence.transit` (0 of 28 pages name a stop; 28 explicit unknowns), screen/Wi-Fi/recording statuses, coordinates from saved geocoder responses (26 Census + 2 Nominatim), and photos inventoried in `photos.raw.json` (5 rooms with a verified operator image, 23 rooms without).