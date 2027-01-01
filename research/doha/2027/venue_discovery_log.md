# Venue discovery log — DOHA V2 venue depth (card t_ac57226c)

Access date for every source: **2026-12-12**. Work root `/home/joe/repo_dev/coe-events`, research only —
no store, no page, no render, no publish, no commit, no memory-bank edit (bank is manager-owned per the
venue-deep-dive lane convention). Currency QAR as printed; **no FX conversion performed** — no venue
published a room rate at access time, so every cost record is `unknown` with its reason (city_input
currency_assumptions: costs stored in QAR as printed; none printed here).

## 1. What was produced

- `venues.raw.json` — **12 venue records**, schema 2.4, `validate_schema.py venue` → **PASS exit 0**
  (`_venues_gates.py` GATE3). 91 claims, all carrying field/value/quote/source_url/source_title/
  accessed_on/capture, all quotes replaying against captures (GATE2: 91/91, 0 problems).
- `captures/venues/**` — operator/venue page captures (curl batches `_fetch_venues.sh`, `_fetch_venues3.sh`
  … `_fetch_batch10.sh`; logs `_fetchlog_venues.jsonl`; stderr `_fetcherr_venues.txt`). Jina-reader
  fallbacks (`*_jina.txt`) used where the live page returned HTTP 502/403 (decc.qa sub-pages, msheireb.com,
  ddd.com.qa, cvent.com, lcsc.qa article URLs) and noted per claim.
- `captures/geo/nominatim_*.json` — one response per venue per attempt (`_fetchlog_geo.jsonl`), including
  empty/error shells kept as failed-lookup evidence.
- `captures/venues/photo_candidates.json` — candidate image URLs, ≤6 per venue, each with the page it came
  from and a rights basis. Nothing downloaded beyond the capture pages (the photo card is later in the chain).
- `captures/MANIFEST.json` regenerated (SHA-256 of every file under captures/, R1 `make_manifest.py` note
  extended for V2).
- `_venues_gates.py` — the four task gates (GATE1 three-way count, GATE2 claim completeness + quote replay,
  GATE3 schema, GATE4 git scope). Run from `research/doha/2027/`.

## 2. Starting list and dispositions

The approved DOHA R1 event pack (`research/doha/2027/events.json`, card t_ceb7d20a, verdict 1413) names 15
distinct venue strings. Dispositions:

1. **DECC** (doha-ev-wsq-2027) → record 1, `decc`.
2. **QNCC** (doha-ev-halal-2027) → record 2, `qncc`.
3. **Msheireb Downtown Doha (M7 and the Doha Design District)** (doha-ev-artbasel-2027) → record 3,
   `msheireb-downtown` (one district record covering the Book A Venue operation: DDD spaces, Msheireb
   Museums, M7 via Qatar Museums, district hotels).
4. **Aspire Dome** (doha-ev-one-2027) → record 4, `aspire-dome`. Aspire Zone's 3-2-1 QOSM (adjacent to
   Khalifa International Stadium, six hireable spaces) is recorded as nearby context inside this record,
   not as the venue's own rooms.
5. **Khalifa International Tennis and Squash Complex** (doha-ev-wta-2027 + doha-ev-atp-2027) → record 5,
   `khalifa-complex`. Both tennis leads resolve to the same complex (ATP venue confirmation pending per the
   event pack); one record, two lead events cited.
6. **Doha Golf Club** (doha-ev-qm-2027) → record 6, `doha-golf-club`.
7. **Old Doha Port** (doha-ev-ironman-2027) → record 7, `old-doha-port`. Qatar Museums venue-hire inventory
   (MIA Park 20,000+; NMO 200 seated/2,000 standing) captured as city-wide CONTEXT claims inside this record,
   explicitly not ODP-specific.
8. **Lusail International Circuit** (doha-ev-f1-2027) → record 8, `lusail-circuit`.
9-12. **FIBA lead "Doha (Duhail Arena, Al Attiyah Arena, Al Janoub Arena, Lusail Arena)"** (doha-ev-fiba-2027)
   → split into four arena records: `al-janoub-arena` (9), `lusail-stadium` (10 — also the QIFF lead
   "Lusail Stadium Precinct", doha-ev-qiff-2027), `al-attiyah-arena` (11), `duhail-arena` (12).
- **NOT a bookable venue (dispositioned out):** "Hotel Park, Doha (corniche route)" (doha-ev-marathon-2027 —
  a marathon start/route naming, no venue page), "Lusail Boulevard, Lusail" (doha-ev-qoc-half-2027 — a race
  route), "unpublished (Doha; the organiser page prints the city only)" (doha-ev-qef-2027 — no venue named).
  These three leads carry no room-hire identity; they are recorded here, not in venues.raw.json.
