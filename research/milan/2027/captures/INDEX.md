# Capture index — Milan 2027 deep research run (accessed 2026-12-01)

Every page cited in `venues.raw.json`, `calendar_conflicts.json` and `communities.raw.json` is saved here, plus the FX source, the Nominatim responses that carry each coordinate, the discovery captures, and the notes on hosts that refused or timed out. Fetches used `curl` with a browser user agent and Italian `Accept-Language` (`captures/*.html`), and headless Chromium `chrome-headless-shell` (`--dump-dom`, 45 s virtual time) for the two JavaScript sites that served no content to curl (`base_home.html`, `copernico_eventi.html`). Files under `blocked/` are the pages that refused, timed out or no longer exist; they are **not** evidence for any record.

## FX basis

- `fx_ecb_2026-12-01.xml` → https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml → HTTP 200, 1,547 bytes → ECB euro foreign exchange reference rates, **reference date 2026-11-30**, EUR 1 = USD 1.0894 — the basis for every USD figure in this package (see `fx_evidence_2026-12-01.md`).

## Venue records — 20 records in `venues.raw.json`

**FAST Centro Congressi — Aula A, Aula Morandi, Aula Maggiore (never on the same building)**
- `fast_congressi.html` → https://fast.mi.it/centrocongressi/ → the congress page with the four rooms and prices: Aula Maggiore 235 posti (reducible to 156) €2,450 + IVA/day, Aula Morandi 123 posti €1,500 + IVA/day, Aula A 50 posti / 36 ferro di cavallo / 100 mq €840 + IVA/day, Aula B 34 posti €690 + IVA/day; lists WiFi, Media PRO and Ristorazione among services — the cited source for all three FAST records.
- `fast_contatti.html` → https://fast.mi.it/contatti/ → address **Piazzale R. Morandi 2, 20121 Milano**, and the transit block quoted by all three FAST records: "Metropolitana linea 1 (rossa), fermata Palestro", "Metropolitana linea 3 (gialla), fermata Turati o Montenapoleone", "Bus 96 e 84 fermata Cavour", "Tram 1 fermata Cavour", Stazione Centrale 2 km.
- `fast_aule.html` → https://fast.mi.it/le-aule/ → 404, kept only to show the per-room detail page does not exist at that path.

**Diadema Academy — Auditorium**
- `diadema_auditorium.html` → https://affitto-sala.com/portfolio/auditorium/ → 110 mq audience area, 15 mq stage, 15 mq backstage/regia, "Capienza fino a 100 partecipanti", laser projector, 55" monitors, AV control room, camera, Wi-Fi, "790 € + IVA per l'utilizzo giornaliero; 620 € + IVA per mezza giornata", reception hours 9:00-18:00, Via Bolama 11/3, M1 Villa San Giovanni — the cited source.

**Teatro Spazio Tertulliano — Sala**
- `tertulliano.html` → https://www.spaziotertulliano.it/affitto-teatro-milano.html → 97 posti, stage 7.50 × 9.50 m, tariffs Sera €550 (19.00-23.30), Intera giornata €790 (9.00-23.30), Mattina e pomeriggio €550, Pomeriggio e sera €650, all IVA esclusa, with the technical list and the "su richiesta" caveat — the cited source.
- `tertulliano_contatti.html` → https://www.spaziotertulliano.it/contatti/ and `tertulliano_dove_siamo.html` → https://www.spaziotertulliano.it/dove-siamo/ → both print "Spazio Tertulliano via Tertulliano 70 20137 Milano" and contact details but no metro, tram or station — the evidence that this record's transit is a genuine unknown, not an omission.

**Campo Teatrale — Sala teatrale**
- `campo_teatrale.html` → https://www.campoteatrale.it/affitto-location-teatro/ → 98 posti a sedere, 60 mq stage, foyer, four rooms 55-90 mq, hire bands 4 h / 8 h / full day 10:00-24:00, May-June surcharge, "La nostra sede fornisce anche Catering / Video e Live streaming / Foto", optional videoprojector with 2.59×1.98 m or 4.5×2.6 m screen, and the transit facts "Metro MM2 Udine-Lambrate" / "Stazione Milano Centrale – 3,4 km"; the price calculator is client-side so no figure is in the served HTML — the cited source for capacity, window, transit and the null cost.

