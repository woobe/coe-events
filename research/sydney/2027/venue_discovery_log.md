# Venue discovery log — Sydney 2027

Access date 2026-12-02. Work root `~/repo_dev/coe-events`, research files only: no store, no page render, no publish, no git, no registry edit, no `memory_bank.md` edit.

## Platform lane

The deterministic helper was run first, as the skill requires:

```
python3 ~/.hermes/skills/plan-event/scripts/venue_platform_instructions.py \
  --registry ~/.hermes/skills/plan-event/references/venue_platforms.json \
  --cities ~/.hermes/skills/plan-event/references/cities.json --city sydney-au
error: unknown city 'sydney-au'; the city must be an existing cities.json slug or alias
```

Sydney has no registry stub and the venue-platform registry's three platforms (Giggster, Space Cloud, Tagvenue) declare coverage only for Boston and New York, so the recorded note is: **No active platform coverage in registry; standard web discovery used.**

Tagvenue does carry Sydney listings (seen in search results, for example Aerial Function Centre at $3,740 minimum spend per day). They are **not** used as a record source: the skill's boundary is that a directory or marketplace listing never replaces the operator's own claim-bearing page, and the operator page for Aerial prints food-and-beverage packages only, no room rate. The Aerial records are therefore not scored at all.

## Query enumeration (14 web queries)

1. `City of Sydney community venues hire fees hourly rate 2026 PDF` — surfaced the City's fee-waiver page, a community venue hire support form, a Central Coast Council fees PDF and two unrelated venue pages. Led to the City's own `hireable-indoor-spaces` index.
2. `cityofsydney.nsw.gov.au community venues hire fees "per hour" Reginald Murphy Ultimo Community Centre` — confirmed the room URLs (`/hireable-indoor-spaces/<room>`) which the City prints with hourly and day rates.
3. `State Library of NSW room hire fees Macquarie Room price` — surfaced the SLNSW 2027 venue hire information kit PDF. Every fetch returned HTTP 202, and the reader returned 403; the lane is recorded as blocked and no SLNSW record is asserted.
4. `North Sydney Council community venue hire fees room hire rate per hour 2026` — surfaced the North Sydney Council directory and North Sydney Community Centre's venue-hire pages.
5. `Stanton Library meeting room hire North Sydney fees capacity` — surfaced the Stanton Library conference room directory record and the council's library fees page (the two disagree on the rate; see the uncertainty notes).
6. `"North Sydney" council "meeting room" hire "per hour" Kirribilli Neighbourhood Centre venue hire fees` — surfaced the Geddes Meeting Room (15 people, too small), the Crows Nest Centre rate card and Kirribilli Neighbourhood Centre's package page.
7. `Sydney Startup Hub event space hire price per hour 11 York Street` — surfaced Stone & Chalk's event guide PDF with indicative prices for rooms at 11 York Street.
8. `Fishburners Sydney event space hire rates per hour capacity 11 York Street` — the operator's pricing page carries membership tiers only, no event-space rate; no Fishburners record is asserted.
9. `UTS venue hire conference room rates Sydney Ultimo "per day"` — UTS's venue-hire URL 404s and the library booking guidelines cover only UTS staff and students; no UTS record is asserted.
10. `Sydney Startup Hub closing 2026 Stone and Chalk 11 York Street farewell` — established that the hub closed in August 2025 and Stone & Chalk moved to Tech Central. This converted four planned CBD records into a closed record and produced the live Tech Central record.
11. `Aerial Function Centre Ultimo venue hire rates meeting room price` — operator prints F&B packages only; excluded.
12. `Kirribilli Neighbourhood Centre venue hire rates hall capacity per hour` — surfaced the packages page used for the Gallery Room record.
13. `North Sydney Council community venue hire fees room hire rate per hour 2026` (repeat, narrower) — confirmed no further North Sydney municipal room with a printed rate above 40 capacity.
14. `Liquor & Gaming NSW limited licence one-off event alcohol private function exempt catering licence` — surfaced the NSW limited licence – special event page and the Service NSW application page, both captured for the alcohol route.

## Surfaces swept

- **City of Sydney hireable indoor spaces** — 87 room pages indexed; 20 fetched (18 kept live, 2 kept as closed records). Every retained room prints an hourly and/or day rate on the room page itself, and most print an availability window; the four function rooms at Sydney Town Hall and Customs House (Treasury, Southern Function, Marconi and Barnet) print a rate but no hire window.
- **North Sydney Council** (directory records, library fees) and **North Sydney Community Centre** (product-category room pages with prices).
- **Crows Nest Centre** (rate card and transport page) — treated as the North Sydney LGA's second village cluster.
- **Kirribilli Neighbourhood Centre** (packages page).
- **Commercial / tech venues**: Stone & Chalk (Tech Central and the closed 11 York Street hub), Fishburners, Tank Stream Labs, Aerial UTS Function Centre, UTS — one live record (Tech Central) and one closed record (11 York Street).
- **State Library of NSW** and **Gartner** — blocked; declared.

## Why there is no fourth cluster

The brief allows a fourth cluster only when a strong venue justifies it. Crows Nest is a village inside the North Sydney LGA about 2.5 km from North Sydney station, so its three rooms are carried under **North Sydney** with the metro walk printed, rather than claimed as a separate cluster. No Alexandria, Zetland or Pyrmont room was retained: their printed capacities either sit far above 50 or their addresses fall outside the four named clusters.
