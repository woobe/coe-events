# Venue discovery log — Santiago 2027 V2 (card t_90c2d79e)

Access date for every source: **2026-12-12**. Work root `/home/joe/repo_dev/coe-events`,
research only — no store, no page, no render, no publish. City slug `santiago-cl`,
50 pax, 12-hour CoE event, preferred window 09:00–21:00, acceptable 09:00–17:00,
soft budget USD 5,000, 2027 only. Session tag: local-c0d6f912.

## 1. Starting list — the approved R1 event pack

`research/santiago/2027/events.json` (verdict 1409, approved) names 11 dated 2027
events; its `venue` field yields **8 distinct physical leads**:

- **Estación Mapocho** — Congreso Futuro 2027 (11–16 Jan, main venue) → deep-dived, record 1.
- **Parque O'Higgins** — Lollapalooza Chile 2027 (12–14 Mar) → deep-dived, record 2
  (thin evidence; public park, no small-hire page).
- **FCFM, Universidad de Chile** — Math4AI 2027 (12–16 Apr, Beauchef 851) → deep-dived, record 3.
- **Centro Cultural Gabriela Mistral (GAM)** — Nerdearla Chile 2027 (15 Apr) → deep-dived, record 4.
- **Espacio Riesco** — Expomin 2027 (20 Apr), America Digital (8 Sep), IA Fest (1 Nov)
  → deep-dived, record 5.
- **Hotel InterContinental Santiago** — IA Summit Chile 2027 (1 May) → deep-dived, record 6.
- **Santiago Marriott Hotel** — Data Center & AI Infrastructure LATAM South 2027 (8 Jul)
  → deep-dived, record 7.
- **Sheraton Santiago Hotel and Convention Center** — Minería Digital 2027 (13 Jul)
  → deep-dived, record 8.

Excluded lead: ICAIDLML 2027 (16 Jun) — R1 records "specific venue unpublished;
hybrid in-person + virtual"; no physical venue to deep-dive.

## 2. Additions to reach the 12-venue cap

Four candidates found by targeted search for 50-person Santiago room hire with
operator-published pages (each addition carries its own captured evidence):

- **Olá Hotel Santiago (Providencia)** — search "salas eventos Santiago 50 personas" →
  olahotel.com/es/reuniones/; publishes room inventory (3×35 m², 1×70 m², lounge 70 m²),
  Wi-Fi, free parking, catering options.
- **abba Presidente Suites Santiago (Providencia)** — same search → abbahoteles.com
  reuniones page; publishes "dos salas de reuniones, con capacidad máxima de hasta 50
  personas" — exact headcount match.
- **Centro de Innovación UC Anacleto Angelini (Macul, Campus San Joaquín)** — search →
  centrodeinnovacion.uc.cl/espacios/salas-y-auditorios/; publishes 2026 tariff in UF,
  rental protocol, catering protocol — the strongest commercial evidence in the pack.
- **LW Salas y Eventos (Providencia)** — same search → salasyeventos.cl; publishes
  per-room capacities and hourly UF rates + evening/weekend surcharge.

## 3. Page inventory (captures/venues/, captures/geo/, captures/photos/)

- **29 HTML captures** (raw pages), **40 TXT** (tag-stripped derivatives; PDF extractions included),
  **6 PDF** (Mapocho reglamento 2025, Riesco brochure, GAM brochure 2026, UC tariff 2026, UC rental
  protocol 06-2026, UC catering protocol 01-2025), **34 JSON** (Nominatim/Photon geocoder responses,
  FX capture, fetchlog, photo log, manifest), **37 images** (photo candidates, ≤6 per venue).
- Full index with SHA-256: `captures/venues/MANIFEST.json` (153 files).
- Fetch log: `captures/venues/_fetchlog.jsonl` (every attempt incl. the ihg.com **HTTP 403**
  challenge page, kept as blocked-source evidence).

