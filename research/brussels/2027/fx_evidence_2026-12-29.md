# FX evidence — Brussels 2027

- Source: European Central Bank daily reference XML, https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml
- Saved capture: `captures_src/fx_ecb_latest.xml` (fetched 2026-12-29)
- Exact XML line: `<Cube time='2026-12-29'><Cube currency='USD' rate='1.0662'/>`
- Rate used throughout the bundle: EUR 1 = USD 1.0662 on 2026-12-29.
- Conversion rule: printed EUR figure × 1.0662 = USD (rounded to 2 decimals). Where the printed figure is hourly, `estimated_cost_usd` in venues.raw.json is 8 × hourly rate × 1.0662 to represent an 8-hour day; `cost_rate_unit` remains `hour` and `hourly_rate_usd` stays null.
- Soft budget: USD 5,000 (city_input.json).
