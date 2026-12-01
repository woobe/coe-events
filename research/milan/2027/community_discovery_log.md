# Community discovery log — Milan 2027 (accessed 2026-12-01)

Eleven records in `communities.raw.json`: 6 active, 2 intermittent, 3 dormant. Every record cites the group's own Meetup page; directories were used only to find slugs.

## How the set was found

1. Italian queries: `meetup Milano intelligenza artificiale community gruppo AI`; `Milano web3 blockchain meetup community eventi`; `Milano Python meetup PyData data science community`.
2. Meetup directory pages (discovery only):
   - https://www.meetup.com/topics/ai/it/ → Milano groups with public member counts: Milano Chatbots Meetup 2,337; Big Data & AI Milano 892; WiMLDS Milano; Machine Learning Milan.
   - https://www.meetup.com/topics/ethereum-blockchain/it/ and `/topics/blockchain-technology/it/` → only Algorand Milano Blockchain Meetup surfaced for Milan.
   - https://www.meetup.com/topics/web3-0/it/ → Crypto Milan.
3. Slug probes: a long list of guessed slugs returned "Group not found" (gdg-milano, blockchain-milano, milano-js, bitcoin-milano, startup-grind-milano, google-developer-group-milano, milano-machine-learning…). Those 404 bodies are kept in `captures/comm_*.html` so the failed probes are auditable; they are not evidence.

## Included, with the activity fact that decides the status

- **PyData Milano** — 1,562 members; 2026-11-19 TeamSystem (42 attendees), 2026-10-21 ShopFully (39). Active.
- **Python Milano** — 1,185 members; 2026-09-16, 2026-05-06 (43), 2026-03-04 at TAG Calabiana (51). Active.
- **Data Science Milan** — 2,460 members; 2026-11-16. Active.
- **Milano Chatbots Meetup** — 2,337 members; 2026-11-17, 2026-10-06. Active.
- **[Gen]AI Italy** — no public member count; 2026-11-18 TAG Calabiana, 2026-10-07 adesso.it, 2026-05-12, 2026-03-25. Active.
- **Crypto Milan** — 14 members; 2026-09-25 Spiller. Active but tiny.
- **WiMLDS Milano** — 671 members, private group, past events hidden. Intermittent (activity cannot be evidenced).
- **Startup Global (Startup Milano)** — 175 members; 2026-01-19 (14 attendees) and 2024-06-07 (27). Intermittent.
- **Big Data & AI Milano** — 892 members; last event 2022-11-15. Dormant.
- **Machine Learning Milan** — 3,355 members; last event 2023-02-16. Dormant.
- **Algorand Milano Blockchain Meetup** — 104 members; one event 2019-01-21. Dormant.

## Candidates that did not become records

- **GDG Milano** — no live group page found at any guessed slug.
- **Blockchain Milano / Web3Mi** — a Facebook event page and an X account exist in search results, but neither is a claim-bearing group page; no activity evidence.
- **AI Meetup Italia** — national site with a "prossimi eventi" block rendered client-side; no Milan date captured.
- **Startup Grind Milano** — slug 404.
- **Codemotion / AperiTech Milano** — the community page lists Codemotion Milano events but no AperiTech Milano meetup with a date was captured.
- **PoliHub, Factory Plus, Impact Hub community programmes** — venue-organiser pages, not audience groups; they belong to the venue list, not the community list.

## Co-host openness

No group page in this set publishes sponsorship, venue-partnership or co-hosting language, so `cohost_open` is `false` on all eleven records and `cohost_evidence_phrase` is null everywhere. That is an absence of evidence, not a negative finding about any group.

## Contact routes

Each of the 11 records now carries `contact_info` = `{label: "Meetup group page (contact the organisers)", url: <its own group page>}`. The Meetup group page is the public route the group itself publishes; no email address or phone number is stored, per the schema's anti-fabrication rule.
