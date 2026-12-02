# FX evidence — Bucharest 2027

- **Pairs:** RON per USD and RON per EUR
- **Rates used:** 1 EUR = 5.3379 RON; 1 EUR = 1.0856 USD
- **Derived:** 1 USD = 4.917004 RON; 1 RON = 0.2033758594 USD
- **Reference date:** 2026-12-02
- **Source:** European Central Bank, euro foreign exchange reference rates, daily file for 02 Dec 2026, saved as `captures/fx_ecb.xml`
- **URL:** https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml

## What the saved file prints

- Header date attribute: `time='2026-12-02'`
- `currency='USD' rate='1.0856'`
- `currency='RON' rate='5.3379'`

The Banca Națională a României daily XML endpoint (`nbrfxrates.xml`) served an HTML page rather than XML from the curation host on the access date, so the ECB file is the saved rate source. Both currencies are quoted against the euro in the same file, so the RON/USD cross-rate is derived rather than mixed across sources.

## How the conversion is applied

- Every RON figure in `venues.raw.json` is the printed operator figure in `cost_local_amount` or `hourly_rate_local`, with `cost_local_currency` or `rate_currency` set to RON.
- Every EUR figure is kept as printed with the currency set to EUR; the Commons Unirii rooms print 120 EUR/hour, so `estimated_cost_usd` uses 1.0856 USD per EUR.
- Where a page prints an hourly rate, `estimated_cost_usd` is `round(round(amount_in_usd_per_hour, 2) * 8, 2)` for the 8-hour fallback window. The multiplication is stated in `rate_estimate_note` and `cost_basis` is `estimated_from_rate`.
- Where a page prints a day band, an interval price or a per-person package, `estimated_cost_usd` is the printed (or stated-derivation) local amount converted once; `cost_basis` is `published_rate` and no multiplication is applied.
- No figure is adjusted for VAT, service charge or deposit. AMBIANCE prints that its prices exclude 11% VAT; ARCUB's band is a pre-VAT municipal tariff. The final_quote question on every record asks for the all-in figure.
- No 2027 date is selected, so no forward FX rate is assumed; the research-date rate is the only rate applied.

## Worked examples

- ARCUB Sala Mare: 500 lei/day floor × 0.2033758594 = **USD 101.69**.
- Education Point Sala E: 750 lei for the 09:00–17:30 interval × 0.2033758594 = **USD 152.53**.
- Commons Unirii The Studio: 120 EUR/hour × 1.0856 = **USD 130.27/hour**, × 8 = **USD 1,042.16**.
- AMBIANCE: 30 lei/person × 50 people = 1,500 lei × 0.2033758594 = **USD 305.06** before 11% VAT.
