# FX evidence — Madrid 2027 research run

Access date **2026-12-01**. Source: European Central Bank euro foreign exchange reference rates, `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml`, captured at `captures/fx_ecb_2026-12-01.xml` (HTTP 200, 1,547 bytes).

## Basis

- The ECB feed's own date stamp: `<Cube time='2026-12-01'>`.
- **EUR 1 = USD 1.0907** — the only rate used in this bundle. No other currency is involved: Madrid venue prices are printed in EUR.
- Cross-check in the same feed: EUR 1 = GBP 0.83543, EUR 1 = CHF 0.9193, EUR 1 = SEK 11.1960. These are recorded only to show the feed is a full daily set; none is used in a calculation.

## Conversions used in `venues.raw.json` (hand recomputed)

| Room | Local amount | USD at 1.0907 |
|---|---|---|
| Aticco Workshop Teatro | 2,160 EUR | 2,355.91 USD |
| Aticco Conference Room | 3,600 EUR | 3,926.52 USD |
| Cink Aula 60 | 700 EUR | 763.49 USD |
| CN Lagasca | 380 EUR | 414.47 USD |
| Colegio Ágora | 400 EUR | 436.28 USD |
| CMI Sala 6 | 540 EUR | 588.98 USD |
| AIL auditorio | 1,995 EUR | 2,175.95 USD |
| CentroCentro Berlanga | 3,500 EUR | 3,817.45 USD |
| CentroCentro Gloria Fuertes | 1,200 EUR | 1,308.84 USD |
| CentroCentro Caja de Música | 6,300 EUR | 6,871.41 USD |
| Matadero El Taller | 2,400 EUR | 2,617.68 USD |
| UC3M Salón de Grados | 1,700 EUR | 1,854.19 USD |
| UC3M Aula Magna | 5,000 EUR | 5,453.50 USD |
| UC3M Padre Soler | 1,700 EUR | 1,854.19 USD |
| The Shed Jasper (2-hour block) | 158 EUR | 172.33 USD |
| Espacio Neutro Sala Blanca (8 h estimate) | 800 EUR | 872.56 USD |

## Reverse checks

- USD 5,000 soft budget ÷ 1.0907 = **EUR 4,584.21**, so a room printed above about EUR 4,584 is over budget before VAT. Three priced rooms cross that line (CentroCentro Caja de Música at 6,300; UC3M Aula Magna at 5,000; and, after the 50% Saturday surcharge, UC3M's 1,700 EUR rooms become 2,550 EUR and stay inside it).
- Espacio Neutro: 100 EUR/h × 1.0907 = **USD 109.07/h**, and × 8 hours = **USD 872.56**, matching the stored `estimated_cost_usd`.
- VAT is not removed or added anywhere. A 21% IVA adjustment is left to the quote: 380 EUR × 1.21 = 459.80 EUR gross for CN, which is why every priced record carries a final-quote question.

## Limits

- The ECB rate is a daily reference rate, not a payment rate; card and transfer spreads are not modelled.
- No 2027 rate exists and none is forecast here. Every USD figure is a 2026-12-01 research artifact.
