# Capture index — Stockholm 2027 deep research run (accessed 2026-12-01)

Every page cited in `venues.raw.json`, `calendar_conflicts.json` and `communities.raw.json` is saved here, plus the FX source, the Nominatim responses behind each coordinate, and the record of hosts that refused, timed out or no longer exist. Fetches used `curl` with a browser user agent and Swedish `Accept-Language`, and headless Chromium (`chrome-headless-shell --dump-dom`) for JavaScript pages. Files under `blocked/` are **not** evidence for any record.

## FX basis

- `fx_ecb_2026-12-01.xml` → https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml → HTTP 200, 1,547 bytes → ECB reference rates dated 2026-11-30: EUR 1 = USD 1.0894, EUR 1 = SEK 11.2320 (SEK 1 = USD 0.096990). See `fx_evidence_2026-12-01.md`.

## Coordinates

- `geo/` holds 18 Nominatim response bodies (one per venue address, plus three lookups the store build added) and `geo/summary.json` with the query, the URL, the hit count and the returned label for each. 16 lookups returned a hit; `Ulfsundavägen 1, Bromma` returned none, so Ulfsunda Slott carries the named node instead, and Westmanska Palatset's captured page prints no street number, so the build geocoded the named church blocks at area tier.

## Build-supplied captures (store build, 2026-12-01 14:54–14:57)

These six files were written while the city store was built, after the ledger was last written at 14:42. They back three local-requirement claims and the two coordinate-recovery pins; no venue, community or calendar record cites them as page evidence.

- `claim_spraklag.html` → https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/spraklag-2009600_sfs-2009-600/ → the 4 § main-language sentence behind the store's `language` local requirement.
- `claim_alkohollag.html` → https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/alkohollag-20101622_sfs-2010-1622/ → 8 kap. 1, 1 a and 2 §§ behind the `alcohol` local requirement (event-licence route only).
- `claim_livsmedelsverket.html` → https://www.livsmedelsverket.se/foretagande-regler-kontroll/starta-foretag/registrera-foretag/ → the municipal registration sentence and continuity exception behind the `food` local requirement.
- `geo/ulfsunda_street.json` and `geo/ulfsunda_street2.json` → Nominatim lookups for the printed Ulfsunda address; the street address returned no hit, so `build/coordinate-recovery.json` keeps the node named "Ulfsunda Slott" at building tier.
- `geo/westmanska_area.json` → Nominatim lookup for the Adolf Fredrik church blocks the page names; the pin is the named area at area tier, not the palace itself.

## Closure-evidence captures (Wenner-Gren Center, 2026-12-01 15:36)

Two Fabege pages were saved for the one closed record that cites an operator page. Each prints a different sentence, so each is cited for what it actually says; both resolve from `www.fabege.se`.

- `fabege_wenner_gren_center.html` → https://www.fabege.se/fastigheter/wenner-gren-center → HTTP 200, 177,071 bytes → prints the renovation sentence quoted in the store's `lifecycle` claim: 'Under våren 2025 inledde vi en omfattande renovering av fastigheten, som beräknas vara klar under andra kvartalet 2027.' This is the page cited for the closure/Q2 2027 wording (gap 14). It does **not** print the reopening sentence.
- `fabege_wgc.html` → https://www.fabege.se/wgc → HTTP 200, 190,202 bytes → prints '1962 var Wenner-Gren Center Sveriges högsta byggnad. 2027 öppnar vi återigen portarna efter en omfattande renovering av huset.' and the 180-seat auditorium line. It does **not** print 'andra kvartalet'. Cited as the venue page for the reopening and auditorium facts.

## Pages captured (grouped by the role they play)

