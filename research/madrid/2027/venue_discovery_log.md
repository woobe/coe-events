# Venue discovery log — Madrid 2027

Access date **2026-12-01**. Sources read in Spanish and English. Work root `/home/joe/repo_dev/coe-events`, research only.

## Lanes opened

| Lane | Opened | Result |
|---|---|---|
| Venue-owned sites (search + direct fetch) | yes | the only lane that produced scored records |
| Plan-event venue-platform registry | yes | helper returns `No active platform coverage in registry; standard web discovery used.` for `madrid-es` (registry covers Giggster/New York, Space Cloud/Seoul, Tagvenue/Boston+New York only) |
| Tagvenue Madrid | yes — `https://www.tagvenue.com/es/salas-conferencias/madrid` returned **HTTP 404** | lane closed, no Madrid inventory at that path |
| Peerspace Madrid | yes — `https://www.peerspace.com/madrid` returned **HTTP 403** | lane closed, block page saved |
| Madrid Destino (municipal venues + published tariff PDF) | yes | 4 Madrid Destino rooms priced from the tariff PDF; the `El Taller` room page itself 404s |
| UC3M published tariff + room pages | yes | 3 rooms, exact 09:00-21:00 window, Saturday surcharge |
| Photon geocoder | yes | 24 room records mapped onto 19 queries; 1 failed lookup (Hospital 2) |
| Nominatim | attempted, refused | HTTP 403 for every query; substituted Photon, declared |

## Search route (Spanish and English)

`alquiler sala conferencias Madrid 50 personas precio día tarifas` · `alquiler espacio eventos Madrid 50 personas precio por día 2026` · `"salas" alquiler Madrid auditorio 60 personas tarifa hora` · `Impact Hub Madrid event space hire price capacity` · `Matadero Madrid alquiler de espacios tarifas nave 16 precio` · `Círculo de Bellas Artes Madrid alquiler de espacios tarifas salas` · `La Nave Madrid cesión de espacios` · `Universidad Carlos III Madrid alquiler de espacios tarifas` · `CentroCentro Cibeles alquiler espacios "Sala Jorge García Berlanga" aforo` · `Matadero Madrid "El Taller" espacio alquiler aforo` · `Impact Hub Madrid tarifas salas grandes` · `Espacio Bertelsmann Madrid alquiler de espacios tarifas aforo` · `"Sala Ágora" Madrid espacio eventos dirección` · plus direct fetches of the operator pages listed in `captures/INDEX.md`.

## Candidate funnel

**Accepted as a scored record (24 rooms from 17 operators).** Aticco Madrid Workshop Teatro and Conference Room; Cink Aula 60 (Condesa de Venadito); CN Centros de Negocios Lagasca; Colegio Ágora sala polivalente; CMI Higher Education Sala 6; AIL Spaces auditorio/seminario; CentroCentro Sala Jorge García Berlanga, Sala Gloria Fuertes and Auditorio Caja de Música; Matadero El Taller; UC3M Salón de Grados and Aula Magna (Rectorado, Getafe) plus Salón de Grados (Auditorio Padre Soler, Leganés); The Shed Sala Jasper; Espacio Neutro Sala Blanca; Impact Hub Madrid Atenas, Lisboa, Canvas and Europa; Utopicus The Garage and Madnum auditoriums; Círculo de Bellas Artes Sala María Zambrano; Espacio Pablo VI Ágora.

**Rejected, with the reason (nothing here is silently dropped).**

- **Sala Ágora (salaagora.com)** — read in full (tariffs, spacious rooms, 40-55 and 65-85 pax) and then rejected: the operator's own home page places the space at "el edificio 7 del World Trade Center Almeda Park, en Cornellà de Llobregat", in Barcelona. Three attractive Madrid-looking rooms were therefore removed from the set.
- **La Nave Madrid** — HTTP 403 to curl; the headless render returned a 310-byte shell. Spain's biggest startup hub is a declared gap, not a record.
- **Casa de América** — Palacio de Linares, Plaza de Cibeles, Metro Banco de España, but neither the room pages nor the hire page print a capacity or a tariff; no record.
- **Espacio Bertelsmann** — O'Donnell 10; the hire page describes salón de actos, zona polivalente, sala privada and recepción but prints neither capacity nor price; no record.
- **Círculo de Bellas Artes Teatro** — 476 m2 patio de butacas, roughly 500 seats; far above the 50-seat brief. The Sala María Zambrano (110-140) is the Círculo record.
- **Matadero Nave 16** — 26,000 EUR for the event day (15,600 EUR half day) and thousands of square metres; priced in the same PDF but not a 50-person candidate. Nave 16.2/16.4 at 7,200 EUR are still five times the budget.
- **Aticco Castellana** — the event page filters by building but the Castellana page returned 404 in this run; only the María de Molina rooms are recorded, and their building assignment is a question.
- **Cink's other three sedes** — the tariff is published by capacity band, so the 60-pax band is one record with a room-assignment question rather than four duplicate records.
- **UC3M "aula grande (>50 plazas)" at 325 EUR/day** — no room-level capacity is printed for the generic "aula grande" line, so no record; the three named halls carry printed capacities.
- **Cink, Colegio Ágora, Espacio Neutro and Círculo rooms below 40 seats** — not recorded separately; the 40-seat floor used by the Milan and Stockholm bundles is kept.

## What the market looks like

Madrid's 50-seat market splits into four priced layers and one unpriced layer.

- **Coworking and business-centre rooms are the value layer.** CN Lagasca (380 EUR/day, 45 pax), Colegio Ágora (400 EUR/8h, 40-50 pax), CMI (540 EUR/day including IVA, 50 pax, two minutes from Puerta de Toledo), Cink (700 EUR/day, 60 pax) and Aticco (2,160 EUR/9h, 50 pax, TV and microphone system) all publish a day or block price and a room-level capacity.
- **The municipal/cultural layer is priced but equipment-blind.** Madrid Destino publishes a full tariff PDF for CentroCentro and Matadero, so a 70-seat soundproofed room (Berlanga) costs 3,500 EUR for the event day plus 1,200 EUR for a set-up day, and a 50-seat room (Gloria Fuertes) 1,200 EUR — but the room pages print no screen, Wi-Fi or catering rule. Madrid's public venues price the space, not the service.
- **The university layer is the only one that prints the preferred window.** UC3M's tariff page states the 09:00-21:00 window, the 50% Saturday surcharge and IVA exclusion in one place; that single page is better window evidence than every commercial venue in the set combined.
- **The brand-name layer is quote-only.** Impact Hub Madrid, Utopicus, Círculo de Bellas Artes and Espacio Pablo VI publish capacity, location and sometimes equipment, but no tariff. They are 8 of the 24 records and every one is a lead on cost.
- **Transit is printed far less often than capacity.** Only six rooms name a station on their own pages; eighteen carry a location question. Madrid venue pages assume you know the city.

The consequence is a 13/11 shortlist split: the shortlist is made of priced coworking rooms plus the three UC3M halls and the CentroCentro rooms, and the leads are the quote-only brands plus the rooms whose capacity is still in dispute.
