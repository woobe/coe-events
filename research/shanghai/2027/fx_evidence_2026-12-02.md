# FX evidence — CNY to USD, 2026-12-02

## Rate used

- Pair: USD/CNY (converted to CNY per USD)
- Rate: **6.677358 CNY per USD**
- Reference date: **2026-12-02** (response timestamp `Wed, 02 Dec 2026 00:02:32 +0000`)
- Source: `https://open.er-api.com/v6/latest/USD`
- Capture: `captures/open-er-api-com-v6-latest-USD-55b7580a.html`
- Access date: 2026-12-02

## Conversion

USD = printed CNY ÷ 6.677358

Examples used in the bundle:

- CNY 6,000 ÷ 6.677358 = **USD 898.56** (Hualuxe 至尊厅, 113 m²; unit not printed)
- CNY 35,000 ÷ 6.677358 = **USD 5,241.59** (Hualuxe 贵宾厅, 148 m²; unit not printed)
- CNY 40,000 ÷ 6.677358 = **USD 5,990.39** (Hualuxe 衡山厅, 368 m²; unit not printed)
- CNY 100,000 ÷ 6.677358 = **USD 14,975.98** (Hualuxe 宴会厅, 425 m²; unit not printed)

Only these four printed CNY figures exist in the bundle. Because the page never prints
a hire unit (hour, day or event), schema 2.4 does not allow them to be recorded as
published rates: all 28 venue records carry `estimated_cost_usd: null` and
`cost_basis: unknown`, and the four figures are kept under `evidence.price` with the
conversion above.

## Caveats

- The rate is a single mid-market snapshot, not a card or invoice rate.
- The Hualuxe page says the printed figures are "起" (from) and that prices vary with
  season, market and environment; they are not 2027 quotes.
- The printed unit is unknown, so the USD figures are conversions of an un-united
  amount and must not be read as per-day or per-event costs.
- No captured page states whether the printed rate includes tax or the service charge
  that Shanghai hotels commonly add; every record carries a tax/service question.
