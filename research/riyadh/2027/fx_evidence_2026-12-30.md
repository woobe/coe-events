# FX evidence — Riyadh 2027 (SAR), accessed 2026-12-30

Primary SAR rate source: `captures_src/fx_sar_erapi.json` from `https://open.er-api.com/v6/latest/SAR` (HTTP 200, 1,629 bytes, sha256 recorded in `fetchlog_all.json`).
- `result`: `success`
- `base_code`: `SAR`
- `time_last_update_utc`: `Wed, 30 Dec 2026 00:02:32 +0000`
- `time_next_update_utc`: `Thu, 31 Dec 2026 00:21:02 +0000`
- `rates.USD`: `0.266667` (1 SAR = 0.266667 USD; equivalently 1 USD = 3.75 SAR)
- `rates.EUR`: `0.25037`

Cross-check source: `captures_src/fx_ecb_latest.xml` from `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml` (HTTP 200, 1,546 bytes).
- `<Cube time='2026-12-29'>` prints `<Cube currency='USD' rate='1.0662'/>` and 30 other currency rows.
- No SAR row is printed by ECB, so the SAR conversion uses the ER-API rate above, not an inferred ECB cross-rate.

Conversion rule used across `venues.raw.json`: every `estimated_cost_usd` equals `cost_local_amount * 0.266667`, rounded half-up to two decimals; the printed SAR figure and its exact unit (`hour`, `day`, or `event` for minimum spend / delegate packages) are preserved in `cost_local_amount` and `cost_rate_unit`, with the printed wording in `evidence.research_fields.price_what_it_pays_for`. No hourly rate is inferred from a day/minimum-spend price, and no "from" price is treated as a final quote.

Soft budget: USD 5,000 (`city_input.json`). 22 of 26 rooms print an explicit SAR figure and 2 more (Attnd Royal1/Royal2) print "4,500 / day" with no currency symbol (SAR inferred from Saudi context and flagged for confirmation); 1 of the 24 priced rooms exceeds USD 5,000 (`kafd_exhibition`, SAR 20,000 minimum spend = USD 5,333.34). 2 rooms print no price (`marriott_dq_alrimth`, `marriott_dq_alnafil`). Printed converted values range from USD 80.00 (SAR 300 / hour, `makanat_sard`) to USD 5,333.34 (SAR 20,000 / minimum spend, `kafd_exhibition`), across incompatible units; no hourly-equivalent or total-event cost is asserted where the capture does not print one.
