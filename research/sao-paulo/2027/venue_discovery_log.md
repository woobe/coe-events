# Venue discovery log — São Paulo 2027 (R1, card t_ce3b529e)

Access dates: 2026-12-13 (all batches). Work root `~/repo_dev/coe-events`, research only —
no store, no page, no render, no publish, no git, no registry edits, no memory_bank.md.

## Starting list

This card researches venues, communities and events in one pass (the Rio bundle shape,
`research/sao-paulo/2027/`). No prior São Paulo venue leads existed; the list below was built
from web_search discovery across the three requested clusters (Centro, Paulista,
Vila Madalena/Pinheiros) plus labelled adjacent neighborhoods (Itaim Bibi, Higienópolis,
Perdizes).

## Venue records (26)

Cluster split (recomputed from venues.raw.json evidence.cluster): {"centro": 2, "paulista": 13, "vm-pinheiros": 8, "adjacent": 3}.
Published capacity figures: 20 records (ACSP Sede (Associação Comercial de São Paulo), ACSP Distrital Centro (Liberdade), Aluguel de Sala SP — Auditório D, ACSP Unidade Avenida Paulista (Edifício Santa Filippa), Central Park Jardins — Sala Paulista, Central Park Jardins — Salão Jardins Sky View, Espaço Águia (Av. Paulista 1274), Espaço Alameda Campinas, FGV — Sala FGV 9 de Julho (Edifício John F. Kennedy), Impacta — Unidade Paulista, Meliá Paulista (hotel), Eureka Coworking — Av. Paulista 2439, Eureka Coworking — Av. Paulista 688, Blocktime Coworking Heroes — Sala de Eventos (Bat Caverna), Spaces Vila Madalena - Pinheiros (Fradique room), Spacevents — Sala Multiuso (Vila Madalena), Be in — Auditório (Pinheiros), Spotz — Espaço para eventos - Vila Madalena (CODEC P.), Sesc Pinheiros — Auditório, Mackenzie Soluções — auditórios (Campus Higienópolis)).
No published figure fits 50 (capacity_comfortable 0 = unknown convention): 6 records (Essente (Av. Paulista, em frente ao MASP), Japan House São Paulo — locação, WeWork Purpurina 400 (Vila Madalena), WeWork Butantã 194 (Pinheiros), Blue Tree Premium Paulista (hotel), PUC-SP — auditórios e espaços (Perdizes)).
Published rates: 8 records (Central Park Jardins — Sala Paulista, Central Park Jardins — Salão Jardins Sky View, Blocktime Coworking Heroes — Sala de Eventos (Bat Caverna), Spaces Vila Madalena - Pinheiros (Fradique room), Spacevents — Sala Multiuso (Vila Madalena), Be in — Auditório (Pinheiros), WeWork Purpurina 400 (Vila Madalena), WeWork Butantã 194 (Pinheiros)) — FX BRL->USD 0.173681 (open.er-api.com, "Sun, 13 Dec 2026 00:02:32 +0000", captures/venues/fx-BRL-usd-2026-12-13.json).

## Searches performed (web_search)

- "aluguel sala eventos São Paulo 50 pessoas centro Paulista capacidade publicada preço"
- "coworking São Paulo aluguel espaço eventos Vila Madalena Pinheiros preços por hora"
- "auditório Centro São Paulo aluguel eventos capacidade 50 pessoas República Sé Bela Vista"
- "Sesc Pinheiros Sesc Vila Madalena aluguel auditório espaço eventos capacidade preços"
- "hotel sala reuniões auditório aluguel São Paulo centro Avenida Paulista capacidade 50 pessoas preço"
- "aluguel auditório universidade São Paulo FGV PUC Mackenzie Insper eventos capacidade preço"
- "Japan House São Paulo MiTo MIS Centro Cultural Fiesp aluguel espaço eventos capacidade"
- "Woba aluguel salas eventos São Paulo Pinheiros Vila Madalena capacidade preço published"
- "GITEX AI LATAM 2027 Sao Paulo venue dates organizer"
- "GISEC LATAM 2027 Sao Paulo March dates venue cybersecurity"
- "São Paulo 2027 conference technology AI event dates announced agenda"
- "comunidade inteligência artificial São Paulo meetup grupo encontros mensais 2026 2027"
- "Web3 blockchain crypto community São Paulo meetup grupo eventos 2026"
- "startup community São Paulo grupo empreendedores meetup 2026"

## Platform lanes

`references/venue_platforms.json` has no São Paulo entry (no key matches sao-paulo/BR), so per
`venue_research_quality.md` the lane is web-search + operator sites only. Tagvenue/Peerspace/
Woba/Spacevents/Spotz/workin.space/spacesworks pages were used as captured web sources, with
`source_support` questions where the capture is a third-party platform.

## Blocked / typed-gap lanes (recorded, not hidden)

See reviewed-inputs.json declared_gaps (blocked_lane entries): aitinkerers all_cities 403 shell
(reader fallback captured), wework 403 (reader fallbacks captured), japanhouse 403 (reader thin),
fiesp 403 (reader thin), spacesworks JS shell (reader fallback captured), melia.com 403 (aggregator
capture used), khipu 403 (reader fallback captured), gartner 403 shell, saopauloinnovationweek DNS 000,
febrabantech 12-byte shell, auditoriox 404, alameda contato 404, techcripto 403.

## Fetch inventory

- Batch 1 (36 URLs, captures/venues/fetchlog_batch1.json): operator/platform pages for all candidates.
- Batch 2 (29 URLs, captures/fetchlog_batch2.json): event organiser pages, community pages, reader fallbacks.
- Geo: 26 Nominatim captures (captures/geo/, first query + retries for 6 slugs; manifest geo_results.json).
- FX: captures/venues/fx-BRL-usd-2026-12-13.json (open.er-api.com, BRL->USD 0.173681).
- Photos: captures/venues/photos_candidates.json (≤6 candidates per venue, HEAD-checked where possible;
  view kinds filename/alt-derived, no visual verification in this lane).

## Yield summary

- 26 schema-valid venue records (venues.raw.json, validate_schema.py venue PASS exit 0).
- Scorer: venues.shortlist.json — 0 eligible, 0 shortlist_ready, 26 lead (all records carry material
  confirmation questions: capacity assignment, published rates, catering/alcohol licence routes, transit/accessibility gaps).
- Events: 12 dated 2027 events included, 13 candidates excluded with reasons.
- Communities: 12 records with contact routes.
- Holiday interaction: 29 calendar_conflicts records (19 BR rows + 10 BR:sao-paulo rows),
  weekday census in _holiday_weekday_census.json.
- Closed venues: none found among candidates at access date (declared in reviewed-inputs.json).
