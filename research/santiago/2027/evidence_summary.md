# Evidence summary — Santiago 2027, V2 venue depth (card t_90c2d79e)

Access date for every source: **2026-12-12**. Work root `/home/joe/repo_dev/coe-events`.
Research only — no store, no page, no render, no publish, no commit. Currency context:
CLP (city currency per `city_input.json`); published rates found in this pack are in
**UF** (UC, LW) and CLP (Mapocho parking, LW surcharge); USD estimates use dated FX
captures (ufapeso.cl UF value + open.er-api.com CLP rate), Rio V2 precedent.
Session tag: local-c0d6f912.

## 1. What was produced

- `venues.raw.json` — **12 venue records** (8 R1 event-pack leads + 4 search additions),
  schema 2.4, validated in one run (`PASS: venues.raw.json is valid [venue]`, exit 0),
  **12 of 12 with a numeric coordinate** traceable to a saved Nominatim/Photon response
  under `captures/geo/` (tiers recorded per venue: venue-level 8, campus-level 1,
  park-centroid 1, street-level 2 — Sheraton and LW carry questions).
- `venue_discovery_log.md` — lead provenance, addition routes, photo and geo dispositions,
  recorded conflicts.
- `_venue_gates.py` — the four-gate script (Rio V2 precedent); current output in §5.
- `captures/venues/` — 29 HTML captures + 40 TXT derivatives + 6 PDFs + fetchlog;
  `captures/geo/` — 20 geocoder responses; `captures/photos/` — 37 verified images
  (34 by content-type + 3 bookassist-CDN by JPEG magic bytes; ≤6 per venue) + `_log.json`; `captures/venues/MANIFEST.json` — SHA-256 index of all
  153 files. The R1 root-level captures are indexed by the R1 MANIFEST and untouched.

## 2. Real yield, and why it looks like this

Santiago's 50-person room market splits into **three evidence classes**:

- **Publishes rooms + capacities + rules (strongest):** UC Centro de Innovación
  (2026 tariff in UF, rental protocol with deposit/cancellation schedule, catering
  protocol — 23 supported fields, the pack's best record), Estación Mapocho (33-space
  inventory with per-room seated/standing table, reglamento with $1.000.000 guarantee,
  Wi-Fi rating, parking rate), GAM (per-room aforos: C2 60 sillas, C1 100, A1 256 butacas,
  AV/mic specifications per room), Marriott and Sheraton (server-side capacity charts —
  Marriott Tacora 52 theater, Sheraton O'Higgins 50 theater), Espacio Riesco (room
  inventory with m²/height, in-house HACCP banquetería, AV/Wi-Fi services, ramps),
  LW Salas (per-room capacities and hourly UF rates), abba Presidente (two rooms,
  "hasta 50 personas"), Olá (room inventory, Wi-Fi, free parking).
- **Publishes venue-level facts only:** InterContinental (19 salones by name/level,
  Los Volcanes capacities 780/350/1000/500/336, 150+ parking 24/7 — no small-room
  capacities, no rates; the ihg.com meetings page 403s to this host).
- **No hire evidence at all:** Parque O'Higgins (public park; the only confirmed 2027
  use is the Lollapalooza festival — 4 supported fields, 25 unknown) and FCFM
  (auditorium capacities published — Gorbea 300, d'Etigny ~100/200 conflict — but the
  room-use unit publishes no rates, AV, Wi-Fi or hire terms).

**Rates.** Only two records carry a published rate: UC (2026 tariff: Auditorio
Ejecutivo external 3 UF/h, 12.51 UF media día, 19.60 UF día completo; internal 2/8.75/14.37
UF; Auditorio Principal external 19.03/29.90 UF media/day, internal 13.32/22.82 UF —
validity 01-03-2025 to 28-02-2026, so **2027 rates are unpublished** and a question is
retained) and LW (SALA 1 0,77 UF + IVA per hour; SALA 6 0,68; evening/weekend surcharge
$10.000 CLP/hour). The 12-hour SALA 1 estimate is 9,24 UF = 31,975.00 CLP = 30.86 USD/hour
→ **370.27 USD** (estimated_from_rate, product rule exact, IVA excluded). UC's day-rate
estimate is 19.60 UF = 813,909.01 CLP = **785.42 USD** (published_rate, day unit).
**No recorded rate exceeds the USD 5,000 soft budget.** The other ten records are
unpublished with the reason recorded per venue (quote form / email route / masked phone).

**Capacity for 50.** Published rooms that fit 50 seated: UC Auditorio Ejecutivo (60
sillas, chairs-only), GAM Sala C2 (60 sillas), Sheraton O'Higgins (50 theater),
Marriott Tacora (52 theater), abba Presidente (50 max, basis unstated — conditional),
Mapocho (multiple 50/80–50/100 salas), FCFM auditorios (300/~100-200). LW's largest
room is 45 (below 50 — question retained). InterContinental, Olá, Espacio Riesco and
Parque O'Higgins publish no small-room capacity (questions retained).

**Technical.** Wi-Fi confirmed on 8 records (Mapocho ~100-device rating, Riesco dedicated
networks, UC included, Marriott, Sheraton, Ola, abba, LW); unknown on GAM,
InterContinental, FCFM and Parque O'Higgins. Screen confirmed on 6 (Riesco AV-rental
page — projectors/LED screens, Marriott, Sheraton, UC, GAM, LW — all from published
equipment lists). PA/microphones published for GAM (4+1 mics per conference
room), UC (4/2 hand mics + amplification), Marriott (PA System + Microphone listed);
Sheraton's list has no mic/PA entry (question retained). Recording/streaming is
confirmed nowhere (GAM lists "registro audiovisual" as an add-on service — conditional).

