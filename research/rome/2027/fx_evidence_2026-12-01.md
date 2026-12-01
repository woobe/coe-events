# FX evidence — Rome 2027 (ECB reference rates, 2026-12-01)

Source: `captures/fx_ecb_2026-12-01.xml` → https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml → HTTP 200, 1,547 bytes, fetched 2026-12-01.
The ECB daily file prints `<Cube time='2026-12-01'>` and `<Cube currency='USD' rate='1.0907'/>`, so **EUR 1 = USD 1.0907** for this run.

## Hand recomputations (every USD figure in venues.raw.json)

- 1,890 EUR x 1.0907 = 2,061.4230 - stored USD 2,061.42; reverse check 2,061.42 / 1.0907 = 1,889.9972 EUR
- 2,090 EUR x 1.0907 = 2,279.5630 - stored USD 2,279.56; reverse check 2,279.56 / 1.0907 = 2,089.9972 EUR
- 1,390 EUR x 1.0907 = 1,516.0730 - stored USD 1,516.07; reverse check 1,516.07 / 1.0907 = 1,389.9972 EUR
- 270 EUR x 1.0907 = 294.4890 - stored USD 294.49; reverse check 294.49 / 1.0907 = 270.0009 EUR
- 250 EUR x 1.0907 = 272.6750 - stored USD 272.68; reverse check 272.68 / 1.0907 = 250.0046 EUR
- 500 EUR x 1.0907 = 545.3500 - stored USD 545.35; reverse check 545.35 / 1.0907 = 500.0000 EUR
- 1,000 EUR x 1.0907 = 1,090.7000 - stored USD 1,090.70; reverse check 1,090.70 / 1.0907 = 1,000.0000 EUR

The reverse check returns the printed EUR amount within 0.0005 EUR for every row, so no figure is rounded into a different price.

## Notes

- All prices are printed Italian rates and are recorded as published; VAT is not added or removed. The 22% IVA question is carried on each priced record.
- No rate-derived estimate (`estimated_from_rate`) exists in this bundle, so no hourly multiplication is used.
- No price in the bundle exceeds USD 5,000: the highest is Palazzo Panisperna Piano Nobile at 2,090 EUR = USD 2,279.56.
