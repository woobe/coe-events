# Capture index — Rome 2027 deep research run (accessed 2026-12-01)

Every page cited in `venues.raw.json`, `calendar_conflicts.json`, `communities.raw.json`, `reviewed-inputs.json` and `photos.raw.json` is saved here, plus the FX source, the Photon geocoder responses behind each coordinate, and the pages that were read but did not become records.
Files are UTF-8 HTML unless noted; `*.pdf` are the original PDFs and `*.pdf.txt` their text extractions. Fetches used a browser user agent with Italian `Accept-Language`.

## FX basis

- `fx_ecb_2026-12-01.xml` → https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml → HTTP 200, 1,547 bytes → ECB reference rates dated 2026-12-01: EUR 1 = USD 1.0907. See `../fx_evidence_2026-12-01.md`.

## Coordinates

`geo/` holds one Photon (Komoot) response per query plus `geo/summary.json` with the query, matched label, street, house number and coordinates. 17 addresses were queried; 16 are used by the 26 venue records (the Sina Bernini Bristol query was dropped with the hotel room).

## Captured files (top level)

- `acquarioromano_eventi` → https://www.acquarioromano.it/eventi-acquario/
- `auditorium_sale` → https://www.auditorium.com/it/sale-spazi-auditorium/
- `casadelcinema_evento` → https://casadelcinema.it/organizza-evento
- `casadelcinema_struttura` → https://casadelcinema.it/it/struttura
- `codemotion_urbe` → https://community.codemotion.com/urbe.eth
- `copernico_eur` → https://www.coperni.co/it/services/roma/copernico-eur
- `copernico_home_roma` → https://www.coperni.co/it/locations/roma
- `copernico_ludovisi` → https://www.coperni.co/index.php/it/services/roma/clubhouse-barberini/sala-ludovisi
- `copernico_roma` → https://www.coperni.co/it/services/roma
- `diadema_contatti_roma` → https://affitto-sala.com/contatti/contatti-sede-roma/
- `diadema_home` → https://affitto-sala.com/
- `diadema_listino2026.pdf` → https://affitto-sala.com/wp-content/uploads/2026/10/Diadema-Roma-Listino-Affitto-Aule-2026-FINALE.pdf
- `diadema_listino2026.pdf.txt` → (URL not recorded in a fetch list; page content identifies the source)
- `diadema_roma_sede` → https://diadema.academy/academy/sedi-diadema-academy/roma/
- `direur_barberini` → https://direur.it/centro-uffici/sala-barberini/
- `esposizioni_auditorium` → https://www.esposizioni.eu/informazioni-tecniche/auditorium
- `esposizioni_aziende` → https://www.palazzoesposizioniroma.it/pagine/servizi-per-le-aziende
- `fieraroma` → https://www.fieraroma.it/
- `frentani_etruschi` → https://www.congressifrentani.it/portal/sale/sala-etruschi/
- `frentani_latini` → https://www.congressifrentani.it/portal/sale/sala-latini/
- `frentani_marsi` → https://www.congressifrentani.it/portal/sale/sala-marsi/
- `frentani_sabelli` → https://www.congressifrentani.it/portal/sale/sala-sabelli/
- `frentani_sale` → https://www.congressifrentani.it/portal/sale/
- `frentani_taurini` → https://www.congressifrentani.it/portal/sale/sala-taurini/
- `fx_ecb_2026-12-01.xml` → https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml
- `gdg_community_roma` → https://gdg.community.dev/gdg-roma/
- `impacthub_roma` → https://rome.impacthub.net/affitto-spazi-roma/
- `luma_urbe` → https://luma.com/user/urbe
- `luma_w3pn` → https://luma.com/kpcrvvlm
- `lventure` → https://www.lventuregroup.com/
- `makerfaire_eu` → https://makerfairerome.eu/
- `makerfaire_retry` → https://www.makerfairerome.eu/en/
- `makerfairerome` → https://www.makerfairerome.eu/
- `maratona_faq` → https://www.runromethemarathon.com/home-2025/faq-maratona/
- `maratona_roma` → https://www.runromethemarathon.com/
- `maxxi_eventi` → https://www.maxxi.art/en/organizza-il-tuo-evento
- `meetup_blockchainroma` → https://www.meetup.com/blockchain-roma/
- `meetup_mindstone` → https://www.meetup.com/mindstone-rome-ai-meetup/
- `meetup_mlds` → https://www.meetup.com/machine-learning-data-science-meetup/
- `meetup_opensearch_rome` → https://www.meetup.com/opensearch-project-rome/
- `meetup_pydata_capitale` → https://www.meetup.com/pydata-roma-capitale/
- `meetup_pydata_rome` → https://www.meetup.com/pydata-rome/
- `meetup_roma_ai_club` → https://www.meetup.com/roma-ai-group/
- `meetup_romeai` → https://www.meetup.com/rome-ai-machine-learning-and-computer-vision-meetup/
- `normattiva_482` → https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1999;482
- `normattiva_tufo86` → https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1931;773~art86
- `panisperna_home` → https://www.cgroma.it/
- `panisperna_monti` → https://www.cgroma.it/sala/opzione-monti/
- `panisperna_passarini` → https://www.cgroma.it/sala/opzione-passarini/
- `panisperna_piano` → https://www.cgroma.it/sala/esclusiva-piano-nobile/
- `panisperna_sale` → https://www.cgroma.it/le-sale/
- `romacapitale_scia_temporanea` → https://www.comune.roma.it/web/it/scheda-servizi.page?contentId=INF44858&pagina=3
- `romacinemafest_news` → https://www.romacinemafest.it/
- `romacinemafest_retry` → https://www.romacinemafest.it/it/
- `romaeventi_bernini` → https://www.roma-eventi.com/ita/piazza-di-spagna/sala-conferenze-roma-centro.html
- `romaeventi_home` → https://www.roma-eventi.com/
- `romajs` → https://romajs.org/
- `romefutureweek` → https://romefutureweek.it/
- `salemeetingroma_prezzi` → https://www.salemeetingroma.it/prezzi/
- `santarita_servizio` → https://www.comune.roma.it/web/it/scheda-servizi.page?contentId=INF1169270
- `sapienza_regolamento` → https://www.uniroma1.it/it/documento/regolamento-lutilizzo-temporaneo-eo-occasionale-dei-locali-e-degli-spazi-interni-ed
- `sapienza_salaria113` → https://spsc.web.uniroma1.it/it/centro-congressi
- `sapienza_tariffario.pdf` → https://www.uniroma1.it/sites/default/files/field_file_allegati/allegato_a_-_tariffario.pdf
- `selloni_sala` → https://www.selloni.it/affitto-sala-corsi-conferenze-roma.html
- `sinabernini_david` → https://www.sinahotels.com/it/h/sina-bernini-bristol-roma/meeting-e-eventi/sala-david.html
- `socialhub_roma` → https://www.thesocialhub.co/it/roma/riunioni-ed-eventi/
- `socialhub_roma2` → https://www.thesocialhub.co/it/roma/riunioni-ed-eventi/
- `socialhub_roma_dom` → https://www.thesocialhub.co/it/roma/riunioni-ed-eventi/ (headless render attempt, 0 bytes)
- `startupgrind_rome` → https://startupgrind.com/rome
- `talentgarden_roma` → https://talentgarden.com/it/spazi-eventi/roma
- `talentgarden_roma2` → https://talentgarden.com/it/spazi-eventi/roma
- `talentgarden_roma_dom` → https://talentgarden.com/it/spazi-eventi/roma (headless render attempt, 0 bytes)
- `tennis_retry` → https://www.internazionalibnlditalia.com/en/
- `tennis_roma` → https://www.internazionalibnlditalia.com/
- `termini22_prezzi` → https://www.termini22.it/prezzi/
- `unicatt_europa` → https://roma.unicatt.it/m/elenco-centro-congressi-europa
- `wegil_auditorium` → https://wegil.it/gli-spazi/scheda-info-wegil-2026_auditorium/
- `wegil_home` → https://wegil.it/
- `wegil_sala_conf` → https://wegil.it/gli-spazi/scheda-info-wegil-2026_sala-conferenze-2/
- `wegil_spazi` → https://wegil.it/gli-spazi/

