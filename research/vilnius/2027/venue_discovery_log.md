# Vilnius venue discovery log (2026-12-13)

Method: web_search + direct site captures via curl. Aggregator discovery sources (captures kept):
govilnius.lt venue finder + individual venue pages (official convention bureau), cvent.com Vilnius results +
Regus Old Town venue page, venuedirectory.com Vilnius, coworkingers.com Vilnius, coworkingspaces.me
Naujamiestis/Šnipiškės toplists, upnext.lt (event aggregator), dev.events (search layer only).
Blocked: spacesworks.com Incapsula shell (1,161 bytes) + r.jina.ai 403; tagvenue 404; radissonblu.com 403;
go Vilnius litexpo slug 404; aitinkerers.org 403 challenge shell.

Venue pages captured (20 records): Vilnius Town Hall (hire page), Artis Centrum (conferences),
Regus Old Town (cvent), Cyber City (conference-space), SIMBIOCITY (home), AltSpace (home),
AC Hotel by Marriott Vilnius, ARKANGELO, Best Western Vilnius, Amberton Cathedral Square, Hotel Vilnia,
Art Factory LOFTAS, Art City Inn, Arts Printing House, Automuseum Vilnius, AIRINN Vilnius Airport Hotel,
Narutis Hotel, Talent Garden Vilnius, Vilnius University (vu.lt book-a-venue + govilnius),
Radisson Blu Hotel Lietuva (go Vilnius).

Clusters (from the saved Nominatim addressdetails + govilnius Location labels):
old-town 11, naujamiestis 4, snipiskes 2, adjacent 3.
No closure signal on any captured page — venues.closed.json is empty with a note.
