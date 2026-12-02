# FX evidence — VND to USD, 2026-12-02

Every venue price in this bundle is a printed Vietnamese-dong figure. This file records the rate used, its date and its source, and six hand recomputations.

## Why not the ECB

The ECB daily reference file (`captures/fx_ecb_2026-12-02.xml`) was captured first. Its reference date is **2026-12-01** and it lists 30 currencies; **VND is not one of them**. The ECB cross-rate method used for the AUD and EUR cities therefore cannot produce a VND rate, and no ECB-derived figure is claimed here.

## Rate used

Captured from Vietcombank's public exchange-rate XML on **2026-12-02** (`captures/fx_vietcombank_2026-12-02.xml`):

```
DateTime: 12/2/2026 5:53:26 PM   (2 December 2026, Vietnam time)
USD: Buy 25,960.00 | Transfer 25,990.00 | Sell 26,370.00 VND per USD
```

The conversion uses the **transfer rate, 25,990 VND per USD**, as the mid-point of the printed buy/transfer/sell band. So:

- `1 VND = 1 / 25,990 = 0.0000384763 USD`
- `1 USD = 25,990 VND`

The State Bank of Vietnam central-rate page was attempted and rejected by its web application firewall (`captures/fx_sbv_2026-12-02.html`, "Request Rejected"), so the SBV central rate is not used. The Vietcombank rate is a published commercial-bank rate, not a central-bank rate, and the buy/sell band is preserved so a reader can see the spread.

## Hand recomputations

| Printed VND | Computation | USD |
|---|---|---|
| 1,200,000 /hour | 1,200,000 / 25,990 | 46.1716 per hour; 369.37 for 8 hours |
| 1,500,000 /event | 1,500,000 / 25,990 | 57.71 |
| 2,000,000 /hour | 2,000,000 / 25,990 | 76.9527 per hour; 615.62 for 8 hours |
| 500,000 /hour | 500,000 / 25,990 | 19.2382 per hour; 153.91 for 8 hours |
| 9,600,000 /8-hour package | 9,600,000 / 25,990 | 369.37 |
| 16,000,000 /8 hours (W Signature floor) | 16,000,000 / 25,990 | 615.62 |

Band check: at the bank's **buy** rate (25,960) the VND 16,000,000 figure is USD 616.33; at the **sell** rate (26,370) it is USD 606.75. The stored USD values use the transfer rate and are therefore inside that printed band.

## Convention

- `cost_local_amount` / `cost_local_currency` hold the printed VND figure exactly as it appears on the page.
- `estimated_cost_usd` is that figure converted at 25,990 (round-half-up to 2 dp).
- Hourly rates are multiplied by 8 for the 09:00-17:00 fallback and stored as `estimated_from_rate`; per-event and per-day package rates are `published_rate`.
- No figure is adjusted for VAT or service charge. Where a page prints them (Sherwood: 5% service charge + 10% VAT), the record says so and asks for a written quote.
