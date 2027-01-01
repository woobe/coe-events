# Geneva V2 venue discovery and disposition log (card t_e3a4bbf4)

Research date: 2026-12-12. Scope: venue depth only for the 50-person, 12-hour CoE event
(geneva-ch). Input: the approved GENEVA R1 event pack (`events.json`, 19 dated 2027 events)
plus the same-city 2026-q4 venue lead pool. Deliverable: `venues.raw.json` (12 schema-valid
records, validate_schema.py venue → PASS).

## Leads taken from the R1 2027 event pack (6)

1. **Palexpo** (R1 pack: venue of 11 of 19 events) → kept as
   "Palexpo — conference and meeting rooms (E–L mezzanine, P–X, Alpha–Omega)".
   50-person fit: Room Eta, theatre 50 (exact match); E/F/G theatre 120. Quote-only pricing.
2. **Hilton Geneva** (GEAS 2027 venue) → kept as "Hilton Geneva Hotel & Conference Centre".
   hilton.com returns HTTP 403 to this box (blocked-source capture kept); identity/address/
   transit from the organiser's official GEAS venue page; venue-wide figures (17 meeting
   rooms, up to 1,200 guests) from a Wayback snapshot of 2026-01-19 (freshness gap declared).
3. **Hôtel Royal** (GAITF 2027 venue) → kept with per-room capacity table and published
   conference packages (CHF 125/day/person incl. lunch, min 10 guests).
4. **Campus Biotech** (ISAI 2027 venue, Chemin des Mines 9) → kept. The main-building
   official pages are JS shells with no extractable capacities/rates; the best-evidenced
   50-person space in the same University-of-Geneva park is the Geneva Solution Space ground
   floor (CBIP, 15 avenue de Sécheron — address difference declared in the record).
5. **FER Genève** (Digital Economy Forum 2027 venue, 98 rue de Saint-Jean) → kept with the
   official tarif table (public/member day rates, PMR access) and contacts-page address.
   Note: the pro.geneve.com directory prints "1200 Genève" vs the official "1201 Genève" —
   conflict logged, official page used.
6. **Paléo Festival Nyon** (50th edition, 19–25 July 2027, ~20 km) → kept as an
   identity-verified open-air-festival lead; every room/commercial/technical field unknown
   with a verification question each (no room-hire product published; /en/practical and
   /en/contact serve the homepage shell).

## Leads taken from the 2026-q4 Geneva venue pack (6 of 9 kept, re-fetched 2026-12-12)

7. **Impact Hub Geneva — Grand Salon**: kept. Current capture prints CHF 1,000/4h (the q4
   pack recorded CHF 950/4h at 2026-08-13 — the December figure is used); seating up to 50
   with chairs & tables (exact match); Big screen, High-speed WiFi, sockets, audio.
8. **Impact Hub Geneva — Petit Salon**: kept as a below-target secondary (40 chairs only /
   20 with tables; shortfall declared). Current capture prints CHF 560/4h (q4: CHF 550).
9. **Salle communale de Plainpalais — Salle des Assemblées**: kept. Official page capacities
   (100 with tables and chairs), 2024 tarif PDF (CHF 92/h 9–19h, 102/h 19–24h, prep 51/h,
   min 1h before/after), règlement LC 21 371 (deposit, cancellation 50%/totality, 6-month-to-
   30-day application window), fiche technique (sound inventory, stage power, bar equipment,
   goods lift). Accessibility conflict logged: geneve.ch "partiellement accessible" vs fiche
   "Accès conforme" (2024) — both recorded, not combined.
10. **Warwick Geneva — Mont-Blanc**: kept. Theatre 105 chart (only published per-room chart);
    Free Wi-Fi amenity; quote-only. The meetings-index "Capacity Chart" prints unlabelled
    numbers (7897/7883/7897/7901/7897/7905) — logged, not interpreted. Smaller-room
    capacities unpublished → verification question.
11. **Hotel N'vY — Nolita/Sausalito**: kept. Current capture prints Nolita 65 m² / theatre 50
    (q4 recorded 70 m² — December figure used); Day Package CHF 119/person/day incl. AV+Wi-Fi;
    8:30–18:00 window (allows_to_6); 12-hour 09:00–21:00 exceeds it → question.
12. **Decentral House — Main Hall**: kept. Theatre 120; Wi-Fi/standard AV/recording published;
    street address unpublished → locality-tier geocode (Lancy-Pont-Rouge tram area) declared.

Dropped from the q4 pool (documented, not deleted from history):
- **CERN Science Gateway** (Meyrin): CHF 15,000–60,000/day — far over the USD 5,000 soft
  budget; retained in q4 only as an over-budget lead; not re-deep-dived here.
- **Mövenpick Hotel & Casino Geneva**: venue-wide "19 rooms / up to 800 guests", no per-room
  capacity, no address on the q4 record — too thin for a 50-person record.

q4 platform/directory leads (coworkinggeneva.ch, workin.space, spacebase, tagvenue, CAGI
catalog) remain discovery-only per the q4 disposition policy — platform rates cannot support
a venue record.

## Capture inventory

- `captures/venues/<slug>/page.html|.txt|.pdf` — 36 fetch entries in
  `captures/venues/fetchlog.json` (slug/url/http_status/bytes/sha256/effective_url/
  fetched_at_utc), including blocked-source evidence (hilton.com 403 ×2, wayback shell,
  JS-shell pages kept as thin captures).
- `captures/geo/<slug>-nominatim.json` — 12 Nominatim lookups (T24 shape) +
  `captures/geo/capture_manifest.tsv`. Failed lookups: none returned empty; precision tiers
  recorded per record (address / street / locality-area).
- `captures/photos/<slug>/` — downloaded candidates (≤4 per venue; ≤6 listed per venue) with
  rights basis "operator page" and filename/alt-derived view kinds (not visually verified —
  visual verification belongs to the photo card, per the T14 ruling). Venues with 0
  downloads: Hilton (archive image redirects failed), Paléo (srcset/redirect failures),
  Warwick (no <img> candidates on the captured page), Decentral House (1 candidate, failed) —
  dispositions recorded per venue in `photo_candidates.json` and in each record's
  evidence.photos.
- FX: `captures/venues/fx-chf/page.json` — open.er-api.com/v6/latest/CHF, USD 1.159862,
  time_last_update_utc "Sat, 12 Dec 2026 00:02:32 +0000".

## Gate results (2026-12-12)

1. GATE1 PASS — 12 records; per-venue supported/conditional/unknown over 31 fields printed
   by `gate_coverage.py` (totals: 188 supported / 23 conditional / 161 unknown).
2. GATE2 PASS — `gate_claims.py` checked 372 claims: zero missing (every supported/
   conditional claim carries source_url + accessed_on + quoted_span + existing capture path,
   with verbatim containment after normalisation; every unknown carries a question; kinds
   parallel and in enum; coordinates carry evidence.geo).
3. GATE3 PASS — `validate_schema.py venue venues.raw.json` → "PASS … is valid [venue]",
   exit 0.
4. GATE4 PASS — `git status --short` identical to the pre-card baseline (no tracked file
   outside `research/geneva/` modified; all new files under `research/geneva/2027/`).