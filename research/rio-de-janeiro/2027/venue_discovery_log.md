# Venue discovery log — Rio de Janeiro 2027 (RIO V2, card t_4823af3a)

Access dates: 2026-12-11 (batches 1–2) and 2026-12-12 (batch 3–4, geo, FX). Work root
`~/repo_dev/coe-events`, research only — no store, no page, no render, no publish, no commit.

## Starting list (R1 event pack venue leads)

The approved event pack (`events.json`, verdict 1374) names these venue leads; every one was
deep-dived (8 of 8):

1. **Riocentro** — SBC Summit Rio 2027, Web Summit Rio 2027, Bienal do Livro 2025 venue.
2. **Fairmont Rio de Janeiro Copacabana** — WITSA Global AI Summit 2027 venue (CONFLICTED with Marina da Gloria across organiser pages).
3. **Axia Marina da Glória** — WITSA Global AI Summit 2027 venue (CONFLICTED with Fairmont Rio).
4. **Sheraton Grand Rio Hotel & Resort** — AI Cities Summit | Brazil 2027 venue.
5. **ExpoRio Cidade Nova** — Blockchain.RIO 2027 venue.
6. **Píer Mauá** — Rio Innovation Week 2027 venue.
7. **IMPA (Jardim Botânico)** — PA²IN 2027 venue.
8. **Sambódromo da Marquês de Sapucaí** — Carnaval 2027 Grupo Especial venue.

Discovery added 2 small-room venues (items 9–10) to widen the 50-pax market:

9. **Coworking Town — Cinelândia** (Rua Santa Luzia 651, 25º andar, Centro) — published hourly rates R$ 69–89, largest room 20 people (shortfall declared).
10. **Concierge Coworking (Coworking Centro do Rio)** (Rua da Assembleia 93, Centro) — rooms to 20 people, rental window Mon–Fri 8–18h, rates unpublished.

Total: **10 venue records** (≤ 12 allowed). No permanently closed venue was found among the
leads or discovery — every captured operator page is active, so `venues.closed.json` is not
populated by this card (the closed-row convention stays available for later cards).

## Searches performed (web_search)

- "Riocentro Rio de Janeiro aluguel salas eventos capacidade"
- "Fairmont Rio de Janeiro hotel event space meeting rooms capacity"
- "Marina da Gloria Rio de Janeiro aluguel espaço eventos casa"
- "Píer Mauá Rio de Janeiro espaço eventos aluguel Píer 3 4 5 6 7 8 9"
- "IMPA Jardim Botânico aluguel auditório espaço eventos capacidade"
- "Sheraton Grand Rio Hotel & Resort meeting rooms events capacity"
- "ExpoRio Cidade Nova centro de eventos aluguel espaços capacidade"
- "Sambódromo Marquês de Sapucaí aluguel espaço evento corporativo capacidade"
- "aluguel sala eventos Rio de Janeiro 50 pessoas coworking centro capacity published"
- "Rio de Janeiro meeting room rental 50 people price per hour published event space"

## Platform lanes

`references/venue_platforms.json` has **no Rio coverage** (no entry matches `rio*`), so per
`venue_research_quality.md` the lane is web-search + operator sites only. Peerspace/Tagvenue/
Eventective/Vendry/Giggster/Space Cloud were not used as evidence lanes for this city.

## Blocked / typed-gap lanes (recorded, not hidden)

