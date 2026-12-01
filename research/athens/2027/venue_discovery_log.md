# Venue discovery log — Athens 2027 (Run A, accessed 2026-12-01)

Work root `/home/joe/repo_dev/coe-events`; research only — no store, page, render, publish, git or memory-bank change. Every fetch was `curl -L --compressed` with a desktop browser user agent and English/Greek `Accept-Language`; blocked pages were retried on the Playwright headless shell. Captures are in `captures/`.

## Platform lane

`references/cities.json` carries an `athens-gr` row (Athens is one of the ten new cities, not one of the 14 live stores). The platform helper resolves the city and exits 0, but the platform registry holds no active marketplace coverage for it, so it prints the fallback note. The city resolves; the coverage does not. Per the skill's fallback rule the exact note is:

> No active platform coverage in registry; standard web discovery used.

No Peerspace, Tagvenue, Eventective or Venue Report listing is cited as a record source. Marketplace pages (Hire Space, Cvent, myvenue.gr) surfaced candidates — Civitel Attik, Metropolitan Hotel, Spaces Green Plaza, Eugenides Foundation, The HUB Events — but every one of them was then checked against the operator's own site, and no record was written from a marketplace listing.

## Source-led sweep (what was opened, in order)

1. **Museum of Cycladic Art.** The venue-hire page named six spaces, the exclusive Begnis catering partner and the events@cycladic.gr route; the 2025 corporate brochure supplied the capacity-per-layout table and the AV annex supplied projectors, screens, microphones and a 100 Mbps connection. Yielded four records.
2. **B & M Theocharakis Foundation.** The venue-hire page gave the 155-seat auditorium with "livestreaming, recording, and video facilities", the 75-seated Reception Hall and the roof garden. Yielded two records.
3. **Impact Hub Athens.** The spaces page, the event-spaces page and the booking form gave four rooms (Open Space 150, Hub Deck 100+, Garden 60-70, Workshop 30-40), a projector/stage/fibre inventory and a catering extra. Yielded four records.
4. **Athens Meeting Rooms.** The homepage, the Agora Lounge page, the Halls 2 & 3 page and the booking page gave capacities per layout, a video-wall projector, the metro walking times and the 08:00-24:00 booking window. Yielded two records; the Atlas Room, Summit Room, Pindaros and Athinas Hall are smaller and were not recorded.
5. **Athens Capital Business Center.** The meeting-rooms page gave "2 to 50 people", LED screens, an hourly pricing basis without an amount and optional catering. Yielded one record.
6. **Technopolis City of Athens.** The events-venues page listed the buildings and areas; the 2024 lease catalogue (68 pages) supplied the room-by-room capacities and equipment, including INNOVATHENS "120 pax seating / 50 pax seating capacity with tables" and the 306-seat Gasholder 1 auditorium. Yielded two records.
7. **ViOS.** The event-spaces page gave four event rooms across two buildings with capacities (Downtown Hall 70, Lounge Marousi 50, Green Rooftop 40, Downtown terrace 55) and the metro sentence for Downtown. Yielded three records.
8. **Piraeus Business Center.** The conference-hall page gave the Orange Conference Hall at 50 theatre seats, the full AV inventory, "By arrangement" pricing and Monday-Friday 09:00-17:00 hours. Yielded one record — the only Piraeus room found with a published capacity.
9. **MEROPION / COCO-MAT Athens BC.** The details page gave 109 m² and the corporate layout table (boardroom 90, U-shape 50, classroom chairs 120, cabaret/classroom with desks 50) on Dionysiou Areopagitou. Yielded one record.
10. **The Golden Age Hotel.** The Greek conferences page printed a per-room capacity table (Sapfo 140 m² / 150 theatre; Erato 56 m² / 50 theatre) and the AV list including "γρήγορο WiFi". Yielded two records.
11. **This is Loco.** The events page gave the 150 m² ground floor seating 50-60, the in-house American/Mexican kitchen and the opening hours. Yielded one record.

