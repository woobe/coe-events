# FX evidence — Busan 2027 research run

Access date **2026-12-30**. Source: European Central Bank euro foreign exchange reference rates, `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`, captured at `captures_src/fx_ecb_latest.xml` (HTTP 200).

## Basis

- The ECB feed's own date stamp: `<Cube time='2026-12-29'>`.
- **EUR 1 = USD 1.0662** and **EUR 1 = KRW 1419.40**, therefore **1 KRW = 0.000751162 USD** (and 1 USD ≈ 1331.27 KRW). These are the only rates used in this bundle.
- Venue prices in `venues.raw.json` are printed in KRW; `cost_local_currency: KRW`, `cost_local_amount` holds the printed figure, `cost_rate_unit` names what it pays for (hour / 2-hour package / day / visit / room only), and `estimated_cost_usd` holds the converted USD for the 8-hour paid window where an hourly price is printed.
- No KRW price is invented: where the capture prints no room rate, `cost_status: unknown`, `cost_local_amount: null` and a `cost_unknown` verification question are recorded.
