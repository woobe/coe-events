# Zurich venue discovery log (2026-12-14)

Method: web_search (keenable/exa/firecrawl/parallel backends after ddgs failures) + direct site
captures via curl. Aggregator discovery sources (captures kept): eventbutler.ch/en/event-venue/zuerich,
workin.space Zurich meeting-room list, zuerich.com event-venues-and-hotels, seatsmatch.com Zurich
prices blog, hireSpace, eventlokale.ch, findmeetingrooms.com Altstadt 8001.

Venue pages captured (22 records):
- Old Town (Kreis 1): Zunfthaus zur Waag (private-events), Satellite Office Zürcherhof (meeting-room),
  Kunsthaus Zürich (vermietung), memox Europaallee (hireSpace, Reitergasse 9), Impact Hub Zürich
  (spaces, Selnaustrasse — City/Altstadt).
- Enge / Seefeld (Kreis 2/8): The Roof (eventbutler, Mühlebachstrasse 164), Spaces Seefeld
  (workin.space, Dufourstrasse 49), FLOR Café Bar Séparée (Seefeldstrasse 63), Alma Hotel Seefeld
  (Mainaustrasse 24), Haus Seefeld Studio (raum.reformiert-zuerich, Seefeldstrasse 91),
  Tessinerplatz (book-room, Tessinerplatz 7, Enge Kreis 2), Headsquarter The Elegant
  (Beethovenstrasse 48, Enge Kreis 2).
- Oerlikon (Kreis 11): Z.ONE Halle (eventlokale, Leutschenbachstrasse 95), Halle 550 (congress,
  Birchstrasse 150), StageOne (home, Elias Canetti-Strasse 146 printed; the saved Nominatim
  name-geocode resolved Birchstrasse 146 — discrepancy recorded), Giesserei Oerlikon (eventbutler,
  Birchstrasse 108), GZ Oerlikon (raumvermietung, Gubelstrasse 10), Swiss Game Hub (meetingrooms,
  Erika-Mann-Strasse 11), Spacebase Seminarräume Bahnhof Oerlikon (202 shell + r.jina.ai reader
  fallback).
- Zurich West (Kreis 5/6) — adjacent, outside the three named clusters: EMA House (seminar-50,
  Nordstrasse/Unterstrass), Westhive Hardturm (office, Hardturmstrasse 161), Bluelion Josefstrasse
  (office, Josefstrasse 219).

Blocked / soft-failure sources kept on disk: LanguageMasters room-rental HTTP 404 (soft-404 shell),
Naboo meeting-rooms HTTP 429 (rate-limit shell), Spacebase raw HTTP 202 (challenge shell; reader
fallback used).

Clusters: Old Town 5, Enge/Seefeld 7, Oerlikon 7, Zurich West 3. No closure signal on any captured
page — venues.closed.json is empty with a note.

Coordinates: 22 of 22 venues have a saved Nominatim response (captures/geo/<slug>-nominatim.json +
capture_manifest.tsv); 0 unsourced pins. Address-level where the street address is printed (incl.
StageOne — Elias Canetti-Strasse 146 — and Z.ONE — Leutschenbachstrasse 95); venue-name-level for
EMA House; locality-level for Spacebase Oerlikon. StageOne discrepancy: the saved Nominatim
name-geocode resolved 146 Birchstrasse while the page prints Elias Canetti-Strasse 146 — recorded
as a verification question; the pin follows the saved Nominatim response.