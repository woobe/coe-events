# FX evidence — Raleigh–Durham 2027 (USD only)

Access date: **2026-12-14**.

Every venue price in this bundle is published in US dollars and is stored in USD. **No foreign-exchange conversion is used.** There is no local-currency amount other than USD, no rate, and no rounding step.

- `cost_local_currency` is `USD` wherever a price is known (12 of 28 records).
- `estimated_cost_usd` equals the printed USD amount for a published block, range low end or event price, and for hourly rates it is the printed USD hourly rate x 8 hours with the multiplication stated in `rate_estimate_note` (9 records).
- One record stores a sum of two printed figures: Rye Bar private dining, `3500 + 300 = 3800` USD (the printed "$3500 food and beverage purchase plus $300 room rental"); the arithmetic is stated in `evidence.observed_facts`.
- `hourly_rate_local` and `rate_currency` are populated only for the `estimated_from_rate` records, both in USD.

No ECB reference rate, no card rate and no aggregator conversion is used anywhere in this bundle. The absence of an FX file would also be correct for a USD city; this note exists so a reader can see the decision explicitly.