## Geocoder responses (`geo/`)

- `geo/acquario_fanti.json`
- `geo/casa_cinema_mastroianni.json`
- `geo/copernico_sanbasilio.json`
- `geo/diadema_pan18.json`
- `geo/direur_poggio.json`
- `geo/esposizioni_nazionale.json`
- `geo/frentani_4.json`
- `geo/impacthub_palermo.json`
- `geo/maxxi_guido_reni.json`
- `geo/panisperna_207.json`
- `geo/romaeventi_alibert.json`
- `geo/santa_rita_montanara.json`
- `geo/sapienza_aldomoro.json`
- `geo/sapienza_salaria.json`
- `geo/sina_barberini.json`
- `geo/summary.json`
- `geo/unicatt_vito.json`
- `geo/wegil_ascianghi.json`

## Pages read but not used as a record source

- `talentgarden_roma2`, `socialhub_roma2`, `talentgarden_roma_dom`, `socialhub_roma_dom` → Talent Garden Roma and The Social Hub Roma render their room inventories through JavaScript; both curl captures and headless renders returned no room-level capacity or price, so neither became a record. They are declared gaps.
- `makerfairerome`, `makerfaire_retry`, `makerfaire_eu` → HTTP 403; `romacinemafest_news`, `romacinemafest_retry` → HTTP 502. No 2027 date could be read from these organisers.
- `tennis_roma`, `tennis_retry` → a 4.7 KB shell with no 2027 dates printed.
- `sapienza_regolamento`, `sapienza_tariffario.pdf` → read for the SAP tariff; the Aula Multimediale record cites the PDF.
- `cgroma` brochure and the Panisperna room pages → read for the three option records.
