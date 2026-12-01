# FX evidence — Milan 2027 research run (accessed 2026-12-01)

## Source

- URL: https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml
- Capture: `captures/fx_ecb_2026-12-01.xml` (HTTP 200, 1,547 bytes, fetched 2026-12-01)
- Publisher: European Central Bank, euro foreign exchange reference rates
- **Reference date printed in the feed: 2026-11-30**

## Rate used

- **EUR 1 = USD 1.08940**

No other currency is involved in this package: every recorded price is already in EUR, so no cross-rate through a third currency is needed.

## Conversion rule applied

USD = EUR amount × 1.0894, rounded to two decimals for display only. The local EUR amount is preserved on every record in `cost_local_amount` / `cost_local_currency`, so any USD figure can be re-derived from the printed price.

## Hand recomputations (three, with reverse checks)

1. FAST Aula A, printed 840 EUR + IVA per day
   840 × 1.0894 = 915.096 → **USD 915.10**
   Reverse: 915.10 ÷ 1.0894 = 840.00 EUR ✓

2. ICS Milan Symbiosis Auditorium, printed 2,000 EUR + IVA for the Saturday whole day
   2,000 × 1.0894 = 2,178.80 → **USD 2,178.80**
   Reverse: 2,178.80 ÷ 1.0894 = 2,000.00 EUR ✓

3. Stella33 Santa Giulia Arena, printed 350 EUR for the day
   350 × 1.0894 = 381.29 → **USD 381.29**
   Reverse: 381.29 ÷ 1.0894 = 350.00 EUR ✓

## What the rates do not cover

VAT is not converted or normalised. Italian venue pages quote either "IVA esclusa" or "IVA inclusa", and the recorded amount is the printed figure exactly as published; each record states its VAT status in `evidence.observed_facts`. A final-quote question is attached wherever VAT or a weekend surcharge is not printed, so no USD figure in this package should be read as an all-in event cost.