**Hotel Genius Downtown — Sala Meeting**
- `genius_sala.html` → https://www.geniushoteldowntown.com/sala-meeting/ → 50 mq, 18 U-shape / 30 platea / 18 scuola / 40 cocktail / 40 cena, videoprojector, 1.94×2.50 m screen, Bose 5+1, dedicated Wi-Fi, package table 08:30-12:30 €350, 14:30-18:30 €450, 08:30-18:30 €650, 08:30-24H €750, "IVA 10% inclusa" — the cited source.
- `genius_contatti.html` → https://www.geniushoteldowntown.com/contatti/ → address **Via Porlezza 4, 20123 Milano** and the transit answer "Qual è la fermata metro più comoda?" → "Le più comode sono Cadorna e Cairoli, entrambe vicine all'Hotel Genius Downtown Milano".

**Stella33 Santa Giulia — Arena**
- `stella_arena.html` → https://stella33.com/ambienti/arena/ → 60 mq, "audience fino a 40 persone", Wi-Fi + audio + technical support included, "schermo aggiuntivo" available for rent, €80/hour, €300 half day, €350 day, catering on request — the cited source for capacity, price and the screen exclusion.
- `stella_sale.html` → https://stella33.com/sale-meeting-milano/ → the centre-level page: The Hive (MIND) 4-60 seats from €30/h, Stella Santa Giulia 6-20 seats plus "Arena eventi da 55 posti" from €35/h — kept as context; the room page's own 40-person figure governs the record.
- `stella_spark.html` → https://stella33.com/spazi/milano-spark-business-district/ → "INDIRIZZO: Via Luigi Russolo 9 – 20138 Milano", 250 m from Rogoredo station — the address source.
- `stella_contatti.html`, `stella_sedi.html` → contact pages that print no address (kept to show the address was looked for elsewhere).

**Factory Plus (ex Cariplo Factory) — Sala Arena, Sala Joule**
- `factoryplus_spazi.html` → https://factoryplus.eu/gli-spazi-eventi/ → "due sale... fino a 150 persone di capienza massima", Sala Joule "può ospitare fino a 150 persone", Sala Arena "fino a un massimo di 65 persone", FAQ "Arena e Joule possono ospitare rispettivamente fino a 100 e 180 persone", footer "Sede operativa Via Bergognone 34, 20144 Milano", transit "a pochi minuti a piedi dalla metro di Porta Genova" — the cited source for both records; no price appears anywhere on the page.
- `cariplo_home.html` → https://www.cariplofactory.it/ → redirects to factoryplus.eu, the evidence that this is the former Cariplo Factory venue.

**Zumbini 6 — Auditorium**
- `zumbini6.html` → https://www.lacordata.it/zumbini-6-location-eventi-affitto-milano/ → "auditorium di oltre 200 mq e una sala al terzo piano di 40 mq", "AUDITORIUM 230mq, a partire da 255€ al giorno", "SALA MANHATTAN 40mq, a partire da 75€ al giorno", "GIARDINO... a partire da 200€ al giorno", facilities "impianto amplificazione / videoproiezione / Wi-Fi e fibra ottica", ristorante-pub interno, Via Bonaventura Zumbini 6 — the cited source; no seat count is printed.

**Avanzi Coworking — Open space**
- `avanzi.html` → https://avanzi.org/coworking/ → the coworking page: "Un open space di 350mq che ospita fino a 50 posti. Consigliato per conferenze, workshop, hackathon, presentazioni", outdoor space, "Servizio Catering Upcycle per coffee break, lunch e aperitivi", Via Ampère 61/A, MM2 Piola, quote on request — the cited source.

