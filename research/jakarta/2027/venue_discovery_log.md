# Jakarta venue discovery log

Run 2026-12-13, task t_6fc41a95. Search floor: 24 distinct queries/surfaces below (Indonesian and English); the header count equals the enumerated list.

## Queries and surfaces

1. web_search "Jakarta event space rental 50 people capacity price venue" — surfaced flyspaces, venuerific, avenue8, ceslon, gostaytion.
2. web_search "tagvenue.com Jakarta event spaces rent" — Tagvenue has no Jakarta city page in results; surfaced executivecentre, trehaus, life4rent, thevenue.co.id.
3. web_search "Jakarta coworking event space Kemang Blok M South Jakarta hire 50 pax" — surfaced wellspaces, go-work kemang-x, freeware labs.
4. web_search "sewa ruang event Jakarta Pusat harga per jam kapasitas 50 orang" — surfaced servio the-plaza, xwork rooms, wisma46, twospaces.
5. web_search "Impact Hub Jakarta closed event space 2025 2026" — impacthub jakarta live; eventbrite APAC gathering snippet.
6. web_search "Blok M OR Kemang Jakarta event space studio rental capacity 50 price" — surfaced M Bloc Space (scribd), iterhaus, rumah123/colliers/99.co (property listings, not event hire).
7. go-work.com/solutions/event-space/jakarta — captured; prints '12 Locations' event-space cards with per-location capacities.
8. go-work.com location pages (18 captured) — addresses, opening-hours labels (client-side), transit phrases, membership prices.
9. thevenue.co.id — captured; three rooms with printed capacities and from-prices.
10. servio.co.id/meeting-room-the-plaza — captured; four rooms with printed seats and hourly prices; MRT Bundaran HI 100m.
11. wisma46.com/news/meeting-room-jakarta-pusat — captured; halls and rooms with printed IDR/day and IDR/hour prices (article dated 16 Jul 2025).
12. twospaces.id Sentral Senayan Meeting Hub — captured; room configurations and hourly prices; booking grid 08:00-17:00.
13. avenue8offices.com/id/events-space — captured; capacity chart and Rp 800,000/jam minimum 3 jam.
14. wellspaces.co Kemang page — captured; Rp 150.000/hour meeting room, event spaces from Rp 500.000/hour with terms.
15. ceslon.co.id/layanan/event-space — captured; aggregator with per-location price lines and catering/vendor FAQ.
16. executivecentre.com Jakarta event-spaces + locations — captured; Pacific Century Place featured venue, no printed price.
17. xwork.co room pages (5) — HTTP 522 shells; r.jina.ai 422; snippet-only facts.
18. flyspaces.com listings (3) — client-rendered shells; snippet-only prices.
19. iterhaus.com — captured; Blok M co-working, Ruang Acara, room list, contact routes; no prices.
20. jakarta.impacthub.net (+ /events/) — captured; address printed, no capacity/price, events client-rendered.
21. trehaus.co — 307 Sucuri JS-challenge shell (2 attempts) + 0-byte body kept.
22. venuerific.com/id/jakarta-indonesia — 403 shell + reader CAPTCHA shell.
23. mblocspace.com — 000 connection failure.
24. life4rent.app/guide/event-spaces-in-jakarta, gostaytion.com/id/jakarta/event-venues — guide/FAQ shells, no per-venue facts.

## Dispositions

- 27 deep-dived records in `venues/` + `venues.raw.json`; closed: 0 (`venues.closed.json`).
- Leads without records (blocked or shell-only): Trehaus, Venuerific, M Bloc Space, FlySpaces Chubb Square, FlySpaces wellspaces-kemang, Life4Rent, Staytion, GoWork out-of-cluster locations (Arkadia Green Park, Sahid Sudirman, Menara Sudirman, The SIMA, Treasury Tower, Sampoerna Strategic Square, Fatmawati, Pondok Indah, Lippo Mall Puri, Central Park, ASG Tower) — see `candidates.json`.
