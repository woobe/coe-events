# Evidence summary — Raleigh–Durham 2027, Run A

Access date for every source: **2026-12-14**. Work root `/home/joe/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit, no registry edit, no memory-bank edit (the worker-memory rule applies: this card never touched `memory_bank.md`, `memory_archive.md`, Hermes memory or the fact store). Currency USD, sources read in English.

## 1. What was produced

- `venues.raw.json` — **28 venue records from 23 operator source pages**, schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`, exit 0) and per record (28 of 28 pass, exit 0 each), **28 of 28 with a numeric coordinate** traceable to a saved geocoder response under `captures/geo/` (26 records backed by US Census Geocoder responses, 2 by saved Nominatim responses at locality-area precision: Trophy Brewing Maywood Hall and Top Box at Boxyard RTP; both Census lookups failed and are recorded as failed lookups inside those responses).
- `venues.shortlist.json` — scorer output (`score_venues.py`, exit 0): **0 eligible / 10 shortlist_ready / 18 lead** (budget USD 5,000, attendance 50, 8-hour fallback window, scorer date pinned to the research access date 2026-12-14). Output md5: **d8f0945f83584fe719fff783814c056c**; row count 28 (0 + 10 + 18). Fix round: the four added accessibility questions moved Aloft Durham Downtown — Tactic A from shortlist_ready to lead (the other three rooms already carried material capacity questions); the pre-fix shortlist was reproduced byte-identically at md5 8ae8199cbc148b1870d475ac6e0bd377.
- `venues.closed.json` — **1 record**: Red Hat Amphitheater (current site), final show Friday Oct. 23, 2026 per the captured WRAL article; the replacement venue is "on track to open in June 2027" (month only, no exact date — declared gap, not a calendar row). Not scored.
- `communities.raw.json` — **12 records**: 4 active (AI Tinkerers Raleigh, Deep Learning RTP, Research Triangle AI, Triangle Startup Collective) and 8 intermittent; **12 of 12 carry a stored public contact route**. No record makes a co-host commitment. Validated `PASS ... [local_community]`, exit 0.
- `calendar_conflicts.json` — **3 organiser-dated 2027 rows**, all kind `related` with relevance `ai` and 0 `major_other` rows: All Things AI 2027 (April 18–20, 2027, Atlantic Union Bank Convention Center), Security in the AI World with Andrew Parker (Jan 11, 2027, Raleigh Founded), and the Physical AI Meetup online network event (Jan 13, 2027, Online). Validated `PASS ... [calendar_conflict]`, exit 0. Exclusions are declared with reasons in `source_uncertainty_notes.md`.
- `photos.raw.json` — inventory for all 28 rooms: **14 operator image records across 5 rooms** (ReCity Renaissance Lounge 2, The Bridge 3, PNC Triangle Club 3, Interior Spaces 3, Rye Bar private dining 3), all withheld=false, each live-checked HTTP 200 with an `image/jpeg` content type on 2026-12-14; **23 rooms have no image that identifies the room**, listed by name in `rooms_without_image` without a per-room reason.
- `city_input.json`, `reviewed-inputs.json`, `venue_discovery_log.md`, `community_discovery_log.md`, `source_uncertainty_notes.md`, `fx_evidence_2026-12-14.md`.
- `captures/` — every cited page plus 23 saved geocoder responses (21 Census, 2 Nominatim) and `INDEX.md` mapping file to URL.

Cluster spread: **Raleigh Downtown/Cameron Village 10** (Rye Bar, University A, Magnolia Room I, Nest event packages, Tucker House, Stockroom at 230, Market Hall, Museum Lobby Gallery, Museum Woman's Club Classroom, Maywood Hall & Garden — all Downtown; the Cameron Village sub-cluster returned no room-level lead and is declared), **Durham Downtown 10** (The Bridge, PNC Triangle Club, Interior Spaces, Chamber event space, Fullsteam Theater, Stoker Club, ReCity Lounge, ReCity main space, Durham Hotel Mezzanine, Aloft Tactic A), **Durham Research Triangle 3** (Marriott RTP Edison A, Hilton Trustees 1, Top Box), **Cary/Chapel Hill 5** (Cary Arts Principal's Hall, Studio M10, Marcus Dry Room; AC Chapel Hill Rosemary Room; Blue Hill Great Hall).

## 2. Real yield, and why it looks like this

