# Venue discovery log — Seattle 2027 (Run A, accessed 2026-12-01)

Work root `/home/joe/repo_dev/coe-events`; research only — no store, page, render, publish, git or memory-bank change. Every fetch was `curl -L` with a desktop browser user agent; captures are in `captures/`.

## Platform lane

`venue_platform_instructions.py --city seattle-wa-us` returns **`error: unknown city 'seattle-wa-us'`** — Seattle has no row in `references/cities.json` (it is one of the ten new cities, not one of the 14 live stores). Per the skill's fallback rule the exact note is:

> No active platform coverage in registry; standard web discovery used.

No Peerspace, Tagvenue, Eventective or Venue Report listing is cited anywhere in this bundle. Nothing was recorded from an aggregator.

## Source-led sweep (what was opened, in order)

1. **Seattle Public Library — Central Library.** Three pages: rates and usage, room capacity and photos, catering information. Yielded the three priced downtown rooms and the alcohol/catering rules. The two SPL pages disagree on two capacities (see below).
2. **Seattle Parks and Recreation — community centres.** The capacity table page, the 2025-2026 fee schedule PDF, and the individual centre pages for hours and addresses. Yielded the Class A/Class C room rates, the alcohol fee and the Saturday hours for six rooms. Miller's own page closes the building at weekends.
3. **Seattle Parks — indoor event buildings.** The 15-page Indoor Facility Rentals brochure gave capacities, hourly rates, staff fees, alcohol fees and printed 06:00-21:30/22:00/23:00 windows for the bathhouses and shelter houses. Three are recorded.
4. **Town Hall Seattle.** Rental page, Mehdi Reading Room page, public transit page. Room capacity and AV are published; the rate is not.
5. **Block 41.** One page; three spaces with capacities, no rate.
6. **Theatre Off Jackson.** One page with a rate table and the notice that rentals are paused.
7. **MOHAI.** Host-an-event page: capacities, the locked caterer list, the daytime/evening split. No rate.
8. **Fremont Abbey.** Rent page: both rooms, capacity, AV, kitchen, alcohol wording. No rate.
9. **Phinney Neighborhood Association.** Classroom rentals page: Room 7 capacity, rate band and Saturday hours.
10. **University Heights Center.** Auditorium page: capacity, weekend rate, Saturday 09:00-16:00, and a named light-rail station.
11. **Meydenbauer Center (Bellevue).** Meeting-room page: nine spaces by square footage and classroom capacity. No rate. Bellevue is optional in the brief and this is the only Bellevue operator recorded.

## Opened and rejected, or blocked

- `spl.org .../branch-meeting-and-study-rooms` — branch rooms are free and up to 100 people, but no branch prints a room-level capacity, so no branch room is recorded.
- `seattlecenter.com/rentals` — every rate is by booking request; no printed price, so Seattle Center rooms are not recorded.
- `thepioneercollective.com/meeting-rooms` — the largest room is 40 people and locations are members-only at weekends.
- `withinsodo.com` — no capacity or price printed.
- `impact-hub-seattle.square.site` — Square Online page renders client-side; the local headless Chromium crashed (`core dumped`) and the captured HTML carries no text.
- `thecloudroom.com` — 114-byte response, no content.
- `hugohouse.org/rentals` — HTTP 403.
- `fremontfoundry.com` — Cloudflare challenge (HTTP 403).
- `kcls.org` meeting rooms — HTTP 202 with an empty body; no Bellevue library room recorded.
- `historicseattle.org` Good Shepherd Center — both URL guesses returned 404; not pursued further.
- `mul`/`meydenbauer.com/rentals` — 404; the working page is `/meeting-rooms/`.
- `mohai.org/rentals` and `/venue-rentals` — 404; the working page is `/support/host-an-event/`.

## Conflicts carried, not resolved

- **SPL Auditorium**: rates page capacity **275**; capacity page maximum **362**.
- **SPL Level 4 Meeting Room 1**: rates page **200**; capacity page **160** (theatre style 160, hollow square 52, classroom 70).
- **SPL Level 4 Meeting Room 2**: rates page **75**; capacity page **60**.

In each case the lower printed figure is recorded and the pair is a verification question.

## Closed venues

None found. Theatre Off Jackson prints "We are currently putting a pause on our rentals program" — a paused programme, not a closed venue, so it stays in `venues.raw.json` as a lead and `venues.closed.json` is empty.

## Discovery surfaces that never became evidence

Web search was used only to find operator URLs. No search snippet, directory page or aggregator listing appears as a record's `source_url`.
