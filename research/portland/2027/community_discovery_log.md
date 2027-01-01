# Portland 2027 — community discovery log

Access date 2026-12-13. Community captures under `captures/communities/`; event-source captures under `captures/discovery/`. Every fetch is logged in `captures/fetchlog_all.tsv`.

## Groups captured (12 records in `communities.raw.json`, all with a contact route)

1. **AI Portland** — aipdx.info + meetup.com/ai-portland. Active. Contact aipdx.info@gmail.com. Dated 2027 event: "Portland Needs More: Community Organizer Fair", Thu 2027-01-21, 6–8pm (venue "Upstart Collective" per aipdx.info / "Location not specified yet" per Meetup).
2. **AI Tinkerers Portland** — portland.aitinkerers.org. Active chapter of a 285-city network. Past events at Nedspace (closed Dec 1, 2026); no 2027 date. cohost_open (co-promote/partnership invitation printed).
3. **Portland AI/ML/Data Developer Group (AITTG Portland)** — meetup.com/aittg-portland. Active, 359 past events. Venues: Albina Library (205 NE Russell St), 1700 N Killingsworth, Cursor Coworking, PSU Business Accelerator (2828 SW Corbett Ave). cohost_open (co-promote/partnership invitation printed).
4. **Portland Python User Group** — meetup.com/pdxpython. Active, 368 past events, last Thursday monthly at US Bancorp Tower (111 SW 5th). Luma calendar published.
5. **Portland Data + AI Meetup (Databricks user group)** — usergroups.databricks.com. Active 2026 season (Feb 11, 2026). Beaverton City Library Meeting Room A (12375 SW 5th Street, Beaverton OR 97005). Organizer Mark Norland (Fisher Investments).
6. **Web3 Developer Meetup (Portland)** — luma.com/7ubrbgd8 + calagator.org/events/1250481958. Intermittent; launched April 2025; one captured edition Sun Apr 27, 2025 at Starbucks (1742 SW 6th Ave). Contact Adam@gear.foundation. Gear Protocol / Vara Network.
7. **Startup Grind Portland** — startupgrindportland.com. Active chapter; monthly fireside chats; "Joining is free"; PDX Technology Calendar subscription. No 2027 date or venue printed.
8. **Enterprise Blockchain Club** — enterpriseblockchain.club. **Unknown**: HTTP 522 empty body at access; "3rd Thursday at NedSpace" is a search snippet, not a captured fact.
9. **NedSpace** — nedspace.com. **Dormant/closed**: closed December 1, 2026 after 17 years; final event Fri Nov 27, 2026 5:00 PM; was home to 15+ meetup groups including AI Tinkerers Portland.
10. **Blockchain PDX** — meetup.com/blockchain-pdx. **Dormant** since Feb 8, 2020 (9 past events); Ethereum/blockchain technical meetup; venues PDX Code Guild (2828 SW Corbett Ave), 2429 SE 11th Ave.
11. **Web3Collab Portland** — meetup.com/portland-crypto-investors-meetup-group. **Unknown**: Meetup page returns "Group not found"; "2000+ members in 25 U.S. cities" is a search snippet, not a captured fact.
12. **Calagator** — calagator.org. Active community tech calendar ("Portland's Tech Calendar"); aggregation/discovery resource and contact route for many groups above; add-event route published.

## Event sources checked every time (3 required)

- **miragather.com** (+ `?tab=side`, `/ai`): `__NEXT_DATA__` parsed — aiSideEvents 405, aiMainEvents 99, allEvents 310; **zero Portland records** (deep scan of every dict under pageProps). Excluded; recorded in `events.json` excluded_sources.
- **aitinkerers.org/all_cities** filtered to Portland: HTTP 200 (not a challenge shell) but client-rendered city grid; "Portland" appears once as a chapter link with no event dates; no href containing "portland" in the raw HTML. The Portland chapter site prints past events and "Last updated: December 2026" but no 2027 date. Excluded from events; recorded in communities.
- **luma.com/decentralized_ai_events?period=past**: client-rendered past-events list; no event names or venues in the capture; no "Portland" string; the owner's own past events carry no Portland edition. Excluded.

## Outcome

- `events.json`: **1 organiser-dated 2027 event** (AI Portland fair, 2027-01-21) with printed venue and capture; **3 excluded sources** declared with the reason.
- `communities.raw.json`: 12 records, all with a contact route; 7 active / 1 intermittent / 2 dormant / 2 unknown; cohost_open true for 2 (explicit co-promote/partnership language).