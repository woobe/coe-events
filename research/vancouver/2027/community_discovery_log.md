# Community discovery log — Vancouver 2027

Access date: 2026-12-01. Every record's `source_url` is the group's own Meetup or chapter page saved in `captures/`. Search results and Luma listings were used only to find candidates.

## Routes tried

- Meetup city and topic search: `site:meetup.com Vancouver AI meetup group`, `site:meetup.com Vancouver data science PyData meetup`, `site:meetup.com Vancouver web3 blockchain crypto meetup`.
- Luma city page `luma.com/vancouver` (fetched in full) — a live events feed, not a group directory. It surfaced Innovation UBC, Full Indie, Vancouver Design Leaders and other event organisers, but Luma events are not group pages with membership, so it was used for discovery only. None of its listings is cited.
- AI Tinkerers `aitinkerers.org/p/vancouver` (200) — the page is the global AI Tinkerers events feed with virtual-event cards; no Vancouver chapter venue, cadence or organiser roster could be read from it, so no record was written.
- Startup Grind `startupgrind.com/vancouver/` (200) — chapter page with a director and past event titles but no dates in the captured text; recorded as intermittent with a question.
- PyData global network page `meetup.com/pro/pydata/` — the Vancouver chapter slug could not be resolved.

## Meetup slugs that do not resolve

These returned "Group not found" (a ~55 KB Meetup shell) and were discarded:

- `meetup.com/pydatavancouver/`
- `meetup.com/pydata-vancouver/`
- `meetup.com/vancouver-ai-meetup/`
- `meetup.com/vanml/`
- `meetup.com/blockchain-vancouver/`
- `meetup.com/ethvancouver/`
- `meetup.com/vanpydata/` (the old PyData Vancouver slug; only an event URL survives in search)
- `meetup.com/vancouver-python/`

The bodies are saved as `comm_*.html` so the dead lookups are auditable.

## What the pages actually show

Most Vancouver meetup pages embed their next events server-side, so member counts and event cards could be read without JavaScript:

- **In-person and dated:** Ethereum Vancouver (weekly Thursdays, DCTRL, 2026-10-01..22), BTC VanCity (2026-05-14, 06-17, 08-23, 11-05 at Funk Coffee Bar), TruNorth AI (2026-12-09 onward at The Butcher & Bullock).
- **Online-only in the capture:** Vancouver AI Developer Group (4,016), Vancouver AI/ML/CV Meetup (560), Machine Learning Meetup Group (1,787), Vancouver Data Science and Big Data Meetup (3,533). These are graded intermittent and carry a question about in-person activity, per the digital-first rule.
- **Dormant:** Vancouver Azure Data & AI User Group (last 2025-03-04), Vancouver Cognitive AI & Data Science (last 2022), Bitcoin Vancouver (last 2022).

## Not carried

- **YVR Crypto** (3,057 members) is listed under Burnaby, not Vancouver, and its recent events are in Richmond and Burnaby; excluded to avoid cross-city leakage.
- **Tezos Vancouver** (150 members) prints 2027 dates at BREWHALL but no 2026 past event in the captured text, so its current in-person cadence is not evidenced; excluded rather than graded.
- **Vancouver On-Hands Blockchain Development Network** (18 members, two online events in 2025) — too small and not in-person.
- **Nerd Out About AI** (163 members, last event 2024) — dormant and superseded by TruNorth and AI Camp.
- **Vancouver AI & Startup Founders Society** (24 members, online every two weeks) — digital-only, small.

## Result

11 records: 2 active, 6 intermittent, 3 dormant; 11 of 11 carry a public contact route (the group's own Meetup or chapter page). No group publishes co-host or sponsorship language, so `cohost_open` is false on all eleven.
