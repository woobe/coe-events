# Venue discovery log — Brussels 2027

Access date: 2026-12-29. All 25 active rooms come from saved 200 HTML captures in `captures/`; 1 closed operator record in `venues.closed.json`. No coordinate is inferred: all 24 sourced coordinates cite a saved response in `captures/geo/` and `evidence.geo` / `evidence.geo_capture`.

Clusters and room slugs:
- Pentagon (6): Doorzon, Duquesnoy B, Studio 1, Salle de Réunion – Centre Belge de la BD, Café Littéraire – Galerie Bortier, Ostrom Room – Commons Hub Brussels.
- European Quarter (6): Maelbeek, Passage (Residence Palace via FindYourPlace), Conference Room – AT60, Wiener Kaffeehaus – AT60, The 1040 – Rooftop Bar, The 1040 – The Roof (Hirespace third-party listings).
- Ixelles / Saint-Gilles (7): Salle Atelier – ma., Salle à l'Etage – L'Ermitage Saint Gilles, Grande salle – Artincelle, Studio 7, Studio 8 (Pentahotel via Officeriders), Member Area – BECI, Salle "Bar" – Maison de Quartier Malibran.
- Schaerbeek / Saint-Josse (6): Salle 1, Salle 1+2, Salle 2 (KOEZIO via FindYourPlace), Guinguette Populeir, Hôtel de Maître de Vaughan, Salle 215 m² – Les Halles de Schaerbeek.

Printer notes:
- FindYourPlace JSON-LD addresses are used only as evidence text; the coordinate address comes from the saved geocoder response. KOEZIO's JSON-LD prints "boulevard Lambermont 1, 1000 Bruxelles" while Nominatim resolves the same street to 1030 Schaerbeek; the geocoder address is used and the discrepancy is quoted verbatim in the venue evidence.
- Officeriders prints half-day and full-day workspace rates; these are recorded with `cost_rate_unit: day`, never as hourly rates.
- Hirespace `€1,550 / Minimum spend` and `€2,000 / Minimum spend` are recorded as `event` rates with a `booking_terms` question; a minimum spend is not a room hire rate.
- (re)space European Quarter at Rue de Trèves 74 is closed per `captures/venue_respace_eq.html` and kept in `venues.closed.json`.
- Capacity of 50 assumed from a generic room range is never stated as printed: each `capacity_comfortable` is tied to a printed figure quoted in `evidence.observed_facts` and labelled `capacity_basis` (venue_claim or seated).
