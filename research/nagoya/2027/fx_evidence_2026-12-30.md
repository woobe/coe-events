# FX evidence — Nagoya (nagoya-jp) 2027 research run

Access date **2026-12-30**. Currency **JPY**, soft budget **USD 5,000**, no date recommended.

## Source

- Publisher: European Central Bank, euro foreign exchange reference rates.
- Endpoint: `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`
- Saved capture: `captures_src/fx_ecb_latest.xml` (HTTP 200, 1,546 bytes).
- Reference date printed inside the file: `<Cube time='2026-12-29'>`.

## Rates used

- EUR 1 = **USD 1.0662**
- EUR 1 = **JPY 173.57**
- Derived cross rate: USD 1 = 173.57 / 1.0662 = **JPY 162.793097**
- Derived cross rate: 1 JPY = 1.0662 / 173.57 = **USD 0.0061427666** (displayed to 8 decimals as **0.00614277**)

Every `estimated_cost_usd` in `venues.raw.json` equals `cost_local_amount × (1.0662 / 173.57)`, rounded half-up to 2 decimals. No other rate is used anywhere in this bundle.

## Hourly-rate convention

For printed hourly rates (`cost_rate_unit: hour`), `cost_local_amount` is the printed hourly JPY figure multiplied by the 8-hour fallback window (`event_context.duration_hours = 8`, `reviewed-inputs.json`); the printed hourly figure is preserved in `evidence.research_fields.printed_hourly_rate_jpy` and in `price_what_it_pays_for`. This is a nominal 8-hour estimate, not an all-in quote, and not a 12-hour 09:00–21:00 quote. Day, package and 8-hour flat figures are converted as printed without an extra multiplier.

## Hand recomputations

1. TKP名古屋駅前カンファレンスセンター 5B: printed `￥12,900 ～ ￥18,800` per hour (minimum ¥12,900/h, 税抜). 8-hour nominal estimate = ¥12,900 × 8 = **JPY 103,200**; 103,200 × 0.00614277 = **USD 633.93**. Reverse check: 633.93 / 0.00614277 = 103,200.3 JPY (within 1 JPY).
2. アイミックレンタルスペース 上前津 4F ホール: printed `￥5,000／1時間（ご利用は2時間以上～）`. 8-hour nominal estimate = ¥5,000 × 8 = **JPY 40,000**; 40,000 × 0.00614277 = **USD 245.71**.
3. imy会議室 4階会議室: printed `基本料金（1h）` ¥6,600 (税込). 8-hour nominal estimate = ¥6,600 × 8 = **JPY 52,800**; 52,800 × 0.00614277 = **USD 324.34**.
4. 名古屋都市センター 第1会議室: printed `48,400` for 全日 (9:00–21:00), a daypart rate, not an hourly rate. **JPY 48,400** × 0.00614277 = **USD 297.31**.
5. 中日ホール＆カンファレンス Room 1: printed `料金：48,000円/3h～`, a 3-hour block rate, not an hourly rate. **JPY 48,000** × 0.0061427666 = **USD 294.85** for one printed block.
6. タイムオフィス名古屋 Time BC: printed `¥11,220/hour` for 54名; 8-hour nominal estimate = **JPY 89,760**; 89,760 × 0.0061427666 = 551.3746 → **USD 551.37** (half-up at full ECB cross-rate precision, used consistently across all 27 priced records; the 8-decimal display rate 0.00614277 is only for prose display).

## Unpriced record

- MIRAIE LEXT HOUSE NAGOYA: `cost_basis: unknown`, `cost_local_amount: null`, `estimated_cost_usd: null`; no printed rental price on the captured operator page (`captures/miraie_nagoya.html`) or the captured Kaijosearch 50 listing (`captures/kaijosearch50.html`).
