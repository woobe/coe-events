# FX evidence — Stockholm 2027 bundle (accessed 2026-12-01)

Source: `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`, fetched 2026-12-01 with `curl`, saved as `captures/fx_ecb_2026-12-01.xml` (HTTP 200, 1,547 bytes).

- Reference date printed in the XML: **2026-11-30**
- EUR 1 = USD **1.0894**
- EUR 1 = SEK **11.2320**
- Derived SEK → USD rate: 1.0894 / 11.2320 = **USD 0.096990 per SEK** (five significant figures; the ratio is 0.0969896... and 0.09699 reproduces the EUR cross to four decimals)

Every USD figure in `venues.raw.json` is `round(SEK × 0.09699, 2)`.

## Hand recomputations (ten printed figures)

```
SEK  9,900 × 0.09699 = USD   960.20   SIS Svartz / Bruhn (heldag)
SEK 10,000 × 0.09699 = USD   969.90   SIS Nobel (heldag)
SEK 18,000 × 0.09699 = USD 1,745.82   SIS Svartz + Bruhn (heldag)
SEK 32,900 × 0.09699 = USD 3,190.97   7A Aulan ("From 32 900 kr")
SEK  9,790 × 0.09699 = USD   949.53   Sjöfartshuset Skeppsbrorummet (weekend full day)
SEK 11,790 × 0.09699 = USD 1,143.51   Sjöfartshuset Strömsalongen (weekend full day)
SEK 10,790 × 0.09699 = USD 1,046.52   Sjöfartshuset Strömsalongen (weekday full day, not carried as the record price)
SEK 17,600 × 0.09699 = USD 1,707.02   SNS Stor konferenssal (heldag)
SEK 14,300 × 0.09699 = USD 1,386.96   SNS Loungen (heldag)
SEK 16,000 × 0.09699 = USD 1,551.84   Cecil Ivar ("Pris från 16.000 kr")
```

## Reverse checks

```
USD   960.20 ÷ 0.09699 = SEK  9,900.2   (record 9,900)   OK
USD   949.53 ÷ 0.09699 = SEK  9,789.9   (record 9,790)   OK
USD 3,190.97 ÷ 0.09699 = SEK 32,901.8   (record 32,900)  OK
```

## Notes

- The ECB file lists SEK and USD against EUR on the same reference date, so no cross-rate chain through a third currency is needed.
- No VAT conversion is applied. Swedish prices are recorded exactly as printed; whether a figure is ex or incl. 25% VAT is stated per record and is an open question wherever the page does not say.
- Per-person conference packages (the Swedish hotel norm) are **not** multiplied by 50 to fabricate a room price; those rooms carry `cost_basis: unknown` with a confirm-cost question.