### Geocoding
Nominatim (jsonv2) served the first pass; it then throttled this host with **HTTP 629**
(pass-2 attempts recorded). Photon (photon.komoot.io) completed the weak/no-hit targets.
Every coordinate in `venues.raw.json` is a geocoder-derived JSON number with its raw response
saved under `captures/geo/` and cited as a derived claim; tiers recorded per venue
(venue-level for Mapocho/GAM/Riesco/IC/Marriott/Ola/Abba/UC; campus-level for FCFM;
park centroid for Parque O'Higgins; street-level for Sheraton and LW — questions retained).

### FX (for USD cost estimates)
- UF→CLP: **$41.525,97** (12 Dec 2026) — `captures/venues/fx-uf-clp-2026-12-12.html/.txt`
  (ufapeso.cl, "Valor UF Hoy $41.525,97 (12 de diciembre de 2026)").
- CLP→USD: **0.000965** — `captures/venues/fx-CLP-usd-2026-12-12.json`
  (open.er-api.com, time_last_update_utc Sat, 12 Dec 2026 00:02:32 +0000). Rio V2 precedent shape.

## 4. Recorded conflicts (never reconciled silently)

1. **UC Auditorio Principal capacity**: 150 (web page) vs 200 (2026 tariff) vs 180 (June 2026
   rental protocol) — all three published; record 11 carries all three.
2. **InterContinental salon count**: 19 (centro-de-convenciones page) vs 18 (los-volcanes page).
3. **Santiago Marriott room count**: FAQ "5 event rooms" vs capacity chart ~16 rows vs third-party
   marketing "13 meeting rooms" (marketing text not in capture — chart and FAQ are).
4. **Espacio Riesco phone**: FAQ "+562 2470 4460" vs ubicación page "+56224704400" (unspaced,
   4400) — both as published.
5. **Espacio Riesco address**: operator "Avenida El Salto 5000" vs OSM conference_centre street
   "El Salto 5300".
6. **FCFM d'Etigny capacity**: ~100 (emblematic-salas page) vs 200 (Beauchef history page).
7. **Olá brand**: page carries "Hilton Honors"; OSM names it "Tapestry Collection by Hilton".
8. **Abba OSM name**: "Hotel Presidente Suites" for Luis Thayer Ojeda 383.

## 5. Photo dispositions

37 candidate images downloaded and verified (34 by content-type image/*; the three bookassist
CDN files that send no Content-Type verified by JPEG magic bytes — see `captures/photos/_log.json`).
Per-venue notes in `venues.raw.json` → `evidence.photo_candidates`:
- **FCFM**: no usable photo — the captured page carries only faculty logos.
- **Parque O'Higgins**: one candidate from the Lollapalooza operator page (IMG_1102.jpeg),
  content not visually verified — may depict the festival, not a hireable sector.
- **Estación Mapocho**: one operator banner image (venue, not a room).
- Marriott/Sheraton scene7 and cache.marriott.com renders saved without extension by the
  downloader — file paths in the records are exact.
- Rights basis recorded per candidate: operator page (og:image / room gallery / CDN).

## 6. Gates (script output — `python3 _venue_gates.py`)

```
GATE1 venue count: 12 (up to 12 allowed)
GATE1 fields per venue: 31 (20+ required)
GATE1 totals: {'supported': 167, 'conditional': 41, 'unknown': 164}
GATE2 claim checks: 360 quoted spans + 17 derived claims replayed, 0 problems
GATE3 schema validation: exit 0 | PASS: venues.raw.json is valid [venue]
GATE4 git status: outside research/santiago/: 0 modified/added/deleted,
       98 untracked (pre-existing trees from other cards)
RESULT: PASS — all four gates green
```

Per-venue three-way counts (supported / conditional / unknown, 31 fields each):
Mapocho 18/4/9 · Parque O'Higgins 4/2/25 · FCFM 9/3/19 · GAM 16/5/10 · Riesco 17/2/12 ·
InterContinental 10/4/17 · Marriott 16/3/12 · Sheraton 16/4/11 · Olá 13/3/15 ·
Abba 11/5/15 · UC 23/1/7 · LW 14/5/12.