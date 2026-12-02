# FX evidence — Toronto 2027 (CAD to USD)

Access date: **2026-12-02**. Source: European Central Bank, `eurofxref-hist-90d.xml`, captured as `captures/ecb_2026-12-01.xml` (HTTP 200, 69,490 bytes).

## The printed rates

The ECB daily reference rates for **2026-12-01** print:

```
EUR 1 = USD 1.0907
EUR 1 = CAD 1.5550
```

## The cross-rate

```
USD 1 = CAD 1.5550 / 1.0907 = 1.425690 CAD
CAD 1 = USD 1.0907 / 1.5550 = 0.701415 USD
```

Every `estimated_cost_usd` in `venues.raw.json` is `round(CAD x 0.701415, 2)` for a printed day/event/package amount; for the eight hourly records the USD hourly rate is rounded first and then multiplied by 8 (`round(round(CAD_per_hour x 0.701415, 2) x 8, 2)`), which is the same method the scorer's rate-product check verifies.

## Hand recomputations against the stored JSON

- 200 CAD (day, 7 h rehearsal) → 140.28 USD — Theatre Passe Muraille Backspace
- 320 CAD (40/hr x 8) → 224.48 USD — TacoTaco
- 720 CAD (90/hr x 8) → 505.04 USD — Address Venue
- 800 CAD (100/hr x 8) → 561.12 USD — Legends Lounge
- 1024 CAD (128/hr x 8) → 718.24 USD — OEB Liberty Village
- 1200 CAD (day) → 841.70 USD — St. Lawrence Hall East Room
- 1200 CAD (150/hr x 8) → 841.68 USD — Bellwoods Kitchen Studio
- 1350 CAD (session) → 946.91 USD — Holiday Inn Wellesley Room
- 1489 CAD (day) → 1044.41 USD — Startuptive
- 1500 CAD (day) → 1052.12 USD — St. Lawrence Hall Room C
- 2000 CAD (session) → 1402.83 USD — SoHo Greenwich and Tribeca
- 2320 CAD (290/hr x 8) → 1627.28 USD — CSI Atrium
- 2500 CAD (day) → 1753.54 USD — The Social 460 Grand Hall
- 2800 CAD (full day) → 1963.96 USD — St. Lawrence Hall Great Hall
- 3120 CAD (390/hr x 8) → 2188.40 USD — CSI Suite 101 and Lounge
- 4300 CAD (full day package) → 3016.08 USD — St. Lawrence Hall Third Floor Package
- 5500 CAD (weekly package) → 3857.78 USD — Theatre Passe Muraille Mainspace

The recomputation command used was:

```
jq -r '.[] | [.name, .cost_local_amount, .estimated_cost_usd] | @tsv' research/toronto/2027/venues.raw.json
```

and each row was checked against `CAD x 0.701415` to two decimal places.

## What the rate does not mean

- No figure is adjusted for HST in either direction. Tagvenue listings say "All prices include sales tax"; Toronto.ca tables do not say.
- The CAD 5,500 Theatre Passe Muraille figure is a **week**, not a day: it is stored as a package and described as such wherever it appears.
- The provisional USD values are for scoring only. A booking quote in CAD is the operative number.
