# FX evidence — 2026-12-29 (EUR / USD)

- Source: ECB daily reference rates XML, `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`, saved as `captures_src/fx_ecb_latest.xml` (fetched 2026-12-30).
- Printed lines: `<Cube time='2026-12-29'>` and `<Cube currency='USD' rate='1.0662'/>`.
- Conversion rule used throughout `venues.raw.json`: printed EUR figure × 1.0662, rounded to two decimals, labelled with its exact printed unit (11 `hour`, 13 `day` including Stabu Sēta "8h - €120", 2 `package` per person, 1 `event` minimum spend for Workland Verde "€500 / Minimum spend", or 3 `unknown`). No per-person, day or multi-hour figure is restated as an hourly rate. Hartmaņa muiža EUR 30/hour is the combined rooms + territory basis (EUR 20/hour for rooms or territory alone), disclosed in the venue record.
