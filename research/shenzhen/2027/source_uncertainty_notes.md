# Source uncertainty notes (shenzhen-cn, run A, 2027)

Accessed on 2026-12-13.

## Registry

- The approved registry (references/school_holidays.json) carries exactly two China jurisdiction
  keys: `CN` and `CN:shanghai`. Keys were read from the registry, not invented.
- `CN` is the national public-holiday layer; it applies to Shenzhen and its 2027 rows are copied
  verbatim into holiday_2027.json.
- `CN:shanghai` is a school layer whose printed source_edition is 上海市教育委员会《上海市中小学
  2026学年校历》(沪教委基〔2026〕14号). Its remit is Shanghai municipal schools; it is not a
  Shenzhen row and is not copied as a school span. No `CN:shenzhen` or Guangdong row exists.
- Consequence: the 2027 Shenzhen school year is a declared gap (GAP-1). School-break spans are
  therefore absent rather than inferred from prose.

## Venue sources

- 会小二 (huixiaoer.com) hotel detail pages print room name, floor, dimensions, area, maximum
  capacity, per-layout capacities, meeting facilities, a 'from' reference price and an embedded
  subway_list JSON. The subway_list prints station name, coordinates, distance and address but
  NO line number, so transit.line is recorded 'not printed'.
- Two huixiaoer listings (hotel-86125119, hotel-86135721) returned '出错了'; they carry no room
  data and are excluded.
- 趣办会 (tetuijiudian.com) prints the same 'from' reference-price pattern with no unit.
- 深圳会展中心 (szcec.com) prints a room/capacity table with no prices.
- 前海国际会议中心 (qianhaiicc.com) prints venue-level room counts only; no per-room capacity.
- 17duu.com prints rates WITH units (元/天, 元/小时) but the listings are anonymous marketplace
  posts without a stable venue name; consulted, not carried.

## Geocoding

- Coordinates come from saved Photon (photon.komoot.io) responses under captures/geo/.
- %d of %d room records carry a sourced building-level pin. %d are unsourced: 深圳观澜格兰云天
  国际酒店 (saved response matched 深圳澔悦格兰云天国际酒店, 沙井街道) and 深圳深铁铂尔曼酒店
  (saved response matched the 深圳北 station). Their latitude/longitude are null.

## Photos

- Room images are gallery slots from each venue's own captured page. Every kept URL was fetched
  and its HTTP status and content type recorded before storage. %d rooms print no gallery image
  whose alt text names the room; no image is invented for them.

## Events

- Three mandated event sources are shells or challenges printing zero dated events (GAP-6).
- CITE 2027 (cite2027.com/en) is an organiser site printing 'Apr 9—11, 2027' and
  'Shenzhen Convention & Exhibition Center (Futian)'; carried in calendar_conflicts.json.
- No 2027 date is recommended anywhere in this bundle.
