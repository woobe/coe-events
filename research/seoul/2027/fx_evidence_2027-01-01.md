# FX evidence — 2027-01-01

Source: ECB euro foreign exchange reference rates, captured 2027-01-01 from
`https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml` into
`captures/fx_ecb_latest.xml`.

Verbatim lines from the saved capture:

```
<Cube time='2026-12-31'>
<Cube currency='USD' rate='1.0585'/>
<Cube currency='KRW' rate='1406.06'/>
```

Derived arithmetic used for every USD figure in `venues.raw.json`:

- Reference date: 2026-12-31 (latest date in `captures/fx_ecb_latest.xml`).
- 1 EUR = 1.0585 USD; 1 EUR = 1406.06 KRW.
- 1 KRW = 1.0585 / 1406.06 = 0.0007528128 USD (1 USD = 1406.06 / 1.0585 = 1328.35144 KRW).
- `estimated_cost_usd` = round(`cost_local_amount` * 0.0007528128, 2) for published day/event/package rates.
- For `estimated_from_rate`, `hourly_rate_usd` = round(`hourly_rate_local` * 0.0007528128, 2) and
  `estimated_cost_usd` = round(`hourly_rate_usd` * 8, 2), matching the canonical validator's rate-product
  rule and the documented 8-hour event window.

ECB publishes a daily reference rate at 14:15 CET; 2026-12-31 is the latest rate available on
2027-01-01. No rate is invented for April 2027.
