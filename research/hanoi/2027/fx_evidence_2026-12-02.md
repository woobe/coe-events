# FX evidence — VND to USD, 2026-12-02

Every venue price in this bundle is a printed Vietnamese-dong figure. This file records the rate used, its date and its source, and the hand recomputation.

## Why not the ECB

The ECB daily reference file (`captures/fx_ecb_2026-12-02.xml`) was captured. It lists 30 currencies and **VND is not one of them** (grep for `VND` in the saved file returns no match). The ECB cross-rate method used for AUD/EUR cities cannot produce a VND rate, and no ECB-derived figure is claimed here.

## Rate used

Captured from Vietcombank's public exchange-rate XML on **2026-12-02** (`captures/fx_vietcombank_2026-12-02.xml`):

```
DateTime: 12/2/2026 7:21:47 PM   (2 December 2026, Vietnam time)
USD: Buy 25,960.00 | Transfer 25,990.00 | Sell 26,370.00 VND per USD
```

The conversion uses the **transfer rate, 25,990 VND per USD**, as the mid-point of the printed buy/transfer/sell band. So:

- `1 VND = 1 / 25,990 = 0.0000384763 USD`
- `1 USD = 25,990 VND`

The State Bank of Vietnam central-rate page was not used in this bundle; the Vietcombank rate is a published commercial-bank rate, not a central-bank rate, and the buy/sell band is preserved so a reader can see the spread.

## Hand recomputation

The only converted figures in the bundle are the four Toong event-venue floors:

```
VND 1,200,000 /hour  ->  1,200,000 / 25,990 = 46.1716 USD per hour
                         46.1716 x 8 hours  = 369.37 USD
8-hour printed basis ->  1,200,000 x 8 = VND 9,600,000 stored as cost_local_amount
```

Band check: at the bank's **buy** rate (25,960) VND 9,600,000 is USD 369.80; at the **sell** rate (26,370) it is USD 364.05. The stored USD value uses the transfer rate and is inside that printed band.

## Convention

- `cost_local_amount` / `cost_local_currency` hold the printed VND figure; for the four Toong records that is the eight-hour product of the printed hourly floor (VND 9,600,000), with the printed hourly rate kept in `hourly_rate_local`.
- `estimated_cost_usd` is that figure converted at 25,990 (round-half-up to 2 dp).
- Hourly rates are multiplied by 8 for the 09:00-17:00 fallback and stored as `estimated_from_rate`.
- No figure is adjusted for VAT or service charge. Where a page prints a surcharge (Vplace: 150% of the printed figure on public holidays and Tết, VND 500,000 per session on compensatory days), the record says so and asks for a written quote.
- Unpriced records (20 of 24) carry no conversion at all; their printed reference figures are kept in `evidence.observed_facts` as text.
