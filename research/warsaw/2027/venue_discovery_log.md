# Venue Discovery Log — Warsaw 2027 (V2 venue-depth card t_bd201fde)

Date: 2026-12-11. Worker: jnr-research. Scope: venue depth only — no events research, no store, no page, no publishing.

## Starting list
1. Approved 2027 event pack (`research/warsaw/2027/city_input.json` + `events.json`, verdict 1373) — its named venues: ORLEN Narodowy Conference Center, EXPO XXI, Ptak Warsaw Expo, Centrum Konferencyjne Legia, Multikino Złote Tarasy, Renaissance Warsaw Airport Hotel, Tor Wyścigów Konnych Służewiec (7 distinct).
2. Approved 2026-q4 Warsaw pack (`research/warsaw/2026-q4/venues.raw.json`, accessed 2026-08-20) — small-room leads: Impact Hub Warsaw, ADN Conference Center, WE EVENT Warsaw Trade Tower, Messalka Events, Samo Centrum Wszechświata, plus CIC Warsaw (Varso Place), Google for Startups Campus Warsaw, WeWork Krucza 50, Varso Place event space, workin.space (aggregator), warsaw.ai.

## Deep-dived (12 records in venues.raw.json)
Event-pack venues (7): ORLEN Narodowy CK, EXPO XXI, Ptak Warsaw Expo, Legia CK, Multikino Złote Tarasy, Renaissance Warsaw Airport Hotel, Tor Służewiec.
2026-q4 leads re-verified live (5): WE EVENT WTT, Impact Hub Warsaw, ADN, Messalka, Samo.

Lead facts from the 2026-q4 pack were used ONLY as starting points; every claim in the deliverable carries a fresh 2026-12-11 capture (or, for Impact Hub, an explicit uncapturable note plus the prior pack cited as the address/capacity source).

## Considered, not deep-dived (this card's 12-slot cap)
CIC Warsaw — Event Spaces at Varso Place; Google for Startups Warsaw (Campus Warsaw, Plac Konesera 1); WeWork Warsaw — Krucza 50; Varso Place — Event Space; workin.space (aggregator); warsaw.ai (address unconfirmed even in the prior pack). All six exist as leads in the 2026-q4 pack and can be deep-dived in a later card if the reviewer wants more depth.

## Dispositions and conflicts
- Impact Hub Warsaw: LEAD — UNCAPTURABLE LIVE. warsaw.impacthub.net DNS failure (curl exit 6, `_fetchlog_venues.json`); impacthub.net/warsaw 404; two Wayback attempts 404 (`impact-hub-warsaw-wayback.html`). Retained with unknown fields + contact-route question; NOT deleted (closed/unreachable rows kept per convention).
- Ptak Warsaw Expo: internal source conflict — 153 000 sqm exhibition space (about-complex page) vs 143 000 m² (for-organizers page). Recorded in the record's claims + a verification question.
- Multikino Złote Tarasy: published package rate "od 49 PLN netto/os. za pakiet konferencyjny od 100 osób" — the 100-person minimum excludes the 50-pax case; cost_basis recorded unknown with the figure preserved in claims. Street address (ul. Złota 59) comes from the approved event pack city_input.json; operator pages print no street — recorded as a conditional claim.
- EXPO XXI: no 50-person room figure on operator pages; the Cvent aggregator listing prints "Conference room D ... 50" — recorded as a conditional (aggregator) claim, unconfirmed by the operator.
- Renaissance: AV/Wi-Fi rest on one general operator sentence ("state-of-the-art audiovisual equipment and high-speed Wi-Fi") — marked confirmed with a conditional audit entry + per-room verification question.
- Legia: AV/internet claims split — operator folder PDF publishes "Bezpłatny symetryczny Internet WI-FI 150 Mb/s" (wifi confirmed); the AV-equipment/flipchart sentence is from the salebiznesowe.pl aggregator (conditional).
- ORLEN Narodowy CK: brochure/AV-spec PDF links are printed on the page but their URLs were not exposed in the captured HTML; per-room capacities unknown.

## Photos
`captures/venues/photo_candidates.json` — up to 6 candidate image URLs per venue with the page they came from; rights basis "operator page (capture from this card)" unless a claim note says otherwise. Multikino: no usable photo on the captured operator pages (stated per venue). No image URL invented from a filename pattern; no downloads beyond the capture pages themselves (the photo card is a later card in the chain).

## Gates (script: `_venues_gates.py`, run from research/warsaw/2027/)
- GATE1: 12 venues; per-venue 28-field audit (supported/conditional/unknown); totals supported 129 / conditional 50 / unknown 157.
- GATE2: 90 claims, all carry source_url + source_title + accessed_on + quoted_span + capture path; 90/90 quote-containment checks PASS; 0 missing.
- GATE3: `validate_schema.py venue venues.raw.json` → PASS, exit 0.
- GATE4: `git status --porcelain` → 0 modified/staged lines outside research/warsaw/; the only untracked entry is research/warsaw/2027/ itself.
- FX: `captures/venues/fx-pln-usd-2026-12-11.json` — open.er-api.com, 0.241735 USD per PLN, time_last_update_utc 2026-12-12T00:02:32Z. Used only for the WE EVENT published-rate conversion (5 000 PLN → 1 208.67 USD).

## Reviewer guidance
Re-fetch two venues' pages and confirm capacity basis + rates for the 50-person case. Recommended: WE EVENT (`https://www.sala-eventowa-warszawa.pl/` — published PLN rates, 9:00–17:00 window, room capacities) and Renaissance Warsaw Airport Hotel (`https://www.marriott.com/en-us/hotels/wawbr-renaissance-warsaw-airport-hotel/events` — capacity chart, C+D 80 theatre). Also check that nothing marked supported is a general marketing claim (Renaissance AV/Wi-Fi is the borderline case; it carries a conditional audit entry).

## Memory bank
No bank update — manager-owned (per the venue-deep-dive lane convention). State change reported via the card handoff.
