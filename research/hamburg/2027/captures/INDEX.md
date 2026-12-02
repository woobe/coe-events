# Capture index — Hamburg 2027

Access date for every source: **2026-12-02**. Each `.html` file is the response body saved at access; the matching `.txt` is a local text extraction of the same bytes (tags stripped, entities decoded). PDF price lists were saved as `.pdf` and text-extracted with pymupdf. Geo responses are in `geo/`; the FX response is `fx_ecb.xml`.

Failed lanes keep their response body (or their empty response) as the failed-attempt record: HTTP 404 on several guessed paths, DNS or connection failures on Gastwerk, Ameron, Kulturhaus Eppendorf and the Altonaer Museum's own domain, a parked domain at frappant.de, and Meetup 'Group not found' pages for six guessed slugs. Search-result snippets are never treated as captures.

## event source

- `aitinkerers.html` / `aitinkerers.txt` — https://aitinkerers.org/all_cities
- `luma_hamburg.html` / `luma_hamburg.txt` — https://luma.com/decentralized_ai_events?period=past&city=Hamburg
- `luma_past.html` / `luma_past.txt` — https://luma.com/decentralized_ai_events?period=past
- `luma_past_api.json` — https://api.lu.ma/calendar/get-items?calendar_api_id=cal-b4drxDZ37YjGzx1&period=past&pagination_limit=50
- `mira_ai.html` / `mira_ai.txt` — https://miragather.com/ai
- `mira_main.html` / `mira_main.txt` — https://miragather.com/
- `mira_side.html` / `mira_side.txt` — https://miragather.com/?tab=side

## community

- `aihub_comm.html` / `aihub_comm.txt` — https://www.aistartuphub.com/en/community/
- `hamburg_aitinkerers.html` / `hamburg_aitinkerers.txt` — https://hamburg.aitinkerers.org/
- `hh_startups.html` / `hh_startups.txt` — https://hamburg-startups.net/
- `hhs_ueber.html` / `hhs_ueber.txt` — https://www.hamburg-startups.net/ueber-uns/
- `m_bitcoin.html` / `m_bitcoin.txt` — https://www.meetup.com/bitcoin-stammtisch-das-original/
- `m_cloud.html` / `m_cloud.txt` — https://www.meetup.com/ai-and-intelligent-cloud-hamburg/
- `m_cryptowalk.html` / `m_cryptowalk.txt` — https://www.meetup.com/cryptowalk-hamburg/
- `m_ds2.html` / `m_ds2.txt` — https://www.meetup.com/hamburg-data-science-meetup/
- `m_founder101.html` / `m_founder101.txt` — https://www.meetup.com/hamburg-startup-founder-101/
- `m_globalai.html` / `m_globalai.txt` — https://www.meetup.com/global-ai-community-hamburg/
- `m_meetupai.html` / `m_meetupai.txt` — https://www.meetup.com/meetupai-hamburg/
- `m_mindstone.html` / `m_mindstone.txt` — https://www.meetup.com/mindstone-hamburg-ai-meetups/
- `m_pydata.html` / `m_pydata.txt` — https://www.meetup.com/pydata-hamburg/
- `nextmedia.html` / `nextmedia.txt` — https://www.nextmedia-hamburg.de/
- `nächstemedia.html` / `nächstemedia.txt` — https://www.nextmedia-hamburg.de/ueber-uns/
- `sg_hamburg.html` / `sg_hamburg.txt` — https://www.startupgrind.com/hamburg/

## venue