- **NOT a bookable venue (dispositioned out):** "Fereej Al Asmakh, Doha (district-wide exhibitions)"
  (doha-ev-designdoha-2026 — the Design Doha Biennial activates the whole historic Fereej Al Asmakh
  neighbourhood at "full urban scale" per the R1 capture `captures/designdoha_biennial.html` (61 historic
  houses, ~326,000 sq m); no single bookable venue page or room-hire identity, so no 50-pax room record.
  Recorded here, not in venues.raw.json.)

All 15 strings accounted for: 11 strings became the 12 records above (the two Khalifa strings merge into
record 5; the FIBA string splits into records 9-12, and record 10 also carries the QIFF string); 4 strings
are dispositioned out above.

## 3. Source handling notes (what cost hours)

- **decc.qa**: home + Getting Here + contact captured by curl (200); `/organizers/meeting-suites/` and
  `/organizers/` returned **HTTP 502 (Sucuri backend timeout) on three attempts** — the Meeting Suites page
  was captured via the **jina reader** (`decc_meeting_suites_jina.txt`) and its capacity chart quoted from
  that capture; Qatar Tourism's venue-finder page (official, 200) independently repeats the 4-suite/18-room
  figure and is cited as corroboration. The Hukoomi booking service page returned 403 (shell kept).
- **msheireb.com / ddd.com.qa / msheirebproperties.com**: **HTTP 502 on all paths** — Book A Venue, DDD
  spaces, Atrium, MADA, SADA, DDD contact and the 24-page Venue Hire brochure PDF captured via jina reader;
  every jina-sourced claim notes the fallback. The brochure PDF also 502'd on direct curl twice.
- **lcsc.qa**: home + venue-hire 200; the `/en/article/3/RENT-THE-CIRCUIT`, `/en/article/4/THE-CLUB` and
  `/en/1/Article/ABOUT-US` URLs returned **404** (site redesign) — their content (paddock villas, catering
  services offer) appears only as search-result snippets and is recorded as UNCAPPED, never as claims.
- **Aggregators (conditional, never operator-confirmed):** event.clinic (Khalifa boxes/VIP tent/public area
  figures — "From public sources"); Cvent (Doha Golf Club Q&A text); venuewise 403 shells kept
  (khalifa/duhail/attiyah); qatarvenues.com Cloudflare/CAPTCHA shell kept. Karlobag snippet (Al Attiyah
  ~7,700) was NOT captured — recorded in the conflict note only.
- **qncc.qa**: all pages 200 (home, meetingrooms, the-venue, conferencehall, catering, contact-us,
  eventgallery). `/weddings` 404. The event gallery page lazy-loads: no direct image URLs in static HTML —
  stated in the record's photo note.
- **321qosm.org.qa, qm.org.qa, nmoq.org.qa, odp.qa, dohagolfclub.com, visitqatar.com, qfa.qa,
  fiba.basketball**: 200, captured by curl.
- Nominatim rate-limited mid-run (HTTP 629 shells + empty responses kept as evidence); retry batches with
  spaced queries recovered hits for all 12 venues. **Failed lookups recorded per venue** (geo_note/
  geo_failed_lookups in each record): Al Attiyah Arena (3 empty queries — club anchor used), Duhail Arena
  (error shell + 1 empty — adjacent-stadium anchor used), Msheireb DDD building (3 empty — metro-station
  proxy used), Old Doha Port (2 empty — administrative-area proxy used). 8 of 12 coordinates are direct
  name-match hits (building tier); 4 are proxy/anchor hits marked conditional in the field audit.

## 4. Conflicts and identity notes

- **Al Attiyah Arena capacity conflict:** FIBA 2027 venue guide (captured) prints **8,600 seats**; the
  karlobag.eu search snippet (NOT captured) prints "approximately 7,700 spectators" for the
  "Ali Bin Hamad Al Attiyah Arena". Recorded in the record's venue_status_note; the captured FIBA figure is
  the one carried.
- **Arena identity:** the FIBA guide calls venue 11 "Al Attiyah Arena" (Al Soudan district, integrated with
  Al Sadd Sports Club); aggregators call the same facility "Ali Bin Hamad Al Attiyah Arena". Treated as one
  venue on the FIBA text; the aggregator naming is noted, not claimed.
