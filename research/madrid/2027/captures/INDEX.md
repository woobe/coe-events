# Capture index — Madrid 2027 deep research run (accessed 2026-12-01)

Every page cited in `venues.raw.json`, `calendar_conflicts.json`, `communities.raw.json`, `reviewed-inputs.json` and `venues.closed.json` is saved here, plus the FX source, the Photon geocoder responses behind each coordinate, and the record of hosts that refused or returned nothing. Fetches used `curl -k` with a browser user agent and Spanish `Accept-Language`. Files are UTF-8 HTML unless noted. `*.txt` files are text extractions of the PDFs beside them.

## FX basis

- `fx_ecb_2026-12-01.xml` → https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml → HTTP 200, 1,547 bytes → ECB reference rates dated 2026-12-01: EUR 1 = USD 1.0907. See `../fx_evidence_2026-12-01.md`.

## Coordinates

- `geo/` holds 19 Photon (Komoot) responses and `geo/summary.json` with query, URL, hit count, matched label, house number, street and coordinates for each. Twenty-four venue records map onto 19 unique address queries.
- **Nominatim refused this host**: `nominatim.openstreetmap.org` returned HTTP 403 "Access denied" for every query on 2026-12-01. The geocoder was switched to Photon and that substitution is declared in `source_uncertainty_notes.md` and the gap list. `geo/neutro_hospital.json` is a failed lookup (the returned node is a music conservatory on a different street), which is why no coordinate is claimed for the Espacio Neutro Sala Gris room (the room is not recorded).
- `geo/matadero_legazpi.json` is the named complex node "Matadero Madrid, Centro de creación Contemporánea", not a door; `geo/pablovi_juanxxiii.json` matched the Colegio Mayor Pío XII at the same address as Espacio Pablo VI.

## Venue pages cited by records

