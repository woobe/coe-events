# FX evidence — Krakow 2027 bundle

Access date: **2026-12-02**.

## Rate used

- **1 USD = 4.0808 PLN** — Narodowy Bank Polski (NBP), table A, rate no. `234/A/NBP/2026`, effective date 2026-12-02.
- 1 EUR = 4.4320 PLN — same table and date, recorded for reference only.
- Source: `https://api.nbp.pl/api/exchangerates/rates/a/usd/2026-12-02/?format=json` (saved as `captures/fx_nbp_usd.json`) and `https://api.nbp.pl/api/exchangerates/rates/a/eur/2026-12-02/?format=json` (saved as `captures/fx_nbp_eur.json`).

## Conversion rule

`estimated_cost_usd = cost_local_amount / 4.0808`, rounded to two decimals.

## Records with a printed PLN figure

| Record | Printed PLN | Unit | USD |
|---|---|---|---|
| Best Western Plus Kraków Old Town — Sala Parkowa | 799 | day | 195.79 |
| ICE Kraków — Studio Hybrydowe S5 | 2,500 | 8-hour package | 612.62 |
| ICE Kraków — Sala Kameralna S3 | 25,000 | day | 6,126.25 |

Only a venue-printed rate is stored in the cost fields. Listing figures marked by the listing itself as `Szacunkowa cena` (an auxiliary estimate, not the venue's price) are recorded in the evidence text as signals and are **not** converted, scored or counted as prices.

## VAT

- The ICE price list prints net figures and states that 23% VAT is added.
- The Best Western page prints `799 zł / dzień` without a VAT statement; the record carries a final-quote question rather than an assumption.
- No figure is grossed up or discounted in this bundle.
