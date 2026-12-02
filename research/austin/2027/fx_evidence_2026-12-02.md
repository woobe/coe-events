# FX evidence — Austin 2027 (USD only)

Access date: **2026-12-02**.

Every venue price in this bundle is published in US dollars and is stored in USD. **No foreign-exchange conversion is used.** There is no local-currency amount, no rate, and no rounding step.

- `cost_local_currency` is `USD` wherever a price is known.
- `estimated_cost_usd` equals the printed USD amount for a published block, day or event price.
- For hourly rates, `estimated_cost_usd` is the printed USD hourly rate x 8 hours, with the multiplication stated in `rate_estimate_note`.
- `hourly_rate_local` and `rate_currency` are populated only for the `estimated_from_rate` records, both in USD.

No ECB reference rate, no card rate and no aggregator conversion is used anywhere in this bundle. The absence of an FX file would also be correct for a USD city; this note exists so a reader can see the decision explicitly.
