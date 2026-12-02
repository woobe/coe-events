# FX evidence — Sydney 2027 bundle (accessed 2026-12-02)

Source: `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`, fetched 2026-12-02 with `curl`, saved as `captures/fx_ecb_2026-12-02.xml.html` (HTTP 200, 1,547 bytes; the file carries the ECB's XML body and is saved with an `.html` suffix only because the capture helper names by content type).

- Reference date printed in the XML: **2026-12-01** (the ECB publishes the previous business day's reference rates)
- EUR 1 = USD **1.0907**
- EUR 1 = AUD **1.6403**
- Derived AUD → USD rate: 1.0907 / 1.6403 = **USD 0.664939 per AUD**; recorded as **0.6649** for every conversion in this bundle.

Every USD figure in `venues.raw.json` is `round(AUD × 0.6649, 2)`. For `estimated_from_rate` records the USD total is `round(AUD total × 0.6649, 2)` and the stored `hourly_rate_usd` is that total divided by 8 hours, so `hourly_rate_usd × 8` reproduces the stored total exactly.

## Hand recomputations (eight printed figures)

```
AUD    405.00 (180 George Street, day rate)            × 0.6649 = USD   269.28
AUD    323.50 (Redfern Oval, day rate)                 × 0.6649 = USD   215.10
AUD    347.00 (Redfern Town Hall small hall, day rate) × 0.6649 = USD   230.72
AUD    996.00 (Treasury Room, 4-hour minimum)          × 0.6649 = USD   662.24
AUD  1,992.00 (Southern Function Room, 8 hours)        × 0.6649 = USD 1,324.48
AUD  3,448.00 (Marconi Room, 8 hours)                  × 0.6649 = USD 2,292.58
AUD  1,040.00 (NSCC Wattle, 8 hours: 260 + 6×130)      × 0.6649 = USD   691.50
AUD    520.00 (Kirribilli Gallery, 8 × $65)            × 0.6649 = USD   345.75
```

## Reverse checks

```
USD   269.28 ÷ 0.6649 = AUD   405.0   (record 405.00)   OK
USD   215.10 ÷ 0.6649 = AUD   323.5   (record 323.50)   OK
USD 2,292.58 ÷ 0.6649 = AUD 3,447.9   (record 3,448.00) OK
```

## Notes

- The ECB file lists AUD and USD against EUR on the same reference date, so no cross-rate through a third currency is needed.
- **GST is not added or removed.** Australian prices are quoted inclusive of 10% GST in consumer-facing material but the captured venue pages do not state whether GST is included, so every figure is recorded exactly as printed and a `final_quote` question is attached wherever the page is silent.
- **Bonds, insurance and public-liability fees are not folded into the room price.** City of Sydney pages print a $10 million public-liability requirement for commercial hirers; North Sydney Community Centre prints a $57 public-liability fee and a $150 refundable bond; Stanton Library prints a $20 million requirement or a $59.60 casual fee. Those are recorded in the records' questions, not in `cost_local_amount`.
- No per-person conference package is multiplied by 50 to fabricate a room price; Stone & Chalk's Tech Central spaces are `cost_basis: unknown` because the operator publishes no room rate.