**ICS Milan Symbiosis — Auditorium**
- `ics_symbiosis.html` → https://www.icsmilan.com/it/about/campus/ics-symbiosis/affitta-i-nostri-spazi → "Affitta l'Auditorium (310 posti)", "attrezzature tecniche di base", tariff table weekdays 18:00-20:00 €900, 20:00-22:00 €1,200; Saturday 08:00-13:00 €1,200, whole day 08:00-18:00 €2,000, extra hours €80/h; Sunday whole day €2,400; all IVA esclusa; Viale Ortles 46 — the cited source.
- `ics_campus.html` → https://www.icsmilan.com/it/about/campus/ics-symbiosis → the campus page: Viale Ortles 46, Municipio 5, 10,000 mq; no metro, tram or station is printed, so this record's transit is a genuine unknown.

**Palazzo Affari — Sala Meeting (SoGeni / Foody)**
- `palazzo_affari_disposizione.pdf` → https://sogemispa.it/assets/servizio-clienti/Disposizione%20n.13-signed.pdf → signed disposition of 4 September 2025: "SALA RIUNIONI MEETING 1° PIANO PALAZZO AFFARI — Allestimento fino a 50 posti — mq. 105 — Proiettore — Videocamera per videoconferenza — Microfoni (esclusa assistenza tecnica)", with half-day and whole-day rates printed against the row, plus "Parcheggio con posti auto riservati, WiFi, Bar/Caffetteria in loco" — the cited source. **Extraction note:** the PDF's amount glyphs are subset-encoded and the whole-day figure does not render from this capture in this environment, so the record carries no cost figure and a `cost_unknown` + `final_quote` pair of questions. The room, equipment and services are all legible in the capture.
- `sogemi_contatti.html` → https://sogemispa.it/contatti → the transit routes to Palazzo Affari: "Metropolitana M3" / "Porta Romana", "Metropolitana M4" / "Repetti", "Passante S1, S2, S5, S6 e S13" / "Porta Vittoria", plus the statement that reaching Palazzo Affari needs no access to the market area — the transit source.

**Teatro Corvetto — Sala**
- `corvetto.html` → https://teatrocorvetto.it/affitta/ → "Il Teatro Corvetto di viale Lucania 18 a Milano (MM3 Corvetto) ha una capienza di 200 posti", stage, audio, lights, video, suitable for conferences and meetings — the cited source; no price.

**Teatro Filodrammatici — Sala teatro**
- `filodrammatici.html` → https://teatrofilodrammatici.eu/affitto-teatro-milano/ → "200 posti, di cui 150 in platea, 33 in una prima galleria e 17 in una seconda galleria", stage 6×8 m, grid and fire curtain — the cited source.
- `filo_contatti.html` → https://teatrofilodrammatici.eu/contatti/ → "Piazza Paolo Ferrari, 6 (angolo via Filodrammatici), 20121 Milano", "Tram 1, 2, 12, 14", "M1 + M3 Duomo", BikeMI "Palazzo Marino, Duomo, Cordusio".

**Fondazione Milano — Auditorium Lattuada**
- `fondazione_milano.html` → https://fondazionemilano.eu/sedi/location-per-eventi-fondazione-milano → "Auditorium Lattuada — Auditorium (150 posti), Foyer (40 posti)", "Sistema video proiezione, schermo, sistema audio, possibilità di audiovideoregistrazione, ... possibilità di connessione dati", "Disponibilità: Tutto l'anno", Corso di Porta Vigentina 15/A, and the note that civic-institute rates are set by Deliberazione di Giunta comunale n. 939/2024 — the cited source; the tariff itself is not reproduced on the page.
- `fm_lattuada_come_arrivare.html` → https://fondazionemilano.eu/auditorium-lattuada-corso-di-porta-vigentina-15-a → the venue's own "Come arrivare" block for Lattuada: "METRO M3 Crocetta, M3 P.ta Romana", "TRAM 9, 16, 24", "BUS 65, 71", address Corso di Porta Vigentina 15/A — the transit source for this record.
- `fondazione_contatti.html` → https://fondazionemilano.eu/contatti → Foundation contact page; prints no station for either Auditorium, kept to show the transit question was pressed.

