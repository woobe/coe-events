# FX evidence — Prague 2027

- **Pair:** CZK per USD
- **Rate used:** 22.400 CZK = 1 USD
- **Reference date:** 2026-12-02
- **Source:** Czech National Bank, central bank exchange rate fixing, daily file for 02 Dec 2026 (#231), saved as `captures/fx_cnb.txt` / `.html`
- **URL:** https://www.cnb.cz/en/financial-markets/foreign-exchange-market/central-bank-exchange-rate-fixing/central-bank-exchange-rate-fixing/daily.txt?date=02.12.2026

## What the saved file prints

- Header: `02 Dec 2026 #231`
- `USA|dollar|1|USD|22.400`
- `EMU|euro|1|EUR|24.335`

## How the conversion is applied

- Every CZK figure in `venues.raw.json` is the printed operator figure in `hourly_rate_local` or `cost_local_amount`; the currency is `CZK`.
- Where a page prints an hourly rate, `estimated_cost_usd` is `round(round(CZK_per_hour / 22.400, 2) * 8, 2)` for the 8-hour fallback window. The multiplication is stated in `rate_estimate_note` and `cost_basis` is `estimated_from_rate`.
- Where a page prints a package (Truhlárna: 30,000 CZK for eight hours), `estimated_cost_usd` is the printed package divided by 22.400 and `cost_basis` is `published_rate`.
- No figure is adjusted for VAT, service charge or deposit. Czech pages in this set print prices `bez DPH` (excluding VAT) unless stated; the final_quote question on every record asks for the all-in figure.
- No 2027 date is selected, so no forward FX rate is assumed; the research-date rate is the only rate applied.