Raleigh–Durham is a **hotel-and-municipal rate market plus an inquiry-first private market**. Hotels publish room-by-room capacity tables (JSON-LD `maximumAttendeeCapacity`) and withhold the hire rate; the two municipal lanes (City of Raleigh, Town of Cary) publish hourly rates; private venues publish capacity bands and fee structures with figures only where the operator chooses to print them.

- **Price is published for 12 of 28 rooms.** The priced set runs from **USD 408** (Cary Arts Center Studio M10, resident rate USD 51/hr x 8) to **USD 5,000** (Historic Market Hall, low end of the printed "Venue Rental Fee: $5,000 to $7,500" range). Rye Bar records **USD 3,800** = the printed "$3500 food and beverage purchase plus $300 room rental" (sum stated in evidence). No recorded amount exceeds the USD 5,000 soft budget; Historic Market Hall's printed USD 10,000-and-up F&B minimum is evidence, not a stored cost. 16 records print no rate and carry a `cost_unknown` question. All prices are USD: no FX conversion anywhere (`fx_evidence_2026-12-14.md`).
- **Capacity is usually at or above the brief.** Rooms at or near 50: Rye Bar (50 seated), Sheraton Magnolia Room I (50), Nest (seated up to 50), Tucker House (50 seated), Stockroom (seats 50–175), Market Hall (50–700), Museum Lobby (50 seated), Museum Classroom (50), Maywood Hall (50–200), The Bridge (50–225), PNC Triangle Club (50–250), Interior Spaces (50–200), ReCity Lounge (50), Durham Hotel Mezzanine (50 theater), Aloft Tactic A (50), Hilton Trustees 1 (50 theater), AC Rosemary (50), Cary Principal's Hall (50 theater), Cary Studio M10 (50 theater). Above the brief: University A (75), Chamber (60), Fullsteam Theater (100), Stoker Club (150), ReCity main (225), Marriott RTP Edison A (80), Cary Marcus Dry (100), Blue Hill Great Hall (classroom 100). Below 50 with the real figure kept: **Top Box (seated around 40, standing a tight 200)** — shortfall declared, `capacity` question attached.
- **The 09:00 start is the binding constraint.** 20 records print no hire window and are graded `unknown`. Tucker House opens at 10:00 (10 a.m.–11 p.m. daily, 4-hour minimum) — `allows_to_6` with the 09:00 gap declared. The Museum galleries rent 4 p.m.–midnight on weekdays (8 a.m.–12 p.m. Sunday mornings) — `cannot_to_5`; the Classroom is "available any time" — `allows_to_6`. Cary Arts Center rooms open 9 a.m. Mon–Sat (Sunday 1 p.m.) — `allows_to_6`. Blue Hill's Monday–Thursday window runs to 11:30 pm (`allows_to_6`); its Friday/Saturday–Sunday "after 5pm" rate has no printed end time. Nest prints business hours 7am–6pm Monday–Friday — `allows_to_6` with the event-hire question attached.
- **Transit is the weakest field: 0 of 28 captured venue pages name a rail or bus stop.** Every record carries an explicit per-record unknown in `evidence.transit` with a question; no stop is inferred from an address.
- **Alcohol is a route on 8 of 28 records and unknown on 20.** Printed routes: Tucker House ($100 alcohol permit fee), The Stockroom (BYO alcohol served by Empire Eats bar staff), The Bridge and Interior Spaces (Bull City Hospitality exclusive alcohol vendor for American Tobacco Campus), the three Cary Arts Center rooms (alcohol damage deposit $150), Blue Hill ("Alcohol permitted with permit"). No capture prints a room-level event-licence route; the Hilton page prints "The available information does not specify the venue's alcohol-service policy." Per the standing rule, brewery and hotel bars are never recorded as room-level yeses without a printed permission.
- **Catering and food delivery are separate checks on all 28 records** (`evidence.decision_checks`): catering outside_allowed 7, in_house_available 12, in_house_only 1 (Rye Bar), unknown 8. Food delivery is a blind spot: 27 of 28 unknown; Blue Hill prints "Bring your own food, call in a caterer" (recorded yes with the whole quote).
- **Technical readiness.** Screen is confirmed on 11 rooms (Bridge, PNC Triangle Club, Chamber, Fullsteam Theater, ReCity main, Durham Hotel Mezzanine, Top Box, Blue Hill Great Hall, Trophy Maywood, Marriott RTP, plus the hotel AV-list records are graded per their printed room-level evidence — every confirmation names its capture in `evidence.observed_facts`). Wi-Fi is confirmed on 9. Recording is confirmed nowhere; all 28 carry a recording question.
- **Accessibility.** 12 rooms print an access statement or amenity (Tucker House ramp + single-stall restroom; Stockroom "Accessible for varying levels of mobility"; the two ReCity rooms "Fully accessible ADA entrances, restrooms, and seating"; Trophy "all one level and is fully accessible"; the Museum's two rooms via the Eventective listing "ADA/ACA Accessible: true"; Rye Bar's directory "Handicap Accessible"; the three ATC rooms' elevator/street-level bullets; Historic Market Hall's printed "not handicap accessible" note for the Park/Market View suites). The other 16 records print nothing and carry an explicit unknown plus an `accessibility` verification question; the 16 no-statement rooms are named in a declared gap in `reviewed-inputs.json`. Twelve of the 16 carried the question at round 1; the four hotel rooms (University A, Magnolia Room I, Tactic A, Edison A) received the standard question in this fix round.