- `aticco_madrid.html` → https://aticco.com/espacios-eventos-madrid/ (Workshop Teatro and Conference Room cards, prices)
- `aticco_molina.html` → https://aticco.com/aticco-maria-molina/ (the María de Molina building page; "Cantina" photograph, address)
- `aticco_contacto.html` → https://aticco.com/contacto/ (address block)
- `cink_salas.html` → https://cinkcoworking.es/salas-formacion-madrid/ (aula tariff table, 20-60 pax)
- `cn_sala.html` → https://cncentrosdenegocios.com/business-center/alquiler-de-salas-de-reuniones/sala-de-conferencia-madrid/ (Lagasca 95, 100/250/380 EUR, 45 vs 50 conflict, Núñez de Balboa)
- `colegioagora.html` → https://www.colegioagora.es/alquiler-de-espacios/ (sala polivalente, 40-50 pax, 400 EUR/8h)
- `cmi_espacios.html` → https://cmi.es/alquiler-de-espacios/ (Sala 6 teatro 50, 540 EUR day, Puerta de Toledo)
- `ail_auditorio.html` → https://www.alquiler-aulas-madrid.com/producto/espacio-auditorio-seminario/ (153 pax, 630/1,995 EUR)
- `md_sala_berlanga.html` → https://www.madrid-destino.com/espacios/sala-jorge-garcia-berlanga (70 pax, floor 1)
- `md_gloria.html` → https://www.madrid-destino.com/espacios/sala-gloria-fuertes (90 m2, 50 pax)
- `centrocentro_espacios.html` → https://www.centrocentro.org/centrocentro/espacios (Auditorio Caja de Música, 262 pax)
- `madrid_destino_tarifas.html` → https://www.madrid-destino.com/espacios-y-eventos/alquiler-de-espacios/tarifas-y-condiciones (index of the two tariff PDFs)
- `md_tarifas_comerciales_2025.pdf` / `.txt` → https://www.madrid-destino.com/sites/default/files/2025-07/2025%20TARIFAS%20COMERCIALES%20C.A.%20Act.%20Julio%2025.pdf (46 pages; Matadero p.13, CentroCentro p.17; El Taller, Nave 16, Berlanga, Gloria Fuertes, Caja de Música, hours)
- `md_tarifas_2026.pdf` / `.txt` → https://www.madrid-destino.com/sites/default/files/2026-10/20261020%20-%20Tarifas%20Web.pdf (7 pages; general event services, October 2026)
- `uc3m_precios.html` → https://www.uc3m.es/isec/condiciones-y-precios-de-uso-espacios-uc3m (2026 tariff table, 09:00-21:00, Saturday +50%, IVA excluded)
- `uc3m_eventos.html` → https://www.uc3m.es/sdic/espacios/espacios-para-eventos (room capacities and equipment, including Padre Soler recording sentence)
- `shed_salas.html` → https://www.theshedcoworking.com/salas-para-eventos-madrid/ (Jasper 40 auditorio, 158 EUR/2h, 08:00-23:00 weekdays, Velázquez/Príncipe de Vergara)
- `neutro_tarifas.html` → https://alquilerespaciosmadrid.com/tarifas/ (Sala blanca 75/100 EUR per hour, Daroca 34, Ventas/El Carmen)
- `neutro_blanca.html` → https://alquilerespaciosmadrid.com/sala-blanca/ (200 m2, aforo 80)
- `ih_muygrandes.html` → https://madrid.impacthub.net/eventos-reuniones/alquiler-salas-madrid-muy-grandes (Atenas 60, Lisboa 120, Canvas 60, Europa 120, 09:00-18:00)
- `ih_noticia_salas.html` → https://madrid.impacthub.net/noticia/nuevas_salas_eventos_centro_madrid/ (Lisboa 211 m2 / 120 pax, Atenas and Londres independent)
- `ih_precios.html` → https://madrid.impacthub.net/servicios-precios/ (meeting rooms from 20 EUR/h; event rooms quote-only)
- `utopicus_garage.html` → https://utopicus.es/auditorio-garage (174 m2, 130 pax, Metro Avenida de América)
- `utopicus_madnum.html` → https://utopicus.es/auditorio-madnum (350 m2, 270 pax, LED wall, translation booth, streaming)
- `circulo_alquiler.html` → https://www.circulobellasartes.com/alquiler-de-espacios/ (room list, Alcalá 42, no tariff)
- `circulo_zambrano.html` → https://www.circulobellasartes.com/espacio/sala-maria-zambrano/ (150 m2, 110-140 pax)
- `pablovi_agora.html` → https://espaciopablovi.es/agora (100 pax, LED screen, catering zone, Paseo Juan XXIII 3)
- `centrocentro_contacto.html` → https://www.centrocentro.org/centrocentro/contacto ("Dirección: Plaza de Cibeles, 1. 28014. Madrid" — the address cited by the two CentroCentro room records)
- `md_matadero.html` → https://www.madrid-destino.com/espacios/matadero-madrid (HTTP 200, but the page body loads by JavaScript; only the Madrid Destino footer address is present, no Legazpi address)
- `uc3m_contacto.html` (404) and `uc3m_campus_getafe.html` (404) → attempted official address pages; neither resolved, which is why the UC3M street numbers are declared as map inputs rather than operator claims.

## Rejected or blocked venue lanes (not evidence for any record)

- `salaagora_tarifas.html`, `agora_home.html`, `agora_espacios.html`, `agora_reservas.html`, `agora_aviso.html` → salaagora.com. Read in full, then **rejected**: the home page places the space at "el edificio 7 del World Trade Center Almeda Park, en Cornellà de Llobregat" (Barcelona). Its tariffs and capacities are not Madrid records.
- `lanave_quees.html` (403, 397 bytes) and `lanave_quees_dom.html` (310-byte shell); error log in `blocked/lanave_err.txt` → https://lanavemadrid.com/que-es-la-nave/. La Nave is a declared gap.
- `tagvenue_madrid.html` → https://www.tagvenue.com/es/salas-conferencias/madrid → HTTP 404, no Madrid inventory at that path.
- `peerspace_madrid.html` → https://www.peerspace.com/madrid → HTTP 403 (1,210-byte block page).
- `md_el_taller.html`, `md_taller2.html`, `md_capilla.html`, `md_espacios.html` → Madrid Destino room paths that returned HTTP 404; kept so the failed lookups are auditable.
- `casaamerica_espacios.html`, `casamerica_borges.html`, `casamerica_salas.html` → Casa de América; capacity is not printed on the pages reached, so no record was written.
- `circulo_teatro.html` (476 m2 patio, ~500 seats) and `circulo_sala_columnas.html` → read for context; too large for a 50-person brief.
- `bertelsmann.html` → https://www.espaciobertelsmann.es/alquiler/ (O'Donnell 10; no capacity or price printed, so no record)
- `utopicus_eventos.html` → https://utopicus.es/alquiler-salas-reuniones/madrid/centro-ciudad/sala-eventos (room index; event rooms +50 pax)
- `cink_contacto.html`, `cink_condesa.html` (404), `aticco_castellana.html` (404), `aticco_salas.html` (404), `ih_tarifas_classic.html` (404), `pablovi_auditorio.html` (404) → sub-pages that did not resolve; recorded so the funnel is auditable.

