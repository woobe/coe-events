# Community discovery log — Hamburg 2027

Access date: **2026-12-02**. Every record in `communities.raw.json` names the group's own page in `captures/`; this log records the lanes opened and the dispositions.

## Method

1. Meetup discovery searches per focus: Hamburg AI, data science and machine learning, Web3 and crypto, and startup groups.
2. Operator page or group page captured first; member counts and event dates read from the saved bytes, including the ISO datetimes in the page markup where the visible line omits the year.
3. A group is graded `active` only where a dated in-person edition falls inside the 12 months before the access date; `intermittent` where the captured page shows only online, global or undated evidence; `dormant` where the latest dated edition is more than 12 months old.
4. Every record carries a public contact route from its own page (Meetup organiser message, Telegram group, or a contact page).

## Lanes opened

- AI: Global AI Community Hamburg, meetup.ai Hamburg, AI Tinkerers Hamburg, Mindstone Hamburg AI, Data & AI for Intelligent Cloud Hamburg, AI.STARTUP.HUB Hamburg.
- Data and ML: Hamburg Data Science + Machine Learning Meetup, PyData Hamburg.
- Web3 and crypto: Hamburg Bitcoin Stammtisch, CryptoWalk Hamburg.
- Startup: Startup Grind Hamburg, Hamburg Startup Founder 101, AI.STARTUP.HUB Hamburg.

## Dispositions

- **12 records kept**: 5 active, 5 intermittent, 2 dormant.
- Active on a dated 2026 in-person edition: Hamburg Data Science + Machine Learning (2026-11-26), meetup.ai Hamburg (2026-03-26), Global AI Community Hamburg (2026-09-09), Data & AI for Intelligent Cloud Hamburg (2026-11-10) and Hamburg Bitcoin Stammtisch (2026-11-04 past, 2026-12-02 next).
- Intermittent: PyData Hamburg (the captured page lists only the global online PyData Global 2026), CryptoWalk Hamburg (14 members, outdoor walks), Startup Grind Hamburg (the captured event list is global co-host sessions), Hamburg Startup Founder 101 (upcoming December 2026 sessions but no dated past Hamburg edition) and AI.STARTUP.HUB (a community sign-up page, no dated event).
- Dormant: AI Tinkerers Hamburg (latest dated edition 2025-08-14) and Mindstone Hamburg AI (only dated edition 2024-05-30).
- No record is marked open to co-hosting: no captured page prints a sponsorship or venue-partner statement.

## Failed lanes

- Six guessed Meetup slugs returned a "Group not found" page (`machine-learning-hamburg`, `hamburg-data-science`, `blockchain-hamburg`, `hamburg-web3`, `startup-grind-hamburg`, `ai-hamburg`); the correct slugs were found by search and captured separately.
- `aistartuphub.de` returned no response; the English community page at `aistartuphub.com` was captured instead.
- Hamburg Startups and nextMedia.Hamburg publish no contact page on the captured paths (`/kontakt/` returned 404 for both); neither is a community record, only discovery context.
