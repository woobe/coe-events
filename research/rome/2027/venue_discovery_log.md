# Venue discovery log — Rome 2027

Access date 2026-12-01. Discovery only: no record's `source_url` is a directory, aggregator or search result. Aggregators listed here were used to find operator names, never as evidence.

## Search lanes opened (Italian and English)

1. `sala eventi Roma affitto 50 persone capienza prezzo giornata` — returned aggregators (affittoeventiroma.com, guidalocation.com, meeting-hub.net, woolkye.com) plus one operator with a published listino (Diadema, via a PDF on affitto-sala.com).
2. `tariffario affitto sale conferenze Roma euro giornata` — returned the Roma Capitale Sala Santa Rita service page (published tariff) and Palazzo Panisperna (published day prices), plus small 8-10 seat rooms.
3. `WeGil Roma affitto spazi sale eventi capienza` — operator pages only; no tariff printed.
4. `LUISS Roma affitto aule spazi eventi capienza` — no operator rental page reached; LUISS space planning sits behind login. Not recorded.
5. `Sapienza Roma locazione aule convegni spazi esterni tariffa` — the university regulation and the Allegato A tariff PDF, plus the Salaria 113 congress centre.
6. `MAXXI Roma affitto spazi auditorium sala conferenze capienza` — the operator's own event page with room capacities, plus aggregators (hirespace, thevendry, nosilence) not used as evidence.
7. `Palazzo delle Esposizioni Roma sala auditorium affitto eventi capienza` — operator pages and the technical sheet on esposizioni.eu.
8. `Casa del Cinema Roma affitto sala capienza prezzo` — operator struttura and event pages (capacities printed, price quote-only).
9. `Acquario Romano Casa dell'Architettura sala centrale affitto eventi capienza` — operator event page; the Ordine degli Architetti page confirms the address.
10. `Centro Congressi Frentani Roma sale capienza prezzi listino` — eight room pages; capacities printed, tariff not.
11. `Copernico Roma sale riunioni eventi affitto` — room pages with capacity and equipment, no tariff.
12. `Roma Eventi Piazza di Spagna sala conferenze` — room page with capacity and A/V description, no tariff.
13. `Università Cattolica Roma centro congressi Europa` — campus congress centre page; room range 20-330, no tariff.
14. `Regus Roma sala riunioni 50 persone prezzo ora` — Regus rooms top out well below 50; not recorded.
15. `Binario F Roma chiuso Facebook spazio Termini` — historic opening coverage only, no closure statement; not used.

## Operator pages fetched and read

Palazzo Panisperna (home, sale index, Opzione Monti, Piano Nobile, Passarini), Diadema (Rome venue page, contacts, 2026 listino PDF), Sala Santa Rita (Roma Capitale service page), WeGil (spazi, home, two 2026 room scheda pages), Sapienza (regulation, tariff PDF, Salaria 113 page), MAXXI (organizza il tuo evento), Palazzo delle Esposizioni (servizi per le aziende, auditorium technical sheet), Casa del Cinema (struttura, organizza-evento), Acquario Romano (eventi-acquario), Frentani (sale index + five room pages), Copernico (Clubhouse Barberini Sala Ludovisi), Direzionale EUR (Sala Barberini), Roma Eventi (Sala Bernini), Cattolica (Centro Congressi Europa), Impact Hub Roma (affitto spazi), Auditorium Parco della Musica (sale index — rooms 673+ seats, not recorded).

## Lanes that failed and what was done instead

- **Talent Garden Roma Ostiense** and **The Social Hub Roma** serve their room inventories through JavaScript. Both the curl capture and a headless Chromium render returned no room-level capacity or price. No record; declared gap.
- **Maker Faire Rome** returned HTTP 403 on every path tried; **Festa del Cinema di Roma** returned HTTP 502. No 2027 date recorded from either organiser.
- **Auditorium Parco della Musica** rooms start at 300 seats (Teatro Studio Borgna) and the main halls at 673 and 1,133; all are far above a 50-person brief, so no record was written.
- **LUMSA** publishes a 140-seat aula magna only through a third-party AV case study, not on its own site; not recorded.
- **Hotel meeting rooms** (Sina Bernini Bristol and others) print room names and some capacities but no tariff and no alcohol rule beyond a bar; only the hotel bar question would be carried, so hotel rooms were dropped rather than padded.

## Funnel

- Operators read in depth: 16.
- Rooms assessed (records): 26, from 15 operators: Palazzo Panisperna (3), Diadema (2), Roma Capitale (1), WeGil (1), Sapienza (2), MAXXI (2), Palazzo delle Esposizioni (2), Casa del Cinema (3), Acquario Romano (2), Frentani (3), Impact Hub (1), Copernico (1), Direzionale EUR (1), Roma Eventi (1), Cattolica (1).
- Rejected after reading: Auditorium Parco della Musica (all rooms oversized), Sina Bernini Bristol (capacity not printed on the operator page), Binario F (no closure evidence), Talent Garden and Social Hub (JS-only, no room data), Regus (rooms below 40), LUMSA (no operator page).
