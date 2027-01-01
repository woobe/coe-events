# FX evidence — 2026-12-29 (EUR / USD)

- Source: ECB daily reference rates XML, `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`, saved as `captures_src/fx_ecb_latest.xml` (fetched 2026-12-30).
- Printed lines: `<Cube time='2026-12-29'>` and `<Cube currency='USD' rate='1.0662'/>`.
- Conversion rule used throughout `venues.raw.json`: printed EUR figure × 1.0662, rounded to two decimals, labelled with its exact printed unit (8 day, 1 event, 9 hour, 4 package). No per-person, day, event or multi-hour figure is restated as an hourly rate.
- Soft budget USD 5,000 corresponds to EUR 4,689.55 at this rate.