- **spacesworks.com/en/br/rio-de-janeiro/meeting-rooms** — HTTP 200 but a JS-rendered shell (82 chars of extracted text); no server-side room data. Blocked.
- **wework.com/l/meeting-rooms/rio-de-janeiro** — HTTP 403. Blocked.
- **exporiocn.com.br** — a sister ExpoRio site found in search ("Fornecedores exclusivos" line); NOT captured — the record cites exporcn.com.br only; the sister line is recorded as a non-locator mention.
- **rbxeventos.com.br/camarote-n1-2027** — JS shell for body text (3 lines), but its raw HTML carries a JSON-LD `streetAddress` for the Sambódromo (Avenida Trinta e Um de Março, CEP 20251-590) — used as a SECONDARY source for the address field only, recorded as derived.
- **instagram.com/p/DP4iWiSjqMg** (Píer Mauá Armazém 3, "Capacidade para até 3.000 pessoas") — search snippet only, not captured; snippet is not a locator, so the figure is NOT used in the record.
- **exporio-apresentacao.pdf** (ExpoRio commercial presentation) — captured, but has NO text layer (7 chars over 8 pages); kept as a typed gap, never quoted.
- **G1 Sambódromo article** — a press source (2023-03-03) reporting the Riotur 2021 hire price table; used as the primary locator for the dated price table with the date caveat recorded (not a current quote).
- **Wave Cenografia page (Píer Mauá)** — third-party ("não tem vínculo com a administração do local"); used only as secondary corroboration of the capacity gap and the ISPS-controlled access, never as the primary locator.

## Fetch inventory

- Batch 1 (14 URLs, all HTTP 200): riocentro convention-centre, fairmont meetings + arpoador room, axia marina espaços, piermaua espaços + sobre-eventos, sheraton marriott events, exporio home + reserva, impa uso-instalacoes + visitantes, sambodromo G1, gl-events riocentro, wavecenografia pier-maua.
- Batch 2 (8 URLs, all HTTP 200): impa novo-campus + como-chegar, riocentro como-chegar + contato, piermaua EN event page, exporio estrutura, fairmont social-events, axia marina faça-seu-evento, riocentro plantas 2024 PDF.
- Batch 3 (5 URLs): coworking.rio.br 200, coworkingtown.com.br 200, planrio.com 200 (aggregator, discovery context only), spacesworks 200-shell, wework 403.
- Batch 4 (2 URLs): impa como-chegar 200, rbxeventos 200 (JSON-LD address).
- Geo: 10 Nominatim captures (`captures/geo/`, manifest rebuilt from disk; IMPA building-level POI queries returned no hits — failed lookups saved; Píer Mauá needed a retry query after two empty responses).
- FX: `captures/venues/fx-BRL-usd-2026-12-12.json` (open.er-api.com, BRL→USD 0.173694, time_last_update_utc Sat, 12 Dec 2026 00:02:32 +0000).
- Photos: `captures/venues/photos_candidates.json` — ≤ 6 candidate URLs per venue extracted from the captured `<img>`/srcset elements (no invented URLs), HEAD-checked (status + content-type), rights basis = operator page capture, view kinds filename/alt-derived (no visual verification in this lane). Every venue has ≥ 1 usable-200 candidate; Fairmont candidates are brand/scene images with empty alts (context only, not room proof).

## Yield summary

- 10 schema-valid venue records (`venues.raw.json`, validator PASS exit 0).
- 246 quoted spans + 4 derived claims replay verbatim against their captures (0 missing).
- Published capacity figures: Fairmont (full 7-room chart + room cards), Sheraton (full 16-row chart), ExpoRio (floor-by-floor room capacities), Riocentro (100–720 seated range + PDF chart), Marina da Glória (venue-wide 5.000), Coworking Town (6–20 per room), Concierge (max 20), Píer Mauá (200-person minimum only), IMPA (none for the current campus; new-campus 213-seat auditorium is future), Sambódromo (venue-wide options only).
- Published rates: only Coworking Town (R$ 69–89/hour) and Sambódromo (Riotur 2021 table via G1: R$ 1.200–26.360/day) — everything else is inquiry-only and recorded as unpublished with the reason.
- Conflicts carried: WITSA venue (Marina vs Fairmont, unresolved from R1); Fairmont Arpoador 4-version capacity conflict; Fairmont ballroom 700 vs 600/410; Sheraton room-count 13 vs 14; Riocentro CEP 22783-127 vs 22780-160; Nominatim address-number variants (Píer Mauá 20 vs 10, Fairmont hotel vs mall hit, ExpoRio street variants, Concierge "Assembeia" vs "Assembléia"); Coworking Town unit-to-rate alignment (leading-alignment inference, question retained).
