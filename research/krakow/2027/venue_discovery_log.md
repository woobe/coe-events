# Venue discovery log — Krakow 2027

Access date: **2026-12-02**. Every claim in `venues.raw.json` traces to a file in `captures/`; this log records how the candidate set was assembled and what was rejected.

## Method

1. Polish-language discovery searches per cluster: `wynajem sali konferencyjnej Kraków cennik`, `wynajem sali eventowej Kazimierz`, `wynajem przestrzeni eventowej Zabłocie Podgórze`, `sala konferencyjna Kraków Grzegórzki Wesoła`.
2. Operator page first for each candidate (capacity table, room list, price list, catering/AV statement). Where the operator page prints no room table, a booking-listing page that prints the room table was captured and cited explicitly.
3. Capture-as-you-go: response body + local text extraction into `captures/`, URL mapped in `captures/INDEX.md`.
4. Geocode every printed address with Nominatim; save each response under `captures/geo/` and derive the precision tier from the response.
5. Score with `score_venues.py --budget-usd 5000 --target-attendance 50 --event-date 2026-12-02`.

## Lanes opened

- Operator sites: Best Western Plus Kraków Old Town, Wyndham Grand, Radisson Blu, Grand Hotel, Sheraton Grand, Stradom House, Novotel, Qubus, Hotel Rubinstein, Hotel Estera, Stara Zajezdnia, Cluster Offices, MOCAK, ICE Kraków (PDF price list), Centrum Konferencyjne Fabryczna, Grzegórzki Park.
- Booking/conference listings used only where the operator page lacked a room table: `salekonferencyjne.pl` (Rubinstein, Radisson, Sheraton, Stradom, Business Link High5ive, Grand, Cluster Conference, Fabryczna), `confero.pl` (Novotel room table), `konferencjeiwesela.pl` (MOCAK room table), `miejscakonferencyjne.pl` (Grzegórzki Park).
- Discovery-only aggregators: `salekonferencyjne.pl/krakow/` (index), `spotello.pl` (Krakow training rooms), `wynajemsal.com` (Archeion rooms), `o4.network` (turned out to be Gdańsk), `klubkwadrat.pl` (Czyżyny).

## Dispositions

- **27 live rooms kept** across four clusters: Stare Miasto 9, Kazimierz 5, Podgórze/Zabłocie 9, Grzegórzki/Wesoła 4.
- **1 closed venue kept separately**: Hala Forum, Konopnickiej 28 (operator announced the final weekend in May 2025).
- **Excluded after capture**:
  - O4 Coworking / O4 Conference Centre — the captured pages describe Olivia Six in Gdańsk, not Kraków.
  - Klub Kwadrat — Skarżyńskiego 1, Czyżyny, outside the four practical clusters.
  - Hotel Europejski — the captured page prints six room sizes but no per-room capacity or price.
  - Hotel Estera's second room (Sala Kominkowa) — 10 seats maximum.
  - Yolk — largest room 18 people.
  - Hotel Galaxy — the captured room table lists 280-, 220- and 200-seat halls; no 40–90-person room appears in it, so the hotel was left out rather than down-sized by guesswork.
  - Cricoteka — the rental offer page names spaces but prints no capacity or price.
  - Muzeum Inżynierii i Techniki — an aggregator states the museum does not rent rooms; no operator hire page was captured.
  - Kino Mikro — the hire page prints 123 seats in the main cinema and 14 in Mikrofala, with no room at 40–90.
  - Kino Kijów — the captured page prints 828 / 31 / 37 / 22 seats; no printed room at 40–90 and no hire price.
  - Hevre, Cheder, Klezmer Hois, Hotel Saski, Hotel Stary — no captured hire page with printed capacity and price.

## Price evidence

Only three records carry a venue-printed price: Best Western Plus Sala Parkowa (799 PLN/day), ICE Studio S5 (2,500 PLN per 8-hour day) and ICE Sala Kameralna S3 (25,000 PLN/day). Twenty-four records print no venue price; where a listing prints an auxiliary `Szacunkowa cena`, that is recorded as a signal and not treated as a price.