**Impact Hub Milano — Sala Creative**
- `ih_eventi.html` → https://milan.impacthub.net/eventi-e-riunioni/ → Milano rooms: Sala Innovation 15 mq max 8, Sala Creative 40 mq max 30, Social Kitchen (two communicating rooms), Giardino esterno; "Sede operativa: Via Aosta 4 – 20155 Milano" — the cited source, and the evidence that no Milano room reaches 50.
- `ih_contatti.html` → https://milan.impacthub.net/contatti/ → the transit block: "In metro: Fermata Cenisio (M5)", "Tram 12: fermata Via Mac Mahon Via P. Eugenio", "da Garibaldi FS: 2 fermate sulla metro M5", same Via Aosta 4 address — the transit source.

**Fondazione Milano — Auditorium Villa Simonetta**
- `fondazione_milano.html` → https://fondazionemilano.eu/sedi/location-per-eventi-fondazione-milano → same page as the Lattuada record: 'Villa Simonetta, Civica Scuola di Musica Claudio Abbado — Auditorium (95 posti)', 'Pianoforte gran coda, pianoforte coda, pianoforte verticale, clavicembalo, studio di registrazione attrezzato', 'Disponibilità: Fine settimana - luglio - agosto', 'Via Stilicone, 36 20154 - Milano' — the cited source. No metro, tram or station is printed for this address on the location page or `fondazione_contatti.html`, so the record carries transit as unknown.

**Comune tariff instrument (context, not a venue record)**
- `comune_spazi_culturali.html` → https://www.comune.milano.it/servizi/cultura/spazi-culturali-per-eventi-e-iniziative → "Le tariffe sono definite dalla Deliberazione di Giunta comunale n. 939 del 2 agosto 2024", page updated 26/06/2026 — the civic tariff instrument referenced by both Fondazione Milano records.
- `blocked/fabbrica_del_vapore_spazi_503.html` + `blocked/fabbrica_del_vapore_503.txt` → the Fabbrica del Vapore spaces page returned HTTP 503 "Maintenance - Comune di Milano" twice, so **no Fabbrica del Vapore record exists** in this bundle. Its free-text room description in search results was deliberately not used as evidence.
- `fabbrica_home.html` → https://www.fabbricadelvapore.org → the Fabbrica del Vapore home page (Comune di Milano), captured while chasing the dropped lead; it carries the venue's identity and no room capacity or rate, so it is discovery context only, never a record source.

**EcoTeatro — Sala**
- `ecoteatro.html` → https://www.ecoteatro.com/affitta-il-teatro/ → "EcoTeatro, in via Fezzan 11", "497 posti a sedere disposti su due livelli: platea (308 posti + 4 riservati a disabili in carrozzina) e galleria (185 posti)", transit "autobus 58 e 67", "filobus 90 e 91", "a circa 500 metri dalla metropolitana M1 (linea rossa, fermata Gambara o Bande Nere) e dalla metropolitana M4 (linea blu, fermata Tolstoj)", hire contact affittisala@ecoteatro.org — the cited source; no price.

