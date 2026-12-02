# FX evidence — Hamburg 2027 bundle

Access date: **2026-12-02**. Saved response: `captures/fx_ecb.xml` (HTTP 200, 1,547 bytes) from
`https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`.

- The XML prints `time='2026-12-02'`.
- The USD line prints `currency='USD' rate='1.0856'`.

## Conversion used

Every printed EUR figure is converted to USD as `EUR amount × 1.0856`, rounded to two decimals.
Only printed day prices are stored; no hourly rate in this set was multiplied into a day estimate,
so no `estimated_from_rate` record exists.

## Worked examples (the figures quoted in the summary)

- 200.00 EUR × 1.0856 = 217.12 USD — Kunstklinik Grüner Raum, the lowest printed figure.
- 256.00 EUR × 1.0856 = 277.91 USD — both SiH rooms.
- 395.00 EUR × 1.0856 = 428.81 USD — W3_ Saal.
- 420.00 EUR × 1.0856 = 455.95 USD — HWK Haspazimmer and Gesellenzimmer.
- 500.00 EUR × 1.0856 = 542.80 USD — Kunstklinik Saal.
- 850.00 EUR × 1.0856 = 922.76 USD — Zinnschmelze Veranstaltungssaal.
- 2,930.00 EUR × 1.0856 = 3,180.81 USD — HSBA Peter Möhrle Lounge.
- 3,500.00 EUR × 1.0856 = 3,799.60 USD — MKG Spiegelsaal, the highest printed figure.

## VAT and printed currency

- HWK prices are printed gross, including VAT.
- HSBA, W3, Zinnschmelze and SiH print net prices and state that VAT is added; their stored amount
  is the printed net figure, not a VAT-inclusive figure.
- Kunstklinik prints its prices 'inkl. der gesetzlich gültigen MwSt.' (including statutory VAT); its two
  stored figures are VAT-inclusive and no adjustment is applied.
- MKG prints no VAT treatment (two records); no adjustment is applied in either direction.
- Hotel Hafen Hamburg prints per-person packages without a room-hire price, so no VAT adjustment applies
  to a stored room rate.
- No figure includes or excludes service charge or deposit by assumption; every record carries a
  final-quote question naming the printed figure.
