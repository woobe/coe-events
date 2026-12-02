# Venue discovery log — Prague 2027

Access date: 2026-12-02. Search ran in Czech and English. No date was selected or proposed.

## Platform first pass

`venue_platform_instructions.py --city prague-cz` returned: **"No active platform coverage in registry; standard web discovery used."** No bookable marketplace in the installed registry covers Prague, so the 30 percent platform budget became ordinary evidence-bound discovery.

## Discovery sources used (never as evidence)

Directories and brokers were used only to find room names and then discarded: `dejsiprostor.cz`, `prostormat.cz`, `meatspace.cz`, `ilovemeeting.cz` (listing index), `konferencniprostory.info`, `findmeetingrooms.com`, `coworkbooking.com`, `coworker.com`. Every record in `venues.raw.json` is built from the operator's own page, except the one I Love Meeting record, whose page is the operator's own listing for its Karlín room.

## Lanes that produced records

- Prague 1: Presscentrum ČTK, WorkLounge Václavské náměstí, EBCentre, Opero, Scott.Weber Flow Lounge.
- Prague 2: Hotel Marianeum, Český rozhlas Studio 2, Scott.Weber Churchill, Locus Workspace.
- Karlín / Prague 8: Truhlárna, I Love Meeting Karlín 515, Scott.Weber Sprint Lounge and Praga Charon, plus Kasárna Karlín (closed).
- Prague 7: DOX Gulliver, La Fabrika, Jatka78, Vnitroblock, Scott.Weber Santa Cruz.
- Prague 4: Broomlovka, Scott.Weber Gallery Lounge, Kongresové centrum Praha.

## Lanes attempted and blocked or excluded

- **Node5 (Praha 5)** — page served a JavaScript shell at access; no capacity or rate was printed in the served HTML and nothing was retained as a capture. Not a record.
- **HubHub Na Příkopě** — `/en/locations/prague/` returned HTTP 404; only third-party brokers printed a capacity, so no record.
- **Hotel Grandium** — conference page returned HTTP 404. Not a record.
- **Karlín Studios, Invalidovna** — no HTTP response at access. Not records.
- **2 deci Vinohrady** — no HTTP response at access; its 50-person Galerie exists only on broker pages. Not a record.
- **OKsystem (Pankrác)** — the homepage prints no room data and the rental path returned HTTP 404; the 385 m² / 300-person figure exists only on a directory. Not a record.
- **Locus Workspace** — front page saved; `/meeting-rooms/` returned HTTP 502. Kept as a lead with capacity unknown.
- **La Fabrika** — `/cs/pronajem` and `/cs/prostor` returned HTTP 404; only the contact page was captured. Kept as a lead.
- **Jatka78** — `/cs/pronajem` returned HTTP 404; only the programme and contact pages were captured. Kept as a lead.
- **Kongresové centrum Praha** — homepage captured; capacity pages are separate and were not reachable in the saved text. Kept as a lead.
- **Prague 5 / 6 / 10 venues found but excluded** — Impact Hub Prague (Praha 5), Hotel Silenzio (Praha 6), SK Slavia Eden (Praha 10) and Telegraph (address not printed) sit outside the five approved clusters or lack an address; the Silenzio, Slavia Eden and Telegraph pages are kept in `captures/` as discovery evidence, while Impact Hub Prague was excluded on cluster grounds and no capture was saved for it.
- **CAMP (camp.cz)** — resolves to a campsite site, not the IPR city centre; discarded.

## Coordinate handling

Each address was geocoded once against Nominatim with `format=jsonv2&limit=5&addressdetails=1&countrycodes=cz`, and the raw response saved to `captures/geo/<slug>.json`. Five records could not be resolved to a room — Flow Lounge, Sprint Lounge, Praga Charon and Gallery Lounge (name queries; Flow Lounge returns only an unnamed house record at 2132/47 Václavské náměstí that no saved response ties to the room) and Broomlovka (street address) — and carry no pin. No coordinate was copied from a directory or guessed from a neighbouring building.