**Discovery-only venue captures (not cited as evidence)**
- `spaziopin_home.html`, `spaziopin_sale.html` → https://spaziopin.it/ and /sale/ → Sala Cosmo with stage and two maxi screens, addresses Viale Monte Santo 5 and Viale Sondrio 5; the room-level prices and capacities are rendered in a booking widget and were not captured, so no record was written.
- `kokospot.html` → https://kokospot.com/offices → marketplace listing (Sala Corsi 60 posti, 100 m²) — discovery only, not venue-owned.
- `meet_home.html`, `meet_location.html` → https://www.meetcenter.it/ and /it/location/ → MEET Digital Culture Center pages; no rental capacity or price is published, so no record.
- `base_home.html` → https://base.milano.it/ (headless Chromium; curl times out) → BASE Milano home: Project House coworking, Sala studio, event programme; no published room rates, so no record.
- `mind_home.html`, `mind_venues.html` → https://www.mindmilano.it/ and /venues/ (404) → MIND district pages; no venue rate card reached.
- `pacta.html` → https://www.pacta.org/affitto-sala/ → PACTA Salone 24×14 m open space, hire by email; no capacity or price, so no record.
- `salaconferenzemilano.it` capture (`salaconferenze.html`) → https://www.salaconferenzemilano.it/ → 1,698-byte JavaScript shell; nothing readable.
- `tag_calabiana_green_house.html`, `tag_campus.html`, `tag_eventspaces.html` → Talent Garden event pages → all HTTP 404 (see `blocked/talentgarden_pages_404.txt`).
- `copernico_eventi.html` → https://www.copernico.it/it/spazi-eventi/ (headless Chromium) → domain parking page (see `blocked/copernico_parked.txt`).
- `tagvenue_list.html` → https://www.tagvenue.com/it/affitto-sala/milano → 404, no Italian coverage.

## Community records — 11 records in `communities.raw.json`

Every record's `contact_info` is its own Meetup group page, labelled "Meetup group page (contact the organisers)" — a public route only, with no email address or phone number stored.

- `comm_pydata.html` → https://www.meetup.com/pydata-milano/ → 1,562 members; past events 2026-11-19 TeamSystem (42 attendees) and 2026-10-21 ShopFully (39).
- `comm_pymi.html` → https://www.meetup.com/python-milano/ → 1,185 members; 2026-09-16 PyBirra, 2026-05-06 buildo (43), 2026-03-04 TAG Calabiana (51); "We are also the host a PyData Chapter".
- `comm_data-science-milan.html` → https://www.meetup.com/data-science-milan/ → 2,460 members; past event 2026-11-16; monthly digest and Slack advertised.
- `comm_milano-chatbots-meetup.html` → https://www.meetup.com/milano-chatbots-meetup/ → 2,337 members; 2026-11-17 and 2026-10-06.
- `comm_genai_italy.html` → https://www.meetup.com/it-it/ai-milan/ → [Gen]AI Italy, 59 ratings, no member count; 2026-11-18 TAG Calabiana, 2026-10-07 adesso.it, 2026-05-12, 2026-03-25.
- `comm_crypto-milan.html` → https://www.meetup.com/crypto-milan/ → 14 members; 2026-09-25 Spiller Via Larga 8.
- `comm_wimlds.html` → https://www.meetup.com/milan-women-in-machine-learning-and-data-science/ → 671 members, private group, past events hidden.
- `comm_startup-milano.html` → https://www.meetup.com/startup-milano/ → Startup Global, 175 members; 2026-01-19 Doppio Malto Duomo (14 attendees), 2024-06-07 (27).
- `comm_bigdata-ai-milano.html` → https://www.meetup.com/bigdata-ai-milano/ → 892 members; last event 2022-11-15.
- `comm_machine-learning-milan.html` → https://www.meetup.com/machine-learning-milan/ → 3,355 members; last event 2023-02-16.
- `comm_algorand-milano-blockchain-meetup.html` → https://www.meetup.com/algorand-milano-blockchain-meetup/ → 104 members; one event 2019-01-21 at Mikamai.

