# Price evidence — Denver 2027 (USD only)

Access date **2026-12-02**. Every Denver operator quotes in US dollars, so this bundle has **no FX conversion and no FX file**. `estimated_cost_usd`, `cost_local_amount` and `hourly_rate_usd` / `hourly_rate_local` carry the same number throughout; `cost_local_currency` and `rate_currency` are `USD` on every priced record.

## How the stored number is derived

- **Hourly rate printed (8 records).** `cost_basis: estimated_from_rate`, `cost_rate_unit: hour`. The stored amount is the printed hourly rate × **8 hours** for the 09:00-17:00 fallback window, and the multiplication is written in `rate_estimate_note`. The 12-hour preferred window is never multiplied because no venue prints a 12-hour package price. Seven are Denver Parks recreation-centre rooms ($54 or $81/hour) and one is Thrive Cherry Creek ($100/hour).
- **Day or event price printed (9 records).** `cost_basis: published_rate` with `cost_rate_unit: day` or `event`. Where the page prints a rate matrix, the **weekday column matching the fallback window** is stored and the other columns are quoted in `evidence.observed_facts`; nothing is tax-adjusted in either direction.
- **No price printed (8 records).** `cost_basis: unknown`, `cost_rate_unit: unknown`, all cost fields null. Cost is never a tier gate.

## The priced set

| Room | Cluster | Stored price | Basis |
|---|---|---|---|
| History Colorado Center - Ballantine Classroom | CBD/16th Street | USD 550 printed (day) | weekday full day |
| History Colorado Center - 3rd Floor Boardroom | CBD/16th Street | USD 600 printed (day) | weekday full day |
| History Colorado Center - Martin Foundation Room | CBD/16th Street | USD 700 printed (day) | weekday full day |
| History Colorado Center - Cafe Rendezvous | CBD/16th Street | USD 800 printed (event) | weekday evening, 6-hour block |
| McNichols Building - Map Conference Room | CBD/16th Street | USD 750 printed (day) | 2024 full day, up to 10 hours |
| McNichols Building - Community Gallery | CBD/16th Street | USD 2,000 printed (event) | 2024 commercial rate, 10-hour block |
| RedLine Contemporary Art Center - Main Exhibition Space | RiNo | USD 3,500 printed (event) | per event |
| RedLine Contemporary Art Center - Project Space | RiNo | USD 1,800 printed (event) | per event |
| RedLine Contemporary Art Center - Reception Area | RiNo | USD 900 printed (event) | per event |
| Thrive Workplace Cherry Creek - Think Tank | Cherry Creek | USD 800 (USD 100/hr × 8h) | printed hourly |
| Highland Recreation Center - Ballroom | LoHi/Highland | USD 432 (USD 54/hr × 8h) | printed hourly |
| Glenarm Recreation Center - Multi-Purpose Room | Other neighbourhoods | USD 432 (USD 54/hr × 8h) | printed hourly |
| La Alma Recreation Center - Multi-Purpose Room | Other neighbourhoods | USD 432 (USD 54/hr × 8h) | printed hourly |
| Carla Madison Recreation Center - Multi-Purpose Room | Other neighbourhoods | USD 432 (USD 54/hr × 8h) | printed hourly |
| Scheitler Recreation Center - Ballroom | Other neighbourhoods | USD 432 (USD 54/hr × 8h) | printed hourly |
| Platt Park Recreation Center - Ballroom | Other neighbourhoods | USD 648 (USD 81/hr × 8h) | printed hourly |
| Barnum Recreation Center - Ballroom | Other neighbourhoods | USD 648 (USD 81/hr × 8h) | printed hourly |

Range: **USD 432** (five Denver Parks rooms at $54/hour × 8h) to **USD 3,500** (RedLine Main Exhibition Space, per event). **Nine** records sit at or under USD 650 for an eight-hour block: the five $432 Parks rooms, Ballantine at $550, the 3rd Floor Boardroom at $600, and Platt Park and Barnum at $648. **No record is over the USD 5,000 soft budget.**

## Price sources

- **Denver Parks & Recreation — Recreation Center Room Inventory** (`captures/dpr_room_inventory.pdf`, dated 1.29.26): hourly rates **$54** (Highland, Glenarm, La Alma, Carla Madison, Scheitler) and **$81** (Platt Park, Barnum), with maximum capacities. The rentals page (`captures/dpr_rec_rentals.html`) prints the catering, alcohol, equipment and after-hours staffing rules but no day rate.
- **History Colorado Center — Daytime and Evening Rates** (`captures/hc_daytime.pdf`): four daytime fee columns per room (weekday half day, weekday full day, weekend half day, weekend full day). Ballantine $350/$550/$250/$400; 3rd Floor Boardroom $350/$600/$250/$400; Martin Foundation $450/$700/$600/$850. Evening table: Cafe Rendezvous $800 weekday / $1050 Saturday / $650 Sunday. Daytime hire must conclude by 5:00 PM; evening hire is a 6-hour event plus set-up and tear-down.
- **McNichols Civic Center Building — Capacity and Rates** (`captures/mcnichols_rates.html`): headed '2024 Rental Rates' and 'last date of revision 4/5/24'. Map Conference Room $500 half day (up to 5 hours) / $750 full day (up to 10 hours); Community Gallery $2,000 commercial / $1,500 non-profit, based on a standard 10-hour block.
- **RedLine Contemporary Art Center — Event Rentals** (`captures/redline_rental.html`): Main Exhibition Space $3,500; Project Space $1,800 (Project Space + Patio $2,000); Reception Area $900.
- **Thrive Workplace Cherry Creek** (`captures/thrive_cc.html`): Think Tank $100/hr (32 person); Chat Room $75/hour (8 person); Speakeasy $25/hour (3 person). The page says a Training Room for 13-80 exists but prints no price for it.

## Declared pricing conflicts and limits

- **History Colorado is a day-type matrix, not a single rate.** The three daytime rooms store the weekday full-day column; the weekend full-day column is cheaper for Ballantine and the Boardroom ($400 each) and dearer for Martin ($850). Cafe Rendezvous stores the weekday evening column; Saturday prints $1,050 and Sunday $650. A weekend hire would therefore not match the stored figure for any of the four rooms.
- **McNichols rates are 2024 figures.** The page reserves the right to adjust them and no 2027 rate is printed; the records carry a final-quote question.
- **History Colorado fees are a search-indexed rate sheet with no revision date.** Non-profit, military and government discounts exist ('Ask your catering manager') and are not applied.
- **No price includes tax.** Colorado state sales tax (2.9%) and the Denver combined rate are not stated on any captured page; no tax is added or removed.
- **Hourly-to-day conversions are estimates.** The seven hourly records multiply the printed hourly rate by 8 and say so in `rate_estimate_note`; no hourly rate was converted silently.