## Closed-venue evidence

- `closed_google_campus.html` → https://blog.google/intl/es-es/noticias-compania/la-nueva-etapa-de-google-for-startups-en-espana/ → Google's own blog: "hemos decidido cerrar el espacio físico de Campus Madrid a finales de 2025". Cited by `venues.closed.json`.

## Local-requirement claims

- `claim_constitucion.html` → https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229 → article 3.1: "El castellano es la lengua española oficial del Estado..."
- `claim_restauracion.html` → https://sede.comunidad.madrid/comunicaciones-declaraciones/inicio-actividad-restauracion → the restauración definition including "comidas y/o bebidas" and catering.
- `claim_852_2004.html` → https://eur-lex.europa.eu/legal-content/ES/TXT/HTML/?uri=CELEX:32004R0852 → HTTP 202 with no body (EUR-Lex gated the request); kept as a failed fetch, not cited by any claim.

## Communities

- `comm_pydata.html` → https://www.meetup.com/pydata-madrid/ (2,172 members; 2026-09-24 Orange Digital Center)
- `comm_aibuilders.html` → https://www.meetup.com/madrid-ai-builders/ (1,024; 65/62/44 attendees; Level Bar Generator)
- `comm_madridai_cv.html` → https://www.meetup.com/madrid-ai-machine-learning-and-computer-vision-meetup/ (671)
- `comm_aiperf.html` → https://www.meetup.com/ai-performance-engineering-meetup-madrid/ (2,456; Online)
- `comm_odsc.html` → https://www.meetup.com/odsc-madrid-data-science/ (3,844)
- `comm_mindstone.html` → https://www.meetup.com/mindstone-madrid-ai-meetup/ (990; Celonis, 2026-05-26)
- `comm_aidevs.html` → https://www.meetup.com/madrid-ai-developers-group/ (1,854; Online)
- `comm_spainai.html` → https://www.spain-ai.com/ (10,000+ community claim)
- `comm_cryptoplaza.html` → https://www.meetup.com/crypto-plaza/ (1,258; last event 2025-07-23)
- `comm_cryptomondays.html` → https://www.meetup.com/cryptomondayses/ (42; 2025-11-24)
- `comm_defimadrid.html` → https://www.meetup.com/defi-madrid/ (91; last event 2021-11-12)
- `comm_alastria.html` → https://alastria.io/ (500+ organisations)
- `comm_tetuan.html` → https://www.tetuanvalley.com/ (Startup School programmes)
- `comm_impacthub.html` → https://madrid.impacthub.net/ (coworking/community context; not a record)
- `comm_bitcointuesday.html` and `comm_cryptohangout.html` → **"Group not found"** pages from Meetup for the URLs tried; not records.

## Calendar

- `cal_southsummit.html` → https://www.southsummit.io/es/content/madrid (2-4 June 2027; new venue to be announced)
- `cal_techshow.html` → https://www.ifema.es/madrid-tech-show (27-28 October 2027)
- `cal_techshow2.html` → https://www.techshowmadrid.es/quienes-somos (pavilions 7-9, 10:00-19:00, co-located shows)
- `cal_fitur.html` → https://www.ifema.es/fitur/noticias/lanzamiento-2027 (20-24 January 2027)
- `cal_arco.html` → https://www.ifema.es/arco/madrid (3-7 March 2027)
- `cal_mbfw.html` → https://www.ifema.es/mbfw-madrid (15-18 March 2027)
- `cal_marathon.html` / `cal_marathon2.html` → https://rocknrollmadridrun.com/ and /informacion-general/ (25 April 2027)
- `cal_madring.html` → https://www.madring.com/notas-prensa/gran-premio-nueva-fecha (10-12 September 2027)

## Totals

- 93 directory entries at this level: **85 HTML pages, 2 PDFs, 2 PDF text extractions, 1 XML, this `INDEX.md`**, plus the `geo/` and `blocked/` directories.
- **21 files under `geo/`** (19 address responses + `summary.json` + the failed Hospital lookup).
- **1 file under `blocked/`** (`lanave_err.txt`).
