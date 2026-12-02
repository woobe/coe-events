# FX evidence - Melbourne 2027 (AUD to USD)

Access date: **2026-12-02**. Source: European Central Bank daily euro reference rates, captured as `captures/ecb_fx.xml` from https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml.

## Reference date and rates

- ECB reference date in the captured XML: **2026-12-01** (the latest published at access).
- EUR 1 = **USD 1.0907**
- EUR 1 = **AUD 1.6403**
- Cross-rate: AUD 1 = USD 1.0907 / 1.6403 = **USD 0.664939** (six decimal places).

All venue records use `cost_local_currency: "AUD"`, `cost_local_amount` as the printed figure (or the printed hourly rate multiplied by eight), and `estimated_cost_usd = round(AUD x 0.664939, 2)`.

## Hand recomputations

Hourly rates, eight-hour fallback window:

- 41.20 x 8 = 329.60 AUD -> 219.16 USD (narrm ngarrgu Multipurpose Room)
- 44.00 x 8 = 352.00 AUD -> 234.06 USD (Collingwood Library, Fitzroy Library Room 1, Richmond Library)
- 50.00 x 8 = 400.00 AUD -> 265.98 USD (Multicultural Hub Orange, Red and Green rooms)
- 69.80 x 8 = 558.40 AUD -> 371.30 USD (Majorca Room, Boyd Assembly Hall, Library at The Dock Activity Room, Kathleen Syme MP1 and MP2, East Melbourne Library)
- 75.00 x 8 = 600.00 AUD -> 398.96 USD (Multicultural Hub Purple Room)
- 79.00 x 8 = 632.00 AUD -> 420.24 USD (Richmond Senior Citizens Centre, Loughnan Hall)
- 88.00 x 8 = 704.00 AUD -> 468.12 USD (Djerring Centre, Jack Dyer Community Room)
- 122.50 x 8 = 980.00 AUD -> 651.64 USD (Community Hub at The Dock Multipurpose Room)
- 158.50 x 8 = 1,268.00 AUD -> 843.14 USD (Library at The Dock Performance Space)
- 330.00 x 8 = 2,640.00 AUD -> 1,755.44 USD (Fitzroy, Collingwood and Richmond town halls, and The Reading Room)

Printed day rate (not multiplied):

- 913.00 AUD -> 607.09 USD (Richmond Theatrette, Monday-Thursday day rate)

## Notes

- The printed figures are not adjusted for GST in either direction; no captured page states whether GST is included.
- The 2026-12-01 reference date is the ECB's latest published rate at access; no later ECB publication was available on 2026-12-02.
- These conversions are for scoring and budget comparison only. Every record keeps the printed AUD figure next to the conversion.
