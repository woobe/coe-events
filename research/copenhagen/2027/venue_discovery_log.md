# Copenhagen venue discovery log (2026-12-14)

Method: web_search (exa/firecrawl/keenable/parallel backends after ddgs failures) + direct site
captures via curl. Aggregator discovery sources (captures kept): conferento.com (50-pax listing),
spacebase.com/en/copenhagen, book.workin.space (80+ rooms from 968 DKK/day), spacesworks.com
(Incapsula shell), venuu.com/dk/en/event-venues-copenhagen + Vesterbro moedelokaler/festlokaler
(JS shells, 0 venue links), liquidspace.com (403), venuedirectory.com, eventflare.io,
findmeetingrooms.com (24 rooms; "200-800 DKK per hour" generic), The Hub insight
(top-10 Copenhagen coworking, with addresses), rentspace.dk.

Venue pages captured (23 records): Bella Sky Conference & Event, Crowne Plaza Copenhagen Towers,
Zoku Copenhagen (Livezoku), Madklubben Vesterbro, V74, Republikken (Wayback shell), Spaces Ny
Carlsberg Vej (Incapsula shell + Regus shell), Gammel Strand, Copenhagen Marriott / Copenhagen Pier
(events + rooms + corporate), Scandic Copenhagen (Conference Hotel Group), Industriens Hus (DI),
Talent Garden Rainmaking (official + Spacebase + Venuu), Matrikel1, 25hours Paper Island, 25hours
Indre By, Paper Paper, Amalie6 (Wayback "not archived"), BloxHub (000), Green Island (events +
contact), Maker v10. Closed rows kept and separated: Studio Eight (Clubbable, closed Nov 2026),
MOTOPOL (Mixmag, closed Feb 2024), Ved Siden Af (DJMag Wayback, closed Oct 2022).

Clusters (per the `candidates.json` cluster field, 23 records): Indre By 10 (Gammel Strand,
Industriens Hus, Talent Garden, Matrikel1, 25hours Indre By, 25hours Paper Island, Paper Paper,
Amalie6, BloxHub, Studio Eight-closed), Vesterbro 8 (Madklubben, V74, Republikken, Spaces Ny
Carlsberg, Copenhagen Marriott/Pier, Scandic Copenhagen — its cluster string is "Vesterbro/Indre By
(København V)" — Maker v10, Ved Siden Af-closed), Ørestad 3 (Bella Sky, Crowne Plaza, Zoku),
Harbour/Amager 2 (Green Island, MOTOPOL-closed). Candidate leads NOT counted among the 23 records
(no full venue record, absent from `candidates.json`): Symbion K2 (Østerbro — discovered, 50-person
fit; printed prices "From DKK 100 / per person / day" and "From DKK 15,000 / day" in
captures/discovery/hirespace-symbion-k2.html; Symbion also lists a Vesterbro "Univate" location)
and Scandic Sydhavnen (Harbour/Amager — discovered, address not printed in the captured Wayback
page). Both leads carry saved Nominatim rows in `captures/geo/capture_manifest.tsv` (25 rows =
23 records + these 2 leads).

No closure signal was found on the open venue pages; the three closed rows carry their printed
closure dates. venues.closed.json separates them.