## 3. Tier and score output (verbatim)

```
eligible: 0
shortlist_ready: 10
lead: 18
top selectable: City of Raleigh Museum — Woman's Club of Raleigh Classroom (Lower Level) (score 0.7648, tier shortlist_ready)
```

The 10 `shortlist_ready` rooms carry no material verification question and their remaining gaps are soft (availability, cost confirmation, window, screen/Wi-Fi). Each of the 18 `lead` rooms carries at least one material verification question: the 16 no-statement rooms all carry an accessibility question (the four hotel rooms received the standard question in the fix round; Aloft Tactic A thereby moved from shortlist_ready to lead), Tucker House and Historic Market Hall carry room-level accessibility confirmation questions against their printed partial evidence, and University A, Magnolia Room I, the Chamber Event Space, Edison A, Top Box and Blue Hill Great Hall additionally carry capacity questions. No `eligible` tier is claimed: eligible needs confirmed screen **and** Wi-Fi **and** a sourced cost **and** no open questions, and no record has all four.

Scorer md5 and validator exits are recorded in the handoff: `venues.shortlist.json` md5 **d8f0945f83584fe719fff783814c056c** (fix round; round-1 md5 8ae8199cbc148b1870d475ac6e0bd377); `validate_schema.py venue` exit **0** (whole array and 28 of 28 per-record); `local_community` exit **0** (12 of 12); `calendar_conflict` exit **0** (3 of 3); `score_venues.py` exit **0**, 28 rows scored.

## 4. Verification output

```
venue records: 28
validator: PASS (venue), PASS (local_community), PASS (calendar_conflict)
numeric coordinates: 28/28 (26 Census address tier, 2 Nominatim locality-area tier)
geo responses saved: 23 in captures/geo/ (20 distinct responses back the 28 scored rooms — shared hotel/campus/multi-room addresses — plus cambridge_house for the declared closed lead and the two failed Census lookups retained as evidence)
records with a printed price or rate: 12   unpriced: 16
records naming a transit stop on their own page: 0   explicit unknown: 28
event-window status sourced: 8 (7 allows_to_6, 1 cannot_to_5 for the Museum galleries)   unknown: 20
screen confirmed: 11   Wi-Fi confirmed: 9   recording confirmed_good: 0
alcohol route_or_permit: 8/28   alcohol unknown: 20/28   alcohol yes-without-route: 0/28
food-delivery answered: 1/28 (Blue Hill "Bring your own food")   delivery unknown: 27/28
catering: outside_allowed 7 / in_house_available 12 / in_house_only 1 / unknown 8
decision_checks present (catering, food_delivery, alcohol): 28/28
over soft budget: 0
capacity basis: seated 9 / venue_claim 19 (every figure quoted from its capture)
communities: 12 (4 active, 8 intermittent) with 12 stored contact routes
calendar rows: 3 (3 related, 0 major_other)
closed venues: 1
```

Photos (`photos.raw.json`):

```
rooms inventoried: 28
unique operator images kept: 14 (14 image records across 5 rooms, 14 unique URLs)
rooms with >=1 verified image: 5
rooms with 0: 23
view_kind: 14 interior
```

`view_kind` is asserted only where the operator's own filename or alt text names the room or venue interior; nothing is labelled from a visual inspection (no vision tooling in this lane). Every kept image was live-checked on 2026-12-14 (HTTP 200, `image/jpeg`). The 23 rooms without an identifying image are listed by name in `photos.raw.json.rooms_without_image`; the file carries no per-room reason.

## 5. Calendar yield and holiday interaction

Three organiser-dated 2027 rows, each read from the organiser's own captured page (quotes verbatim in `calendar_conflicts.json`):