**Catering and liquor.** In-house catering published for 8 records (Riesco HACCP
banquetería, UC atrio + external-provider rule, Ola, abba, Marriott, Sheraton, LW,
Mapocho cafetería — conditional). UC is the only record with a published **external
catering** rule (own provider with declaration + suggested list). **Alcohol is unknown
on all 12 records** — no captured page publishes an event-licence rule; hotel bars are
never treated as a yes; the jurisdiction question names the venue's comuna per record.

**Access.** Published hire windows: UC only (día completo 08:00–18:00, media jornadas,
extra hours at extra cost — `allows_to_6` with claim-bearing evidence; a 12-hour
09:00–21:00 window needs the extra-hours route and a question). The other 11 records
are `unknown` with the event_window question. Transit: named stations on 1 record
(Mapocho — Metro Puente Cal y Canto "prácticamente a la puerta"); GAM/Riesco/
Sheraton/Marriott carry operator connectivity claims without a station (conditional);
the rest unknown with questions. Step-free: Mapocho (lifts + reduced-mobility accesses), Riesco
(ramps + adapted toilets), GAM ("Acceso físico" per room — lift question retained);
others unknown. Parking: published for Mapocho ($7.000, 07:00–20:00, Balmaceda 503 +
loading-authorisation rule), Riesco (2,500+ spaces), Sheraton (350 underground),
InterContinental (150+ 24/7), Ola (free client parking), GAM (underground, no rates);
others unknown.

## 3. Facts vs inference

Every `field_coverage` entry is one of supported / conditional / unknown and carries
either verbatim claims (source_url + accessed_on + quoted_span + capture, replayed by
the gate) or a question/note. Derived claims (17) cover geocoder coordinates and FX
conversions only — each with input + method + capture. Nothing is filled from a
comparator city, another year or a similar venue: the only cross-record imports are the
R1 event-pack venue names (the card's starting list) and the R1 Lollapalooza capture for
the Parque O'Higgins lead.

## 4. Conflicts (recorded, never silently reconciled)

1. UC Auditorio Principal capacity: 150 (web) vs 200 (tariff) vs 180 (protocol).
2. InterContinental: 19 salones (CDCC page) vs 18 (los-volcanes page).
3. Marriott: FAQ "5 event rooms" vs capacity chart ~16 rows.
4. Riesco phone: "+562 2470 4460" (FAQ) vs "+56224704400" (ubicación).
5. Riesco address: El Salto 5000 (operator) vs El Salto 5300 (OSM street).
6. FCFM d'Etigny: ~100 (emblematic page) vs 200 (history page).
7. Olá brand: Hilton Honors (page) vs Tapestry Collection (OSM).
8. Abba: OSM name "Hotel Presidente Suites" for the same address.
9. Nominatim HTTP 629 throttle after pass 1 — Photon completed the weak targets; both
   responses saved per venue.

## 5. Gates (verbatim script output, `python3 _venue_gates.py`)

```
GATE1 venue count: 12 (up to 12 allowed)
GATE1 fields per venue: 31 (20+ required)
  Estación Mapocho: supported=18 conditional=4 unknown=9
  Parque O'Higgins: supported=4 conditional=2 unknown=25
  FCFM — Universidad de Chile: supported=9 conditional=3 unknown=19
  GAM: supported=16 conditional=5 unknown=10
  Espacio Riesco: supported=17 conditional=2 unknown=12
  InterContinental Santiago: supported=10 conditional=4 unknown=17
  Santiago Marriott Hotel: supported=16 conditional=3 unknown=12
  Sheraton Santiago: supported=16 conditional=4 unknown=11
  Olá Hotel Santiago: supported=13 conditional=3 unknown=15
  abba Presidente Suites Santiago: supported=11 conditional=5 unknown=15
  Centro de Innovación UC — Auditorios: supported=23 conditional=1 unknown=7
  LW Salas y Eventos: supported=14 conditional=5 unknown=12
GATE1 totals: {'supported': 167, 'conditional': 41, 'unknown': 164}
GATE2 claim checks: 360 quoted spans + 17 derived claims replayed, 0 problems
GATE3 schema validation: exit 0 | PASS: venues.raw.json is valid [venue]
GATE4 git status: outside research/santiago/: 0 modified/added/deleted,
       98 untracked (pre-existing trees from other cards)
RESULT: PASS — all four gates green
```

## 6. Reviewer notes (what to re-check)

- Re-fetch **two venues' pages** (suggest UC `salas-y-auditorios` + `Tarifario_2026.pdf`
  and GAM `sala-c2`) and confirm the capacity basis and rates for the 50-person case:
  UC 60 sillas chairs-only + 19.60 UF día completo (external, 2026 validity);
  GAM C2 "Aforo 60 sillas".
- Confirm nothing marked **supported** is a general marketing claim: the marketing-risk
  lines are flagged in the records — Riesco "50 o 10.000 personas" (homepage range,
  recorded under capacity_basis as inference context, not a room figure), Marriott/Sheraton
  "Full AV equipment" lines (equipment lists, not per-room inclusion), Ola "gran
  conectividad" (no station), abba "hasta 50 personas" (basis unstated → conditional).
- Check the 8 recorded conflicts in §4 are all present in `venues.raw.json` notes.
- FX replay: ufapeso.cl "$41.525,97" (12 Dec 2026) and open.er-api CLP→USD 0.000965
  (Sat, 12 Dec 2026 00:02:32 +0000) — captures under `captures/venues/`.