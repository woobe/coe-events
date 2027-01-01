# Venue discovery log — Amsterdam 2027 (card t_f1dd91e3)

Date: 2026-12-13 (UTC). Worker: jnr-research. Work root: `~/repo_dev/coe-events`.
Every lead below was captured before it entered `candidates.json`; every capture is under
`research/amsterdam/2027/captures/` with its http code, bytes, sha256 and effective URL in
`captures/discovery/fetch_status.tsv`.

## Method

1. Web searches for hireable rooms near 50 people with printed price evidence across the three
   approved clusters (Centrum, De Pijp, Amsterdam-Noord) plus declared off-cluster additions.
2. Direct `curl` fetches (Mozilla UA, 60 s timeout) of every candidate page; blocked sources
   were retried through the `r.jina.ai` reader or a Wayback snapshot (`http://web.archive.org/web/2026/<url>`),
   and the soft-failure body was kept beside the fallback (venue-deep-dive convention).
3. Each surviving lead became one `candidates.json` row and one `venues/<slug>.json`
   deep-dive record (`run-a-venue-deep-dive/1`, Munich key-set) + one store-schema row in
   `venues.raw.json` (validator `venue` exit 0) + one `venues-bridged/<slug>.json`.
4. Coordinates: one Nominatim capture per venue (`captures/geo/<slug>-nominatim.json`,
   format=jsonv2&limit=3&addressdetails=1, ~1.15 s spacing); pins are read from the saved
   responses at build time — no hardcoded pin.

## Leads fetched (33 captures) and their fate

- adam_events_meeting.html (200) — A'DAM Tower events: kept (Press Room, 50 guests, from €1,200/€2,100).
- amerpodia_rode_hoed.html (200) — kept (Keizerszaal/Grachtenzaal, 50, from €1,450/day).
- amerpodia_felix_meritis.html (200) — kept (Koepelzaal 80, €2,600/day; smallest published room covering 50).
- amerpodia_nieuwe_liefde.html (200) — kept (Kleine zaal 80, €1,450/day; off-cluster Oud-West).
- basecamp_vuurplaats.html (200) — kept (Vuurplaats, 15–80 pax, per-person rates; off-cluster Nieuw-West).
- cafe_soleil_vergader.html (200, redirected to trattoriaastoria.nl/?van=soleil) — kept with declared gap: the meeting-room facts are snippet-only, the capture prints no meeting-room text.
- cafe_soleil_wayback.html (404) — Wayback snapshot absent; recorded as a blocked source.
- club_atelier_closed.html (200) — kept as a closed row (bankrupt, closed 2024).
- dehallen_venue_hire.html (200) — fetched; De Hallen (Oud-West) prints venue-hire narrative only, no headcounts or rates in the capture — declared excluded from candidates (no printed price evidence, no near-50 room figure).
- dezwijger_venue_rental.html (200) — kept (Pakhuis de Zwijger; rooms 40–320 theater; quote-only; off-cluster Oostelijk Havengebied).
- dokzicht_ndsm.html (200) — kept (Tot 50 personen, vanaf €400 per dagdeel; no street address printed).
- highlightsofholland.html (200) — kept (Hollandse Meesters 60, starting at €750; off-cluster West).
- iamsterdam_ndsmloods.html (200) — fetched as corroboration for the NDSM Loods lead.
- ijver_event.html (200) — kept (IJver, Scheepsbouwkade 72; Achtersteven plenair 60; quote-only).
- kanteen25_closed.html (200) — kept as a closed row (permanent gesloten).
- locaties_borneozaal.html (200) — kept (Stayokay Borneozaal, theater 50, €360/day; off-cluster Oost).
- makelpunt_taalhuis.html (200) — kept (Taalhuis address Gerard Doustraat 220; transit corroboration).
- meetingrooms_amsterdam.html — direct curl failed (no body; DNS/connection failure recorded); jina reader fallback `meetingrooms_amsterdam_jina.txt` (200) — kept (Space 3, 50 pax, €45/hr ex VAT).
- ndsmloods_verhuur.html (200) — kept (NDSM Loods; zone capacities only, quote-only).
- ndsmwerf_zaalverhuur.html (200) — kept (NDSMWERF, 40 pax €700/dagdeel; free-ferry transit line printed).
- nieuwdakota_closing_jina.txt (422, 264 B) — reader error kept as a blocked source; `nieuwdakota_wayback.html` (200, snapshot 2026-07-15) — kept as a closed row (closing from January 2025).
- rialto_depijp_zaalhuur.html (200) — kept (Rialto De Pijp, Ceintuurbaan 338; Zaal Midden 51 stoelen; quote via zaalverhuur@rialtofilm.nl).
- spacebase_oudepijp.html (200) — kept (Buro De Pijp listing, max 50 personen, vanaf €4/h; marketplace 'From' fee quoted whole).
- taalhuis_verhuur.html (200) + taalhuis_verhuurbrochure.pdf (200, 27 MB) — kept (classrooms 12→40 pax; prices inside the brochure, not read this run — cost unknown declared).
- venu_closed.html (429) + `venu_postcard.html` (429) + `venu_closed_jina.txt` (200) — kept as a closed row (Permanently Closed; '~20 euros/hour' is a visitor-review line).
- veronica_schip.html (200) — kept (Het Veronica Schip, NDSM-Pier 1; decks 70–100 seated; in-house catering only; quote-only).
- workin_amsterdam.html (200) — kept (Spaces Herengracht Project Room, 50 pax; JSON-LD hourly €180 EUR; address Herengracht 124-128 printed in the capture's JSON-LD).
- zoku_event_space.html (200, redirected to an image URL — recorded) + `zoku_event_space_nl.html` (200, 1.28 MB) — kept (Zoku rooftop Event Space, Weesperstraat 105; U-vorm 52; min spend €7,000).

## Excluded leads (declared, never dropped silently)

- De Hallen Amsterdam — no headcount/rate in the capture (see above).
- Eurocrypt 2027 (miragather listing) — city printed as Eindhoven, not Amsterdam.
- Dutch Blockchain Week 2026 (coincoverage.org snippet) — snippet-only, not capture-backed.

## Crash-checkpoint note

All venue records were generated by `build_venues.py` in one pass (24 records:
`venues/`, `venues-bridged/`, `venues.raw.json`, `candidates.json`); the shortlist was
regenerated by `score_venues.py` after the final raw build (md5 recorded in
`evidence_summary.md`).