- **All Things AI 2027** — 2027-04-18..20, at the Atlantic Union Bank Convention Center (Raleigh). Kind `related`, relevance `ai`, conflict severity `high` (the region's flagship AI conference, same builder crowd).
- **Security in the AI World with Andrew Parker** (Triangle Startup Collective) — 2027-01-11, 6:00 PM EST, Raleigh Founded, 509 W North St Suite 224. Kind `related`, relevance `ai`, severity `medium`.
- **Physical AI Meetup: General Purpose Robots** (Raleigh AI/ML/CV group's network event) — 2027-01-13, 12:00 PM EST, Online. Kind `related`, relevance `ai`, severity `low` (no physical venue).

Holiday interaction — registry edition **e03d9ce2** only, keys `US` and `US-NC:raleigh-durham`, copied verbatim from the registry rows (never from prose):

- **US (federal):** one coverage row attesting 2027-01-01..2028-01-07 (OPM 2027 and 2028 schedules) and 12 holiday rows. In 2027 every observed federal holiday falls on a Monday–Friday weekday: New Year's Day Fri 1 Jan; MLK Day Mon 18 Jan; Washington's Birthday Mon 15 Feb; Memorial Day Mon 31 May; Juneteenth observed Fri 18 Jun (Sat 19 Jun substitute); Independence Day observed Mon 5 Jul (Sun 4 Jul substitute); Labor Day Mon 6 Sep; Columbus Day Mon 11 Oct; Veterans Day Thu 11 Nov; Thanksgiving Thu 25 Nov; Christmas Day observed Fri 24 Dec (Sat 25 Dec substitute); plus the 31 Dec 2027 observance of New Year's Day 2028 (Fri). Since no date is selected, all of these fall on candidate weekdays; each is recorded with its observance flag from the registry row.
- **US-NC:raleigh-durham (WCPSS):** three coverage rows — WCPSS-COV-01 2027-01-01..2027-06-09 (dated_table), WCPSS-COV-02 2027-06-10..2027-08-22 (derived_complement, needs_human_verify true — **provisional span, declared gap**), WCPSS-COV-03 2027-08-23..2028-01-07 (dated_table) — and 21 school-day rows whose spans are copied verbatim: winter recess tail 2026-12-21..2027-01-01; MLK 2027-01-18; teacher workday 2027-01-19; weather reserve 2027-02-15; teacher workday 2027-03-10; unnamed closure 2027-03-26; spring recess 2027-03-29..2027-04-02; weather reserve 2027-04-05; teacher workday 2027-05-17; Memorial Day 2027-05-31; teacher workdays 2027-06-10..2027-06-11; summer break 2027-06-10..2027-08-22 (derived); teacher workdays 2027-08-16..2027-08-20; Labor Day 2027-09-06; teacher workday 2027-09-27; weather reserve 2027-10-11; teacher workday 2027-11-02; Veterans Day 2027-11-11; teacher workday 2027-11-24; Thanksgiving recess 2027-11-25..2027-11-26; winter break 2027-12-20..2028-01-03. The school year therefore runs 2027-01-01 through 2027-06-09 and 2027-08-23 through 2027-12-31 within the calendar window, with the derived summer span flagged.
- No US-NC state-office rows are used for this city (the registry lane exists but the approved inputs for this card are `US` and `US-NC:raleigh-durham` only).

## 6. Event-source sweep (checked every time)

- `miragather.com`, `miragather.com/?tab=side`, `miragather.com/ai` — captured (HTTP 200; 2,029,105 / 2,029,105 / 1,458,792 bytes). The `/ai` page's `__NEXT_DATA__` carries 91 dated 2027 event rows globally; **0 mention Raleigh, Durham, Chapel Hill, Cary or North Carolina**, so no local row is recorded.
- `aitinkerers.org/all_cities` — captured as a **Cloudflare challenge shell** ("Just a moment...", 5,352 bytes) and recorded as such; the `raleigh.aitinkerers.org` chapter page was captured instead and prints no dated 2027 event ("Raleigh Next: Thu").
- `luma.com/decentralized_ai_events?period=past` — captured (HTTP 200, 122,006 bytes): the owner's calendar prints 8 past event start timestamps (2025-03-29, 2025-05-17, 2025-09-20, 2026-01-27, 2026-03-21, 2026-05-30, 2026-09-26, 2026-10-10), `upcoming_event_count` 0 and **no 2027 date**, so no row is recorded.

Every captured organiser-dated event either appears in `calendar_conflicts.json` with its printed venue and capture, or is declared with its exclusion reason in `source_uncertainty_notes.md`.