**Community discovery captures (candidates that did not become records)**
- `dir_meetup_ai_it.html` → https://www.meetup.com/topics/ai/it/ → Milan AI directory: Big Data & AI Milano 892, Milano Chatbots Meetup 2,337, WiMLDS, Machine Learning Milan.
- `dir_ethereum-blockchain.html`, `dir_blockchain-technology.html`, `dir_web3-0.html` → Meetup topic directories for Italy → only Algorand Milano and Crypto Milan surfaced for Milan.
- `comm_aimeetup.html` → https://www.aimeetup.it/ → AI Meetup Italia national home; no Milan event date in the served HTML.
- `comm_aperitech.html` → https://community.codemotion.com/codemotion-italy/meetups → Codemotion Milano events; no AperiTech Milano date captured.
- 404 probes kept for completeness: `comm_gdg.html`, `comm_gdg-milano-community.html`, `comm_google-developer-group-milano.html`, `comm_blockchain.html`, `comm_milano-blockchain.html`, `comm_milanojs.html`, `comm_milan-startup.html`, `comm_bitcoin-milano.html`, `comm_startup-grind-milano.html`, `comm_milan-startup.html` → "Group not found" pages (wrong slugs, not evidence).

## Calendar records — 7 rows in `calendar_conflicts.json`

- `cal_aifestival2027.html` → https://www.aifestival.it/ → "11 e 12 Febbraio 2027 | Milano - Superstudio Maxi - IV Edizione".
- `cal_mbw2027.html` → https://milanoblockchainweek.com/ → "20–22 MAY 2027 · MUSEO DELLA SCIENZA E DELLA TECNOLOGIA", "Via San Vittore 21 · 20123 Milano", "By the team behind ETHMilan".
- `cal_aiweek2027.html` → https://www.aiweek.it/ → "May 25-26, 2027 | Milan, Italy" and "MAY 25-26, 2027 | MILAN FIERA RHO", 700+ speakers, 17 stages.
- `cal_marathon.html` → https://www.milanomarathon.it/ → "Milano Marathon 2027 - 4 aprile 2027", 40,000 participants.
- `cal_salone.html` → https://www.salonemilano.it/en/ → "13-18 April 2027, Fiera Milano, Rho".
- `cal_cameramoda.html` → https://www.cameramoda.it/it/ → 2027 calendar: men's 15-19 January, women's 23 February-1 March and 21-27 September.
- `cal_smau.html`, `cal_smau_home.html` → https://www.smau.it/milano/ and https://www.smau.it/ → the Milan page still reads "SMAU Milano 2026 | 3-4 Novembre", while the home page's international calendar prints "SMAU Milano 3-4 Novembre 2027". **Not a calendar row**: the organiser page and the Regione Lombardia 2027 fair calendar disagree (the regional list gives 02/11/2027-03/11/2027), and the schema has no relevance value for a general innovation fair. Recorded as a declared gap in `evidence_summary.md`.
- `regione_fiere_internazionali_2027.pdf` → https://www.regione.lombardia.it/content/dam/rl/canali-tematici-servizi/11-attivita-produttive-imprese/02-fiere/sch-il-calendario-2026-delle-manifestazioni-fieristiche-in-lombardia/allegati-fiere-2027/Dec-n-12526-All-A-Fiere-internazionali-2027-1-agg-.pdf → Regione Lombardia "Allegato A — Fiere internazionali 2027" (decreto n. 12526 of 25 September 2026): row 42 lists the AI WEEK at Rho 18/05/2027-19/05/2027 and row 70 lists "SMAU - INNOVAZIONE E STARTUP" at Milano 02/11/2027-03/11/2027 — the source of both date conflicts and the reason neither regional date is adopted over the organiser date.
- `cal_mdw.html` → https://milanodigitalweek.com/ → no 2027 date published; not a row.
- `cal_ethmilan.html` → https://www.ethmilan.xyz/ → "We are coming back in 2027" with a waitlist and no date; not a row.

## Coordinates — `geo/` (17 cited responses, 18 files, 18 summary entries)

Each venue's latitude/longitude comes from a saved Nominatim (`nominatim.openstreetmap.org/search`) response in `geo/<key>.json`, and each record's `evidence.geo` URL is the exact query string used. `geo/summary.json` lists query, lat/lon, OSM object and display name for every response saved — all 18, including `villa_simonetta_stilicone` and the uncited `fabbrica_procaccini` probe. The directory holds 18 responses: the 17 that back venue records, plus `fabbrica_procaccini.json`, the query run for the Fabbrica del Vapore record that was dropped when its spaces page returned HTTP 503 — kept so the failed lead is auditable, cited by nothing.

