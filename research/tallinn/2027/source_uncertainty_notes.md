# Source uncertainty notes (tallinn-ee, 2026-12-14)

- **Search backend flakiness.** Several `web_search` calls were served by a fallback
  backend after the configured `ddgs` backend failed ("No results found"); results were
  cross-checked against direct captures before any claim. A search snippet is never a
  locator: snippet-only claims are either confirmed in a capture or declared unknown
  (e.g. the-power-of.ai/exposignal "4–5 Feb 2027" for Cloud Tech Tallinn is discovery
  layer; the organiser capture prints "Schedule 4 - 5 February 2027").
- **W3N date conflict.** miragather.com prints startDate 2027-03-05 / endDate 2027-03-06
  for W3N (city Narva); the organiser page w3n.ee prints "W3N'27 - MAR 11-12 - NARVA,
  ESTONIA" and "Venue: Vaba Lava, Linda 2, Narva, 20309, Estonia". The organiser page is
  authoritative (11–12 March 2027); W3N is declared excluded because the city is Narva,
  not Tallinn (`events.json` excluded_sources).
- **Soft-fail captures kept.** hilton.com/en/.../events/ (HTTP 403),
  radissonhotels.com Collection + Olumpia meeting-events pages (HTTP 403, 15,522 bytes),
  events.musicofourdesire.com/venue/kadrioru-oranzerii (HTTP 403), spacesworks.com
  (1,159 bytes Incapsula/JS shell) and regus.com (964 bytes shell) are kept on disk as
  evidence files; the venue records cite the live ecb.ee / meetingsbooker /
  conference-expert / kadriorupark.ee captures instead (`candidates.json` dispositions).
- **visittallinn.ee pages are client-rendered.** The venue-comparison and venue pages
  (1.4 MB) render via a JS app; capacity values sit behind translation keyword ids
  ("Max capacity in the meeting room" with no inline number). The ibis BOG capacity is
  taken from ibistallinncenter.ee (printed "Theater: 50 person"), not from visittallinn.
- **Meetup member/past-event counts** print in the capture text (AI Estonia 1,806 members
  / 28 past events; Blockchain Tallinn 1,055 / 61; Mindstone 74 / 2); the rest of the
  meetup pages are client-rendered shells.
- **Estonian Web3 Chamber activity.** The ew3.ee capture prints no dated event; a
  discovery-layer LinkedIn snippet prints a November 2026 "Web3 Community Brunch"
  (Basiilik restoran). Activity status is recorded unknown with a verification question
  (`communities.json`).
- **EXAI / Estonian AI Meetup size claims.** estoniai.com prints "AI Enthusiasts 1000 +
  Expert Speakers 105 + Successful Meetups 16" as a community claim, not a dated event;
  exai.ee prints an events section ("AI Agents in Practice" workshop) without a 2027 date.
  Both carry verification questions.
- **Ülemiste booking-widget strings.** The reservation system prints
  "Reservations cannot be made during holidays/weekends." and lead-time rules
  ("Seminariruumid tuleb broneerida vähemalt 24 tundi ette..."). These are booking-system
  validation strings, quoted verbatim in `venues/*.json` notes; they are not asserted as
  the venue's daily opening hours (event_window_status stays `unknown`).
- **Hilton room-table column ambiguity.** The ecb.ee Hilton room table prints
  "Meeting Room Theatre Class Board Reception Banquet Area (m²)" with rows such as
  "Las Vegas (1+2) 110 50 30 80 143"; the column mapping is ambiguous for some rows, so
  `capacity_basis` is `venue_claim` with a confirmation question
  (`venues/hilton-tallinn-park.json`).
- **Hotel Euroopa geocode.** Nominatim returned no result for both "Hotel Euroopa,
  Tallinn" and "Vaba suuru 1, Tallinn"; the pin is unsourced (null lat/lon) with the
  failed lookups recorded (`captures/geo/hotel-euroopa-nominatim.json`).
- **Cloud Tech Tallinn venue.** The organiser capture prints the dates but no specific
  venue; venue is recorded unknown with a confirmation question (`events.json`).