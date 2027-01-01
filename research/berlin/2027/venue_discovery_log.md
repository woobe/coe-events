# Berlin venue discovery log (%s)

Method: web_search (keenable/exa backends after ddgs failures) + direct site captures via curl.
Aggregator discovery sources (captures kept): eventinc.de/tagungsraum/berlin (+ pages 2-4),
venuu.com/de/en/seminarraum-mieten-berlin, venuu.com/de/en/meeting-room-germany,
event.com.de/berlin-veranstaltungsraeume.html, regus.com (961-byte shell), tagvenue 404,
spacebase.de 000, hermiete.de 000, eventlocation.de 404, eventlocations.com 403 (+ jina 403).

Venue pages captured (22 records): betahaus loft, Forum Factory (official + venuu x2),
Techspace Annex (official + venuu EN + venuu DE), Studio Location (venuu listings),
eventinc rooms x7 (Meeet Pavillon, Stuhlkreis, Spielfeld Warm-Up/Anfield/Ballymore,
König Galerie St. Agnes, The Wardrobe, Logenhaus Gelber Salon, Meeet Wilmersdorf Pablo),
Inclover (official + venuu), Pulsraum, Impact Hub Berlin events, Heimathafen Neukölln,
Colonia Nova (placces + eventinc), Prachtwerk (official + eventinc), Neuland,
Sophia Panoramaraum (degewo PDF), c-base (home + impressum + termine), Rollbergkiez (403 shells).

Clusters: Mitte/Kreuzberg 11, Charlottenburg (+City-West corridor) 4, Tempelhof/Neukölln 7.
No closure signal on any captured page — venues.closed.json is empty with a note.