Keys: `fast_morandi` (also Aula Morandi and Aula Maggiore), `diadema_bolama`, `tertulliano`, `campo_casoretto`, `genius_porlezza`, `stella_russolo`, `factory_bergognone` (Arena and Joule), `zumbini6`, `avanzi_ampere`, `ics_ortles`, `palazzo_affari_lombroso`, `corvetto_lucania`, `filodrammatici_ferrari`, `lattuada_vigentina`, `villa_simonetta_stilicone`, `impacthub_aosta`, `ecoteatro_fezzan`.

Precision tiers, as the responses came back: house/building node for `impacthub_aosta` (matched as an office, "Impact Hub, 4, Via Aosta") and `villa_simonetta_stilicone` (addresstype `place`, type `house`, "36, Via Stilicone"); street node (addresstype `place`) for the remaining fifteen. Two of those (`campo_casoretto`, `stella_russolo`, `ics_ortles`, `palazzo_affari_lombroso`, `corvetto_lucania`) are nearest-street results rather than house numbers; the coordinate is within the block, not on the building.

The 17 exact query URLs cited in `evidence.geo`:

- Piazzale Rodolfo Morandi 2, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Piazzale%20Rodolfo%20Morandi%202%2C%20Milano`
- Via Bolama 11, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Via%20Bolama%2011%2C%20Milano`
- Via Tertulliano 70, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Via%20Tertulliano%2070%2C%20Milano`
- Via Casoretto 41, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Via%20Casoretto%2041%2C%20Milano`
- Via Porlezza 4, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Via%20Porlezza%204%2C%20Milano`
- Via Luigi Russolo 9, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Via%20Luigi%20Russolo%209%2C%20Milano`
- Via Bergognone 34, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Via%20Bergognone%2034%2C%20Milano`
- Via Bonaventura Zumbini 6, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Via%20Bonaventura%20Zumbini%206%2C%20Milano`
- Via Ampere 61, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Via%20Ampere%2061%2C%20Milano`
- Viale Ortles 46, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Viale%20Ortles%2046%2C%20Milano`
- Via Cesare Lombroso 54, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Via%20Cesare%20Lombroso%2054%2C%20Milano`
- Viale Lucania 18, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Viale%20Lucania%2018%2C%20Milano`
- Piazza Paolo Ferrari 6, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Piazza%20Paolo%20Ferrari%206%2C%20Milano`
- Corso di Porta Vigentina 15, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Corso%20di%20Porta%20Vigentina%2015%2C%20Milano`
- Via Aosta 4, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Via%20Aosta%204%2C%20Milano`
- Via Stilicone 36, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Via%20Stilicone%2036%2C%20Milano`
- Via Fezzan 11, Milano → `https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&q=Via%20Fezzan%2011%2C%20Milano`

## Blocked / dead hosts

- `blocked/talentgarden_pages_404.txt` → Talent Garden Milan event-space pages, all 404.
- `blocked/copernico_parked.txt` → copernico.it serves a parking page.
- `blocked/tagvenue_no_italy.txt` → Tagvenue has no Italy inventory.
- `blocked/fabbrica_del_vapore_503.txt` (+ the stored 503 body) → Comune page in maintenance.
- `blocked/polihub_timeout.txt`, `blocked/levillagebyca_timeout.txt`, `blocked/teatropime_timeout.txt` → connection timeouts.

## Photos

Photo evidence lives in `../photos.raw.json`, not in this directory: `venues[].photos[]` carries the operator image URL, its source page, `alt`, `view_kind` and a HEAD verification record (status, content type, bytes, date), and `venues[].withheld[]` records every image rejected with its reason (logo, shared area, another room, non-200). The images are hotlinked and were never downloaded. Only Diadema Academy has three verified images of its own room, so it is the only strip-ready record; the endpoints were re-checked on 2026-12-01 and are listed in that file, not duplicated here.