- `altonaer_home.html` / `altonaer_home.txt` — https://www.shmh.de/altonaer-museum/
- `altonaer_vermietung.html` / `altonaer_vermietung.txt` — https://www.shmh.de/altonaer-museum/vermietung/
- `dialog_anfahrt.html` / `dialog_anfahrt.txt` — https://dialog-in-hamburg.de/oeffnungszeiten-anfahrt/
- `dialog_kontakt.html` / `dialog_kontakt.txt` — https://dialog-in-hamburg.de/kontakt/
- `dialoghaus.html` / `dialoghaus.txt` — https://dialog-in-hamburg.de/meeting-raeume/
- `elbfaire.html` / `elbfaire.txt` — https://elbfaire.de/eventlocation-hamburg
- `hotel_kontakt.html` / `hotel_kontakt.txt` — https://www.hotel-hafen-hamburg.de/de/kontakt/
- `hotelhafen.html` / `hotelhafen.txt` — https://www.hotel-hafen-hamburg.de/de/tagungen/
- `hsba.html` / `hsba.txt` — https://www.hsba.de/raumvermietung/
- `hwk_preise.html` / `hwk_preise.txt` — https://treffpunkt.hwk-hamburg.de/artikel/raummieten-6931,0,32.html
- `hwk_raeume.html` / `hwk_raeume.txt` — https://treffpunkt.hwk-hamburg.de/artikel/alle-raeume-6931,0,33.html
- `hwk_standort.html` / `hwk_standort.txt` — https://treffpunkt.hwk-hamburg.de/artikel/standort-6931,39,7.html
- `imm_anfahrt.html` / `imm_anfahrt.txt` — https://imm-hamburg.de/anfahrt/
- `imm_event2.html` / `imm_event2.txt` — https://imm-hamburg.de/event/
- `kunst_kontakt.html` / `kunst_kontakt.txt` — https://kunstklinik.hamburg/kontakt/
- `kunstklinik.html` / `kunstklinik.txt` — https://kunstklinik.hamburg/raumvermietung/
- `kunstpdf2.pdf` / `kunstpdf2.txt` — https://kunstklinik.hamburg/wp-content/uploads/raeume-mieten-in-der-kunstklinik.pdf
- `kunstpreise.pdf` / `kunstpreise.txt` — https://kunstklinik.hamburg/wp-content/uploads/Mietpreise-Kunstklinik-1.pdf
- `maritimes.html` / `maritimes.txt` — https://www.imm-hamburg.de/veranstaltungen/
- `mkg_besuch.html` / `mkg_besuch.txt` — https://www.mkg-hamburg.de/besuch
- `mkg_mieten.html` / `mkg_mieten.txt` — https://www.mkg-hamburg.de/mieten
- `sr_hh.html` / `sr_hh.txt` — https://www.seminarraum-in-hamburg.de/tagungsraum-mieten/
- `w3_club.html` / `w3_club.txt` — https://w3-hamburg.de/start/raeume/clubraum/
- `w3_kontakt.html` / `w3_kontakt.txt` — https://w3-hamburg.de/kontakt/
- `w3_saal.html` / `w3_saal.txt` — https://w3-hamburg.de/start/raeume/saal/
- `w3_seminar.html` / `w3_seminar.txt` — https://w3-hamburg.de/start/raeume/seminarraum/
- `w3preise.pdf` / `w3preise.txt` — https://w3-hamburg.de/wp-content/uploads/W3_Raeume_Preisliste_gueltig-ab-Januar-2027.pdf
- `zeise.html` / `zeise.txt` — https://www.zeise.de/
- `zeise_anfahrt.html` / `zeise_anfahrt.txt` — https://www.zeise.de/anfahrt
- `zeise_mieten.html` / `zeise_mieten.txt` — https://www.zeise.de/zeisemieten
- `zinninfo.pdf` / `zinninfo.txt` — https://zinnschmelze.de/wp-content/uploads/2026/08/Informationsblatt-%E2%80%93-Tagungen-fuer-Gewerbekunden.pdf
- `zinnpreise.pdf` / `zinnpreise.txt` — https://zinnschmelze.de/wp-content/uploads/2025/12/Mietpreisliste-Web-ab-01.01.2026.pdf
- `zinnschmelze.html` / `zinnschmelze.txt` — https://zinnschmelze.de/vermietung/

## excluded venue

- `h25.html` / `h25.txt` — https://www.25hours-hotels.com/hotels/hamburg/hafen-city/meetings
- `halle424.html` / `halle424.txt` — https://www.halle424.de/
- `hayloft.html` / `hayloft.txt` — https://hamburger-seminarraum.de/
- `kampnagel.html` / `kampnagel.txt` — https://kampnagel.de/service/vermietung
- `mindspace.html` / `mindspace.txt` — https://www.mindspace.me/hamburg/
- `nochtspeicher.html` / `nochtspeicher.txt` — https://www.nochtspeicher.de/
- `nordevent.html` / `nordevent.txt` — https://www.nordevent.de/de/eventlocations/speicherstadt-loft/
- `uro_eppendorf.html` / `uro_eppendorf.txt` — https://universalrooms.de/seminarraum-eppendorf
- `uro_tagung.html` / `uro_tagung.txt` — https://universalrooms.de/tagungsraum-eppendorf
- `werkstatt3.html` / `werkstatt3.txt` — https://www.werkstatt3.de/

