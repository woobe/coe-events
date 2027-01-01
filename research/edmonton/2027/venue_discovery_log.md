# Edmonton venue discovery log

Method: web_search + direct site captures via curl. Aggregator discovery sources (captures kept):
eventective.com/edmonton-ab/meeting-venues/ (132 venues, prices for 50), eventective.com/edmonton-ab/party-event-venues/ (131),
giggster.com/find/edmonton--ab/private-party (200), peerspace.com/ca/venues/ca/edmonton--ab (403 shell),
uniquevenues.com/event-venues/ca/alberta/edmonton/ (403 shell), tagvenue.com/ca/edmonton (404).

Venue pages captured (29 records + 13 leads): each Eventective venue detail page
prints capacity, a "for 50 Guests/People" price range, an amenities block (ADA/ACA Accessible, Full Bar/Lounge,
On-Site Catering Service, Outside Catering Allowed, Wireless Internet/Wi-Fi, Fully Equipped Kitchen), per-room
capacities and the street address (JSON-LD / page text).

Clusters: downtown 11, university-area 5, south-edmonton 13.
Out-of-cluster / below-target leads declared in candidates.json dispositions: 13.
No closure signal on any captured page — venues.closed.json is empty with a note.