- `sis_konferens` → https://www.sis.se/sis-konferens/
- `sis_priser` → https://www.sis.se/sis-konferens/priser/
- `sjofart_skeppsbro` → https://sjofartshuset.se/en/spaces/skeppsbrorummet
- `sjofart_spaces` → https://sjofartshuset.se/en/spaces
- `sns_lokaler` → https://www.sns.se/hyr-sns-konferenslokaler
- `abf_lokaler` → https://abfstockholm.se/lokaler/
- `abf_moten` → https://abfstockholm.se/moten-konferens/
- `cecil_ivar` → https://cecilcoworking.se/konferens-och-moten/stockholm/ivar/
- `cecil_konferens` → https://cecilcoworking.se/konferens-och-moten/stockholm/
- `westmanska` → https://westmanska.se/konferens/
- `epicenter_event` → https://www.weareepicenter.com/sv/event/technium
- `epicenter_events` → https://www.weareepicenter.com/sv/event
- `convendum_konferens` → https://convendum.se/sv/konferens/
- `su_konferens` → https://www.su.se/om-universitetet/om-vara-campus/boka-konferens-och-moten
- `kth_boka` → https://intra.kth.se/en/administration/kommunikation/konferens-evenemang/lokaler-och-logistik/boka-lokal-pa-kth-1.1269551
- `fargfabriken_lokal` → https://fargfabriken.se/sv/lokal/
- `fargfabriken_evenemang` → https://fargfabrikenevenemang.se/lokaler/
- `kulturhuset_lokaler` → https://www.kulturhusetstadsteatern.se/hyra-lokal
- `nalen_hyra` → https://nalen.com/hyra-lokal/
- `sodra_teatern_hyra` → https://sodrateatern.com/sv/hyra-lokal/
- `orionteatern_hyra` → https://orionteatern.se/hyra-lokal/
- `fotografiska_event` → https://www.fotografiska.com/sto/events/venue-hire/
- `nobel_event` → https://nobelprizemuseum.se/en/event/
- `arkdes_hyra` → https://arkdes.se/hyra-lokal/
- `dieselverkstaden` → https://dieselverkstaden.se/hyra-lokal/
- `nootska` → https://vandernootska.se/
- `kung_carl` → https://venuu.se/lokaler/kung-carl-kungsgatan
- `nordic_light_coron` → https://venuu.se/lokaler/nordic-light-hotel-coron
- `munchenbryggeriet` → https://munchenbryggeriet.se/lokaler/
- `impacthub_sthlm` → https://impacthubstockholm.com/en
- `sup46` → https://sup46.com/
- `7a_aulan` → https://7a.se/en/venues/aulan
- `7a_venues` → https://7a.se/en/venues
- `7a_contact` → https://7a.se/en/contact
- `epicenter_list` → https://www.weareepicenter.com/sv/event
- `su_venues_aula` → https://su.se/english/about-the-university/about-our-campus/book-conferences-and-meetings/venues-in-aula-magna
- `su_albano` → https://su.se/om-universitetet/om-vara-campus/boka-konferens-och-moten/campus-albano
- `nalen_konferens` → https://nalen.com/sv/konferens-moten
- `nalen_rum` → https://nalen.com/sv/lokaler/konferensrum
- `sjofart_stromsa` → https://sjofartshuset.se/en/spaces/stromsalongen
- `sjofart_contact` → https://sjofartshuset.se/en/contact
- `sis_contact` → https://www.sis.se/om-sis/kontakta-oss/
- `snsp_contact` → https://www.sns.se/kontakt
- `cecil_contact` → https://cecilcoworking.se/kontakt/
- `westmanska_lokaler` → https://westmanska.se/konferens/lokaler/
- `unitedspaces_event` → https://unitedspaces.com/sv/eventlokaler
- `convendum_event` → https://convendum.se/en/event/stockholm/
- `impacthub_build` → https://impacthubstockholm.com/en/build-with-us
- `diesel_taxor` → https://www.nacka.se/valfard-samhallsservice/kulturhusetdieselverkstaden/boka-scen-och-lokal/nacka-aula-och-nacka-konferenscenter/nacka-konferenscenter/
- `nootska_lokaler` → https://vandernootska.se/lokaler/
- `kulturhuset_hyra` → https://www.kulturhusetstadsteatern.se/sv/hyra-lokal
- `fotografiska_venue` → https://www.fotografiska.com/sto/venue-hire/
- `nobel_venue` → https://nobelprizemuseum.se/en/rent-the-museum/
- `munchen_lokaler` → https://munchenbryggeriet.se/
- `stallmastaregarden` → https://stallmastaregarden.se/konferens/
- `studio_biblom` → https://venuu.se/lokaler/studio-biblom-hjelte
- `t5_vardagsrum` → https://venuu.se/lokaler/t5-vardagsrummet
- `kth_f2` → https://www.kth.se/places/room/f2-1.860
- `sis_bruhn` → https://www.sis.se/sis-konferens/vara-konferensrum/bruhn-50-personer/
- `sns_hitta` → https://www.sns.se/om-sns/kontakt/
- `sjofart_hitta` → https://sjofartshuset.se/hitta-hit
- `abf_palme` → https://abfstockholm.se/lokaler/palmesalen/
- `abf_sandler` → https://abfstockholm.se/lokaler/sandlersalen/
- `abf_kontakt` → https://abfstockholm.se/kontakt/
- `fargfabriken_kontakt` → https://fargfabrikenevenemang.se/kontakt/
- `cecil_hitta` → https://cecilcoworking.se/hitta-hit/
- `7a_posthuset` → https://7a.se/en/venues/posthuset
- `united_stockholm` → https://unitedspaces.com/sv/location/stockholm
- `convendum_biblio` → https://convendum.se/sv/konferens/biblioteksgatan-29/
- `epicenter_hitta` → https://www.weareepicenter.com/sv/contact
- `impacthub_space` → https://impacthubstockholm.com/en/our-space
- `nordiclight_konferens` → https://www.nordiclighthotel.se/konferens
- `su_albano2` → https://su.se/om-universitetet/om-vara-campus/boka-konferens-och-moten/campus-albano-1.508996
- `diesel_hitta` → https://www.nacka.se/valfard-samhallsservice/kulturhusetdieselverkstaden/hitta-hit/
- `venuu_platform` → https://venuu.se/konferenslokal-stockholm
- `tagvenue_stockholm` → https://www.tagvenue.com/uk/conference-rooms/stockholm
- `cecil_home` → https://cecilcoworking.se/
- `7a_home` → https://7a.se/en
- `sjofart_findus` → https://sjofartshuset.se/en/find-us
- `sns_about` → https://www.sns.se/om-sns/
- `epicenter_contact` → https://www.weareepicenter.com/sv/kontakt
- `impacthub_home` → https://impacthubstockholm.com/en/
- `fargfabriken_home` → https://fargfabrikenevenemang.se/
- `diesel_start` → https://www.nacka.se/valfard-samhallsservice/kulturhusetdieselverkstaden/
- `nordiclight_home` → https://www.nordiclighthotel.se/
- `ulfsunda` → https://ulfsundaslott.se/konferens/
- `stallmastaren` → https://stallmastaregarden.se/konferens/
- `atsix` → https://www.hotelatsix.com/meetings-events/
- `generator` → https://staygenerator.com/hotels/stockholm/events
- `downtowncamper` → https://www.scandichotels.se/hotell/sverige/stockholm/scandic-downtown-camper/moteslokaler
- `comm_stockholmai` → https://www.stockholm.ai/
- `comm_pydata` → https://www.meetup.com/pydata-stockholm/
- `comm_datascience` → https://www.meetup.com/stockholm-data-science/
- `comm_ml` → https://www.meetup.com/machine-learning-stockholm/
- `comm_aitinkerers` → https://www.meetup.com/ai-tinkerers-stockholm/
- `comm_web3` → https://www.meetup.com/web3-stockholm/
- `comm_blockchain` → https://www.meetup.com/stockholm-blockchain/
- `comm_crypto` → https://www.meetup.com/crypto-stockholm/
- `comm_startup` → https://www.meetup.com/stockholm-startup/
- `comm_aisweden` → https://www.ai.se/en
- `comm_norrsken` → https://norrsken.org/
- `comm_sting` → https://www.sting.co/
- `comm_luma_sthlm` → https://lu.ma/stockholm
- `comm_aimldev` → https://www.meetup.com/stockholm-ai-ml-data-developers-group/
- `comm_aicv` → https://www.meetup.com/stockholm-ai-machine-learning-and-computer-vision-meetup/
- `comm_dataaieng` → https://www.meetup.com/stockholm-data-and-ai-engineering-community/
- `comm_knockdata` → https://www.meetup.com/knock-data-stockholm/
- `comm_bitcoin` → https://www.meetup.com/swedish-bitcoin-meetups/
- `comm_blockchain2` → https://www.meetup.com/Stockholm-Blockchain-Meetup/
- `comm_cryptomeetup` → https://www.meetup.com/stockholm-cryptocurrency-meetup/
- `comm_ailabslive` → https://www.meetup.com/ai-labs-live/
- `comm_aitraining` → https://www.meetup.com/stockholm-ai-training/
- `comm_blockchain3` → https://www.meetup.com/it-IT/Stockholm-Blockchain-Meetup/
- `comm_sthlmai_community` → https://www.stockholm.ai/community
- `comm_sthlmai_member` → https://www.stockholm.ai/become-a-member
- `comm_aisweden_contact` → https://www.ai.se/en/about-ai-sweden
- `comm_norrsken_sthlm` → https://norrsken.org/stockholm
- `comm_sting_about` → https://www.sting.co/about
- `cal_techarena` → https://techarena.se/
- `cal_strawberry_tech` → https://strawberryarena.se/evenemang/annat/techarena-2027/
- `cal_hyperight` → https://hyperight.com/data-innovation-summit/
- `cal_sfw` → https://stockholmfintechweek.com/
- `cal_sfw_contact` → https://stockholmfintechweek.com/contact-us/
- `cal_marathon` → https://www.stockholmmarathon.se/
- `cal_pride` → https://stockholmpride.org/
- `cal_furniture` → https://www.stockholmfurniturefair.se/
- `cal_designweek` → https://stockholmdesignweek.com/
- `cal_nobel` → https://www.nobelprize.org/
- `fx_ecb_2026-12-01.xml` → https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml
- `7a_contact.html` (kontakt page with address; also serves https://7a.se/kontakt) → https://7a.se/en/contact
- `dom_cecil / dom_sjofart / dom_sns / dom_epi (headless-Chromium DOM dumps)` → same URLs as cecil_ivar / sjofart_skeppsbro / sns_lokaler / epicenter_event
- `comm_fixathon (Norrsken Stockholm Fixathon 2026)` → https://events.norrsken.org/stockholm-fixathon-2026
- `epi_home_sv (Epicenter address)` → https://www.weareepicenter.com/sv
- `cal_dis (Data Innovation Summit dates)` → https://datainnovationsummit.com/

## Refused, empty or dead (see `blocked/`)

These keys appeared in an earlier draft of the "Pages captured" list above but have **no file**. None is cited by a venue, community or calendar record.

- `scala_hyra` (scalateatern.nu/hyra-lokal/) — no capture retained; the fetch produced no usable body and no record cites it. Treat as a failed fetch, not evidence.
- `skogshem` (skogshemwijk.se/konferens/) — host connection failure or 404 on the captured path (venue discovery log); no file and no record.
- `ersta`, `ersta2`, `ersta_konferens` (erstakonferens.se) — host did not answer (curl exit 000); recorded in `blocked/ersta_unreachable.txt`; no record.
- `city_conf`, `city_conference` (cityconferencecentre.se) — host did not answer; recorded in `blocked/city_conference_centre_unreachable.txt`; no record.
- `kungcarl_home`, `kungcarl2`, `kungcarl_konferens` (hotelkungcarl.se) — host did not answer; recorded in `blocked/hotel_kung_carl_unreachable.txt`; no record.
- `cal_kulturfestival` (kulturfestivalen.stockholm/) — listed for the calendar sweep but never saved; no 2027 date was taken from it and no calendar row cites it.

- Tagvenue Stockholm conference-rooms URL: HTTP 404 — no Stockholm inventory at that path; the platform lane is closed.
- Kulturhuset Stadsteatern hire page: HTTP 403 to curl; headless Chromium rendered the page without capacities or prices.
- Nalen hire URL: HTTP 404; the live room pages cap at 30 theatre, so Nalen was rejected on capacity.
- Ersta konferens, Hotel Kung Carl, City Conference Centre: no response from the host at 2026-12-01.
- Several operator sub-pages 404'd during the run (SIS per-room pages except Svartz, Sjöfartshuset `/spaces` index, SNS contact, Epicenter contact, SU Albano page, 7A Posthuset venue page, venuu Studio Biblom/T5) — each is recorded in the discovery log rather than here.
