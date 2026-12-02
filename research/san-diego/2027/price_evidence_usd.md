# Price evidence — San Diego 2027 (USD only)

Access date **2026-12-02**. San Diego operators quote in US dollars, so this bundle has **no FX conversion and no FX file**. `estimated_cost_usd`, `cost_local_amount` and `hourly_rate_usd` / `hourly_rate_local` carry the same number throughout; `cost_local_currency` and `rate_currency` are `USD` on every priced record.

## How the stored number is derived

- **Hourly rate printed (8 records).** `cost_basis: estimated_from_rate`, `cost_rate_unit: hour`. The stored amount is the printed hourly rate × **8 hours** for the 09:00-17:00 fallback window, and the multiplication is written in `rate_estimate_note`. The 12-hour preferred window is never multiplied because no venue prints a 12-hour package price.
- **Day, event, package or 50-guest range printed (13 records).** `cost_basis: published_rate` with `cost_rate_unit: event`. Where the page prints a range, the **upper bound** is stored and the range is quoted verbatim in `evidence.observed_facts`. Nothing is tax-adjusted in either direction.
- **No price printed (9 records).** `cost_basis: unknown`, `cost_rate_unit: unknown`, all cost fields null, and a soft `cost_unknown` question. Cost is never a tier gate.

## The priced set

| Room | Cluster | Stored price |
|---|---|---|
| Balboa Park Club — Ballroom | Balboa Park | USD 4448 (USD 556/hr x 8h) |
| Balboa Park Club — Santa Fe Room | Balboa Park | USD 1176 (USD 147/hr x 8h) |
| Casa del Prado — Majorca Room 101 | Balboa Park | USD 2352 (USD 294/hr x 8h) |
| Recital Hall, Balboa Park | Balboa Park | USD 3496 (USD 437/hr x 8h) |
| Andaz San Diego — Gallery | Downtown/Gaslamp | USD 6750 printed (event) |
| Downtown Works — Meeting Room | Downtown/Gaslamp | USD 1600 printed (event) |
| IQ SmartCenter — Meeting Room | Downtown/Gaslamp | USD 840 (USD 105/hr x 8h) |
| San Diego Central Library — Mary Hollis Clark Conference Center | Downtown/Gaslamp | USD 584 (USD 73/hr x 8h) |
| San Diego Central Library — Neil Morgan Auditorium | Downtown/Gaslamp | USD 4080 (USD 510/hr x 8h) |
| San Diego Central Library — Shiley Special Events Suite | Downtown/Gaslamp | USD 5800 (USD 725/hr x 8h) |
| University Club San Diego — Club Room | Downtown/Gaslamp | USD 10000 printed (event) |
| Dance Headquarters — Main Hall | Kearny Mesa/Mission Valley | USD 2800 printed (event) |
| Handlery Hotel San Diego — Event Room | Kearny Mesa/Mission Valley | USD 4600 printed (event) |
| Myst Hall @ Encore Event Center | Kearny Mesa/Mission Valley | USD 1350 printed (event) |
| Riverwalk Golf Club — Ballroom | Kearny Mesa/Mission Valley | USD 6750 printed (event) |
| The Loft @ Spark Studio Soundstages | Kearny Mesa/Mission Valley | USD 3950 printed (event) |
| Courtyard San Diego Downtown/Little Italy — Meeting Room | Little Italy/Waterfront | USD 2750 printed (event) |
| Hampton Inn San Diego Downtown — Meeting Room | Little Italy/Waterfront | USD 700 printed (event) |
| InterContinental San Diego — Ballroom | Little Italy/Waterfront | USD 8000 printed (event) |
| Porto Vista Hotel — Ballroom | Little Italy/Waterfront | USD 1150 printed (event) |
| Mission Hills Venue — Main Space | North Park/Hillcrest | USD 4000 printed (event) |

Range: **USD 584** (Mary Hollis Clark Conference Center) to **USD 10,000** (University Club San Diego). Five stored amounts exceed the USD 5,000 soft budget: Andaz 6,750, InterContinental 8,000, University Club 10,000, Riverwalk 6,750 and the Shiley Special Events Suite 5,800.

## Price sources

- **City of San Diego Parks and Recreation fee and deposit schedule** (`captures/parks_fee_schedule.pdf`, effective 1 March 2026, updated 1 July 2026): commercial Meeting Room/Activity Room $99/hr; Casa del Prado Room 101/207 and dance studios $294/hr; Casa del Prado smaller rooms $127/hr; Balboa Park Club Ballroom $556/hr and Santa Fe Room $147/hr; War Memorial Auditorium $437/hr and Meeting Rooms 2 & 3 $127/hr; Recital Hall $437/hr. Prices carry a 3-hour minimum.
- **San Diego Public Library special-event fee schedule** (`captures/library_meeting_policy.pdf`, page 6): 4-hour and 1-hour commercial and non-profit rates for the Neil Morgan Auditorium ($2,040 / $510), Mary Hollis Clark Conference Center ($292 / $73) and Shiley Special Events Suite ($2,900 / $725). The hourly commercial rate is the one multiplied.
- **Eventective San Diego listing pages** (22 records): a 50-guest or per-meeting range per venue, stored at its upper bound.

## Declared pricing conflicts

- **Porto Vista Hotel** prints "$1,150 to $900,000 for 50 Guests". The upper bound is a data error; only USD 1,150 is stored.
- **Handlery Hotel**: the directory card prints "$900 to $1,950 for 50 People" while the detail page prints "$3,700 to $4,600 for 50 Guests". The detail-page figure is stored.
- **The Loft @ Spark**: card "$1,400 to $3,750 / Meeting", detail "$2,450 to $3,950 / Event". The detail figure is stored.
- **Mission Hills Venue**: card "$596 to $3,500 / Meeting", detail "$1,500 to $4,000 / Wedding". The detail figure is stored.
- **San Diego Public Library page vs Eventective**: the library lists the Neil Morgan Auditorium at 300 seats, the Conference Center at 46 and the Shiley Suite at 500. Eventective lists the Central Library at 216 with no room breakdown, so the library's own table is used.
