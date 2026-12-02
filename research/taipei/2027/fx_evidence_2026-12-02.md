# FX evidence — TWD to USD, 2026-12-02

Access date 2026-12-02.

## Rate used

- Pair: USD base, TWD quote.
- Rate: **1 USD = 32.903759 TWD** (so 1 TWD = 0.030392 USD).
- Source: open.er-api.com `v6/latest/USD`, response timestamp `Wed, 02 Dec 2026 00:02:32 +0000`.
- Capture: `captures/fx_erapi_usd_2026-12-02.json` (HTTP 200, 2,972 bytes; the file contains `"TWD":32.903759` and the `time_last_update_utc` line).

## Lanes attempted and refused

- Bank of Taiwan daily CSV (`https://rate.bot.com.tw/xrt/flcsv/0/day`) returned an anti-bot "Challenge Validation" HTML page, not a rate table; the response is saved as `captures/fx_bot_2026-12-02.csv` (HTTP 200, 1,921 bytes) and was **not** used.
- The ECB daily reference file does not publish TWD, so it cannot provide this pair.

## Conversion examples (printed TWD → USD)

- NT$1,250/hour → USD 37.99
- NT$1,750/hour → USD 53.19
- NT$1,880/hour → USD 57.14
- NT$3,000/hour → USD 91.17
- NT$7,000 per 4-hour session → USD 212.74
- NT$15,000 per 4-hour session → USD 455.87
- NT$19,000 per 4-hour session → USD 577.44
- NT$21,000 per full-day session → USD 638.22

Every `estimated_cost_usd` in `venues.raw.json` equals `cost_local_amount ÷ 32.903759`, rounded to two decimals; the local amount is the printed figure and `cost_rate_unit` names the unit.

## What this rate does not prove

The rate is a spot reference for the access date, not a 2027 forward rate or a card-settlement rate. A 2027 booking will settle at whatever rate applies then; the USD figures are for comparison inside this bundle only.
