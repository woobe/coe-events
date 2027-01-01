# Venue discovery log — Manila 2027 (card t_32b0a5e3, MANILA V2 venue depth)

Access date 2026-12-12. Work root `/home/joe/repo_dev/coe-events`. Venue depth only —
no events research, no store build, no page, no publishing. Deliverable:
`research/manila/2027/venues.raw.json` — 12 records, 34-key venue schema (Boston/Dubai
precedent) + additive `evidence` block; validate_schema.py venue → PASS exit 0.

## Event-pack leads → records (7 leads, 7 records)

The approved R1 event pack (t_85feab97, verdict 1376) names its venues inside
`events.json`; those are the starting list per the card body.

- SMX Convention Center Manila (WORLDBEX/TechShow/WOCEE/WOSAS/MIBF) → record 1.
- SMXCITE (World Pet Expo/MIAS 2027) → record 2 (2027 branch, all booking facts unknown).
- World Trade Center Metro Manila (WORLDBEX/MIAS/MAFBEX/World Bazaar) → record 3.
- Philippine Arena (Bruno Mars 2027) → record 4 (venue-wide 55,000 seated / 77,000
  standing; oversized for the 50-person brief; Level 3 conference rooms named, no
  capacities published).
- "Raffles and Fairmont Makati" (EU-PH TechConnect 2027 — one venue string covering
  two hotels) → records 5 and 6 (split; each hotel has its own operator pages).
- Ayala Triangle Gardens (Ayala Philippine Marathon 2027 — the park itself) → record 7.
  Disposition: the park is public outdoor space with no rental page captured; the
  hireable event space in the same complex is Tower 2 Level 6, operated by The
  Executive Centre (70 seated / 90 standing). The mapping is declared in the record's
  `evidence.lead_origin`.

## Discovery leads → records (5)

- F1 Hotel Manila BGC (record 9) — Bronze room theater 50, exact fit; spec table printed.
- I'M Hotel Makati (record 10) — Palmera/Banyan 50 pax each, exact fit; catering in-house.
- The Peninsula Manila (record 11) — website chart theatre 50 for Garcia Villa/Balagtas/
  Balmori and combined Joaquin-Guerrero/Nolledo-Hernandez; factsheet prints DIFFERENT
  figures for the same rooms (conflict logged, never combined); published package window
  08:00-17:00.
- The Executive Centre — Manila meeting rooms (record 8) — slot-based product, no
  published capacity or rate; kept separate from record 7 (different offer, same
  operator — Second Home lesson).
- Sales Rain Makati (record 12) — The Peak Tower; AV/Wi-Fi/refreshments benefit lines,
  no capacity or numeric rate published; office hours 8:00-17:00 Mon-Fri.

## Not recorded

- Regus Manila and Spaces Manila (spacesworks.com) — chain pages surfaced in search,
  no room-level rates/capacities captured at access (Boston precedent: generic pages
  stay out of the record set).
- Conrad Manila (hilton.com events page) — surfaced in search only; not captured.
- The Podium — surfaced in search only; not captured.

## Platform lanes (opened for discovery; cited only where declared)

- Peerspace Manila — https://www.peerspace.com/venues/manila--ph/event-venue — HTTP 403
  challenge (capture kept). Discovery only, never cited as a record source.
- Tagvenue Manila — https://www.tagvenue.com/ph/manila — HTTP 404 (capture kept).
  Discovery only.
- Cvent SMX Convention Center Manila — HTTP 200 (capture kept). Discovery only; its room
  chart (Meeting Room 1 theater 53, MR2 56, MR3-9 74, MR10 112) corroborates the SMX
  operator capacity sheet; the record cites the operator PDF, not Cvent.
- Vendry The Peninsula Manila — Joaquin-Guerrero space — HTTP 200 (capture kept).
  Discovery only; "capacity for 50 guests" corroborates the website chart theatre 50.
- The Beat (spaces.thebeat.asia) Philippine Arena — HTTP 200 (capture kept). Cited as a
  SECONDARY platform source for venue-wide seated/standing figures and on-site catering,
  each declared a platform claim in record 4 (not operator-confirmed).