- **Coordinate proxies** (Msheireb metro station, Doha Port administrative area, Al-Sadd Sports Club,
  Abdullah bin Nasser bin Khalifa Stadium) are marked conditional with the anchoring text quoted in each
  geo_note; a location verification question rides on each.
- **WTA/ATP 2027 venue**: the event pack logs ATP venue confirmation as pending (shared Qatar Open venue
  listing); the Khalifa record cites both lead events.

## 5. Three-way field audit (GATE1, verbatim totals)

```
GATE1 venue count: 12
  Doha Exhibition and Convention Center (DECC): fields=28 supported=13 conditional=5 unknown=10
  Qatar National Convention Centre (QNCC): fields=28 supported=15 conditional=1 unknown=12
  Msheireb Downtown Doha — venue hire (...): fields=28 supported=12 conditional=2 unknown=14
  Aspire Dome (Aspire Zone): fields=28 supported=4 conditional=4 unknown=20
  Khalifa International Tennis and Squash Complex: fields=28 supported=5 conditional=9 unknown=14
  Doha Golf Club: fields=28 supported=9 conditional=5 unknown=14
  Old Doha Port: fields=28 supported=7 conditional=1 unknown=20
  Lusail International Circuit: fields=28 supported=7 conditional=5 unknown=16
  Al Janoub Arena (Al Janoub Stadium): fields=28 supported=5 conditional=2 unknown=21
  Lusail Stadium (Lusail Arena): fields=28 supported=5 conditional=2 unknown=21
  Al Attiyah Arena: fields=28 supported=3 conditional=3 unknown=22
  Duhail Arena: fields=28 supported=3 conditional=3 unknown=22
GATE1 totals: {'supported': 88, 'conditional': 42, 'unknown': 206}
```

Every conditional/unknown field carries an audit note (GATE1 check); 28 fields per venue (the same
three-way count the Lisbon/Boston/Warsaw packs used).

## 6. Gates (script: `_venues_gates.py`, run from research/doha/2027/)

- GATE1: 12 venues; per-venue 28-field audit; totals supported 88 / conditional 42 / unknown 206.
- GATE2: 91 claims, all carry field + value + quote + source_url + source_title + accessed_on + capture
  path; 91/91 quote-containment checks PASS (R1 to_text normalisation); 0 missing.
- GATE3: `validate_schema.py venue venues.raw.json` → PASS, exit 0.
- GATE4: `git status --porcelain` → 0 modified/staged lines outside research/doha/; the only untracked
  entry is `research/doha/` itself (the whole tree is untracked, as with Warsaw/Chicago/Dubai packs).
- R1 `_gates.py` re-run after the manifest refresh: unchanged (events pack untouched).

## 7. Photos

`captures/venues/photo_candidates.json` — candidate image URLs per venue with the page they came from and
rights basis ("operator page (captured this card)"; jina-reader fallback noted where applicable). ≤6 per
venue; nothing downloaded beyond the capture pages; no URL invented from a filename pattern.
Stated per venue where there is no usable photograph: **Al Attiyah Arena** and **Duhail Arena** (FIBA venue
guides expose only event-branding assets); **Aspire Dome** (district hero only, no dome-interior/room image);
**Lusail International Circuit** (no still venue photography — video thumbnails only, listed as candidates
with that note); **QNCC** (one home-page venue image; gallery lazy-loads — photo card should re-fetch the
gallery with a rendering browser); **Doha Golf Club / Old Doha Port** (venue imagery only, no room identified
in captions).

## 8. Reviewer guidance

Re-fetch two venues' pages and confirm the capacity basis and rates for the 50-person case. Recommended:
**QNCC** (`https://www.qncc.qa/meetingrooms` + `https://www.qncc.qa/the-venue` — the 20-150 seat range and
the 108-inch LCD/PA claims; confirm capacity_comfortable=150 is the range top, not an assignment; confirm no
rate is published) and **DECC** (`https://www.decc.qa/organizers/meeting-suites/` — was HTTP 502 at access;
the jina capture carries the Suite 1 & 3 capacity chart; confirm capacity_comfortable=80 basis (Room B
theatre 80 / classroom 60) for the 50-pax case and that no rate is published). Also check that nothing
marked supported is a general marketing claim — the borderline cases carried as CONDITIONAL in the audit:
DECC venue-level Wi-Fi claim, LIC "universal accessibility" sentence, Msheireb brochure "state-of-the-art
meeting rooms", and all aggregator-sourced figures (event.clinic boxes, Cvent golf Q&A).

## 9. Memory bank

No bank update — manager-owned (per the venue-deep-dive lane convention). State change reported via the
card handoff.