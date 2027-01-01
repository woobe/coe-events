# Tallinn venue discovery log (2026-12-14)

Method: web_search + direct site captures via urllib (User-Agent tagged). Aggregator
discovery sources (captures kept under `captures/discovery/`): venuu.com Tallinn
(conference/meeting/event-venue listings), venueplace.com (meeting-rooms + conference
venues), spacesworks.com + regus.com (Incapsula/JS shells — soft-fail kept),
visittallinn.ee (venue-comparison + venue pages, client-rendered),
conference-expert.eu (Tallinn index + 14 individual venue pages),
meetings-conventions.com / meetingsbooker.com (Hilton, Radisson Olumpia),
nearu.io (Kadriorg event spaces), ecb.ee (Estonian Convention Bureau room page for
Hilton Tallinn Park).

Venue pages captured (28 records): Ülemiste City conference reservation system
(konverents.ulemistecity.ee — 17 room detail pages: Andromeda, Supernoova, Universum,
Galaktika, Komeet, Kosmos, Universum+Galaktika, VIP room Ernst, Ülemiste Community
Building, EUAS Ülo Pärnits, EUAS Visioon, EUAS Tulevik, EUAS Foorum, von Baer, plus
terraces), Nordic Koolitus (nordickoolitus.ee), Rakett69 Teadusstuudiod
(teadusstuudiod.ee), eGA Events Hub (ega.ee), Tallinn Town Hall (raekoda.tallinn.ee —
venue-for-events + application-and-fees + parking-and-access), Maikrahv (maikrahv.ee),
Nordic Hotel Forum (nordichotels.eu — conference-centre + Sirius/Arcturus/Altair/Capella/
Vega), Swissôtel Tallinn (konverents.swissotel.ee), Original Sokos Hotel Viru
(sokoshotels.fi), ibis Tallinn Center (ibistallinncenter.ee — meetingrooms + BOG),
Hilton Tallinn Park (ecb.ee + meetingsbooker; hilton.com 403 soft-fail kept),
Radisson Blu Olümpia (meetingsbooker; radissonhotels.com 403 soft-fail kept),
Radisson Collection (conference-expert; radissonhotels.com 403 soft-fail kept),
Kadriorg Palace (conference-expert + visittallinn), Kadrioru Oranžerii
(kadriorupark.ee; musicofourdesire 403 soft-fail kept), Mantel & Korsten
(mantel-korsten.ee — room-rental + contact), Hotel Euroopa / House of Blackheads /
Park Inn Meriton / Tallink Spa / Estonian National Opera / KUMU / National Library /
Russian Theatre / Song Festival Grounds / Teacher's House / TV Tower / Estonia Concert
Hall (conference-expert individual pages).

Clusters (from the saved Nominatim addressdetails + venue pages):
ulemiste 15, old-town 4, kadriorg 3, adjacent 6 (city-centre rooms within walking
distance of the Old Town: eGA Events Hub/Sadama, Nordic Hotel Forum/Südalinn,
Swissôtel/Maakri, Sokos Viru/Südalinn, ibis/Kesklinn, Hilton Torupilli, Radisson
Collection). The brief names Old Town, Kadriorg and Ülemiste; the 6 `adjacent` rooms are
declared as city-centre rooms near the Old Town (`candidates.json` sweep_notes).

No closure signal on any captured page — `venues.closed.json` is empty with a note.

Pricing: 15 venues carry a published EUR figure (12 Ülemiste City/EUAS/von Baer/Nordic
Koolitus rooms, Tallinn Town Hall 200 EUR/hour, eGA Events Hub 1400 EUR/8 h + 160 EUR/4 h).
The other 13 are `cost_unknown` leads. EUR→USD converted with the dated rate 1.07884
(2026-12-14, `captures/venues/fx-eur-usd-2026-12-14.json`).

Coordinates: one saved Nominatim response per venue under `captures/geo/`
(format=jsonv2&limit=3&addressdetails=1, ~1.1 s/query). 27 of 28 sourced; Hotel Euroopa
returned no result (pin unsourced, failed lookups recorded).

Gates: `validate_schema.py venue venues.raw.json` exit 0 (28 rows); per-record 28/28
exit 0; `venues/tallinn_final_validate.py` exit 0 (0 structural bad, 0 missing captures);
`score_venues.py` exit 0 → eligible 0, shortlist_ready 8, lead 20, md5
c912d23e93bc602871ad8eb45ffef133.