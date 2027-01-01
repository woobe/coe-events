# FX evidence — Barcelona 2027 research run

Access date **2026-12-24**. Source: European Central Bank euro foreign exchange reference rates, `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`, captured at `captures_src/fx_ecb_latest.xml` (HTTP 200).

## Basis

- The ECB feed's own date stamp: `<Cube time='2026-12-23'>`.
- **EUR 1 = USD 1.0678** — the only rate used in this bundle. No other currency is involved: Barcelona venue prices are printed in EUR.
- Cross-check in the same feed: the daily set includes the full official currency list for 2026-12-23; no other rate is used in a calculation.

## Hand recomputations (8-hour fallback window for hourly rates)

| Room | Printed figure | USD |
|---|---|---|
| Atenea Hall | €40/h | 341.70 |
| Apolo Hall | €40/h | 341.70 |
| Celta (Gran Via 604) | €50/h | 427.12 |
| CREC Eixample | €30/h | 256.27 |
| GBC Business Center | €22/h | 187.93 |
| B58 | €20/h | 170.85 |
| Eye Space | €45/h | 384.41 |
| La Foodieteca | €50/h | 427.12 |
| Ravalora't rooms | €50/h | 427.12 |

All conversions use EUR 1 = USD 1.0678 dated 2026-12-23. Reverse check: USD 427.12 / 1.0678 = €50.00/h × 8 h.