## failed lane

- `ai_hh.html` / `ai_hh.txt` — https://www.ai.hamburg/
- `betahaus.html` / `betahaus.txt` — https://www.betahaus.com/hamburg/event-spaces/
- `betahaus2.html` / `betahaus2.txt` — https://www.betahaus.com/
- `empire.html` / `empire.txt` — https://www.empire-riverside.de/tagen
- `frappant.html` / `frappant.txt` — https://frappant.de/
- `h25_home.html` / `h25_home.txt` — https://www.25hours-hotels.com/hotels/hamburg/hafen-city
- `hhs_kontakt.html` / `hhs_kontakt.txt` — https://www.hamburg-startups.net/kontakt/
- `imm_event.html` / `imm_event.txt` — https://www.imm-hamburg.de/eventlocation/
- `imm_raeume.html` / `imm_raeume.txt` — https://www.imm-hamburg.de/raeume-mieten/
- `m_ai.html` / `m_ai.txt` — https://www.meetup.com/ai-hamburg/
- `m_bc.html` / `m_bc.txt` — https://www.meetup.com/blockchain-hamburg/
- `m_ds.html` / `m_ds.txt` — https://www.meetup.com/hamburg-data-science/
- `m_ml.html` / `m_ml.txt` — https://www.meetup.com/machine-learning-hamburg/
- `m_sg.html` / `m_sg.txt` — https://www.meetup.com/startup-grind-hamburg/
- `m_web3.html` / `m_web3.txt` — https://www.meetup.com/hamburg-web3/
- `mkg.html` / `mkg.txt` — https://www.mkg-hamburg.de/de/besuch/veranstaltungsraeume
- `mkg2.html` / `mkg2.txt` — https://www.mkg-hamburg.de/de/museum/raeume-mieten
- `nextmedia_kontakt.html` / `nextmedia_kontakt.txt` — https://www.nextmedia-hamburg.de/kontakt/
- `zeise_weg.html` / `zeise_weg.txt` — https://www.zeise.de/wegbeschreibung-parken

## event

- `ev_d3con.html` / `ev_d3con.txt` — https://www.d3con.de/
- `ev_isc.html` / `ev_isc.txt` — https://www.isc-hpc.com/
- `ev_ocp.html` / `ev_ocp.txt` — https://www.opencompute.org/events
- `ev_ocp_emea.html` / `ev_ocp_emea.txt` — https://www.opencompute.org/events/ocp-summit/2027-ocp-emea-summit/
- `ev_omr.html` / `ev_omr.txt` — https://omr.com/en/events/festival/
- `ev_pypizza.html` / `ev_pypizza.txt` — https://hamburg.python.pizza/
- `ev_reeper.html` / `ev_reeper.txt` — https://www.reeperbahnfestival.com/

## fx

- `fx_ecb.xml` — https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml

## Geo responses

- `geo/altonaer.json` — Nominatim search response, saved at access
- `geo/dialoghaus.json` — Nominatim search response, saved at access
- `geo/elbfaire.json` — Nominatim search response, saved at access
- `geo/hotelhafen.json` — Nominatim search response, saved at access
- `geo/hsba.json` — Nominatim search response, saved at access
- `geo/hwk.json` — Nominatim search response, saved at access
- `geo/kunstklinik.json` — Nominatim search response, saved at access
- `geo/maritimes.json` — Nominatim search response, saved at access
- `geo/mkg.json` — Nominatim search response, saved at access
- `geo/sih.json` — Nominatim search response, saved at access
- `geo/w3.json` — Nominatim search response, saved at access
- `geo/zeise.json` — Nominatim search response, saved at access
- `geo/zinnschmelze.json` — Nominatim search response, saved at access