- TopGear "MIAS 2027 venues announced: SMXCITE and World Trade Center" — HTTP 200
  (capture kept). Cited in record 2 for the SMXCITE 2027 opening plan.
- Gable ATG Tower 2 listing — search result only, NOT captured. Its "Projector with
  120\" drop down screen" conflicts with the operator page's 110" screen; the conflict
  is logged in record 7 and left unresolved.
- UMA Technology "How Much to Rent SMX" blog — search result only, NOT captured. Its
  PHP 10,000 half-day figure is a third-party estimate; not cited.

## Blocked sources (at access date)

- smxconventioncenter.com — HTTP 520 to direct curl (both /smx-manila/ and /smxcite/);
  r.jina.ai reader captures used instead (520 shells kept beside them).
- peninsula.com — HTTP 403 Cloudflare ("Just a moment...") to direct curl; reader
  capture used (403 shell kept). The meetings fact sheet PDF link on the page also
  returned HTTP 404 to direct curl; the reader fetched the PDF text (8 pages).
- salesrain.com — first attempt HTTP 000 (timeout, exit 28); retry HTTP 200.
- philippinearena.com.ph — HTTP 523 "Origin is unreachable" direct AND via reader;
  Wayback CDX returned no 2025+ snapshots. Wikipedia + The Beat captures used as
  secondary sources; the 523 shells are kept as evidence.
- tourism.gov.ph DOT venue page — HTTP 403 direct; reader returned a CAPTCHA challenge
  (both kept). No contact details recoverable from it.
- Raffles/Fairmont footer phones are masked on-page ("+632****9777", "+632****6867");
  the unmasked routes come from the FAQ text ((63) 2 7795 0777 for Raffles).

## Geo and FX

- Nominatim per venue under `captures/geo/` (format=jsonv2&limit=3&addressdetails=1,
  ~1.1 s spacing, manifest `capture_manifest.tsv` there). Failed lookups recorded in
  each record's `evidence.geo_details.failed_lookups`: wtcmm (first query no hit,
  retry hit exhibition_centre), raffles-makati (first no hit, retry hit hotel),
  fairmont-makati (two no hits, third hit hotel), sales-rain (107 Leviste no hit,
  "108" wording hit office — number discrepancy logged), im-hotel (building number
  unresolved; street-tier pin declared).
- F1 Hotel uses operator-published JSON-LD GeoCoordinates (14.5537243, 121.0504547),
  tier-2, cross-checked against the Nominatim street-level hit.
- SMXCITE geocodes to a Nominatim construction object near MOA (14.5334273,
  120.9851386); no operator address exists to verify against — declared locality-area.
- FX: `captures/fx-PHP-USD-2026-12-12.json` (open.er-api.com/v6/latest/PHP,
  1 PHP = 0.0156 USD, time_last_update_utc "Sat, 12 Dec 2026 00:02:32 +0000").
  Reference only — no venue publishes a numeric rate, so no record applies a conversion.

## Photos

- Candidate image URLs per venue (max 6) are listed in each record's
  `evidence.photos` with `from_page`, `rights_basis` (operator page; CC licence for
  Wikipedia file images at Philippine Arena) and `view_kind` derived from filename/alt,
  NOT visually verified (no vision tooling in this lane). Sales Rain yielded no usable
  photo in its captures — disposition recorded per venue.

## Gates (script output, `gates_venues.py` at the pack root)

- GATE1: 12 venue records; 27 coverage fields each; totals supported=117,
  conditional=35, unknown=172.
- GATE2: 68 claims; 68/68 quoted spans replay against their captures; 0 missing;
  every capture sha256 matches `captures/venues/capture_manifest.tsv`.
- GATE3: validate_schema.py venue → "PASS: venues.raw.json is valid [venue]", exit 0.
- GATE4: git status — 0 tracked-file modifications; all writes under
  `research/manila/` (the 22 session-recent files outside manila belong to the
  parallel Rio-de-Janeiro lane, not this card).