## Opened and rejected, or blocked

- **Acropolis Museum** — the venue-hire page returned an HTTP 403 Cloudflare challenge on curl and a "Just a moment" shell on the headless browser; the auditorium's 204-seat capacity is widely reported but is not asserted here.
- **Benaki Museum Pireos 138** — HTTP 403 on curl; the 300-seat amphitheatre is a declared gap.
- **Onassis Stegi** — HTTP 403.
- **Stavros Niarchos Foundation Cultural Center** — HTTP 403 on the first attempt; the second returned a page with no venue-hire terms, so nothing was recorded.
- **Zappeion Megaron** — HTTP 403.
- **Megaron Athens Concert Hall (MAICC)** — the site answered, but the guessed rental path returned 404 and no rental page was located in the captures; not recorded.
- **Hellenic American Union** — the guessed venue-hire path returned 404; the auditorium is a lead only.
- **The HUB Events (JAVA Hall)** — the operator page prints a 300 m² hall with projector, screen and Wi-Fi but no capacity figure, so no capacity could be claimed and the record was not written.
- **Serafio City of Athens** — the municipality's page prints a 410 m² events hall and two 30-40 m² rooms but no headcount; the ACVB listing's 450-theatre figure is a third-party claim, so no record was written.
- **Electra Palace Athens** — the room-specification tables are rendered client-side and are absent from the saved HTML; no capacity could be captured, so no record was written.
- **Radisson Blu Park Hotel** — the chapter page did not respond on curl (connection reset); not recorded.
- **Athens Centre, Six d.o.g.s, Institut français, Italian Institute, AUEB, ACG, Athens Conservatoire, National Theatre** — pages answered but printed no room-hire capacity or terms in the captures; not recorded.
- **Exarchia lane (checked 2026-12-01, no record written).** The brief names Exarchia as a practical cluster, so four operators in and around it were opened: **PreLab** (Tzortz 11, between Omonia and Exarchia) prints two event rooms of ~80 m² each, "Event hosting from €400", free Wi-Fi and "9 min walk from Omonia metro", but publishes no headcount for either room; **Stone Soup** (Charilaou Trikoupi 18, Exarchia edge) prints its largest indoor room Zefyros at "up to 30 people" — below the 50 brief — and a rooftop terrace with no capacity figure; **The Cube Athens** and **Seed Athens** do not resolve on their hostnames. No Exarchia room could be recorded at ~50 people, and this is carried as a declared gap rather than a silent omission.
- **SuiHub Athens** (Agiou Markou 22) — captured at its real host `suihubathens.io`. It prints a free walk-in coworking lounge (Mon-Fri 10:00-19:00, "288 registered") and a bookable "Launchpad" meeting room on the 3rd floor in 30-minute to 2-hour slots, but no headcount and no room-day rate for either. It is recorded as a Web3 community, not a venue; the missing capacity is a declared gap.

## Conflicts carried, not resolved

- **ViOS Marousi address.** The geocoder's first English query returned a village in central Greece; the Greek street query returned the Patmou street centroid in Marousi, which is the pin used. The record notes street-centroid tier.
- **Athens Capital Business Center page inconsistency.** The navigation lists "Πατησίων 48" while the body text lists "Πατησίων 40 & Στουρνάρη 49Α" for the second site. The record cites only the 3rd Septemvriou 8 conference floor, which both sections print.
- **Technopolis areas.** The events-venues web page prints Machine-Works 711.70 m² while the catalogue prints 753 m² for the same hall. Neither is used as a capacity; the INNOVATHENS and Gasholder 1 figures come from the catalogue only.

## Closed venues

- None recorded. No captured Athens operator page announced a closure; the absence is stated in the evidence summary as a gap, not as a finding.

## Discovery surfaces that never became evidence

Web search was used only to find operator URLs and to check whether a candidate had its own site. No search snippet, directory page or marketplace listing appears as a record's `source_url`.
