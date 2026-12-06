# Captures index — Dublin Run A communities (t_957a4f5e)

Consulted sources for `research/dublin/2027/communities.json`, fetched 2026-12-05
with `curl` (Firefox UA, `--max-time 60`, redirects followed). Fetches ran inline
from the worker session; no helper scripts live in this tree (the extraction,
quote-verification and count-audit scripts live in worker scratch
`~/repo_dev/local/hermes-scratch/jnr-dev/dublin-communities/`). Every fetch is
recorded in `fetch_status.txt` with its timestamp, HTTP status, byte size and
sha256. Every record in `../../communities.json` names the capture file(s) that
contain each quoted value; the quoted strings were verified verbatim in the
captures (two scratch verification scripts plus targeted grep checks for
escape-form corrections; 0 unresolved failures).

## Counts (must equal the JSON)

- Records in `../../communities.json`: **18** (active 7, intermittent 7, dormant 4; `cohost_open: true` on 3: Machine Learning Dublin, Dublin AI Week, Dublin AI Developers Group).
- Capture files here: **23** — 19 back the 18 records (GDG Dublin uses 2), 4 document consulted lanes with no record (AI Collective Dublin chapter shell, the PyLadies Dublin and Crypto Coast Meetup generic shells, and the Blockchain Ireland industry-network home — see notes).

## Capture table

- `aitinkerers-dublin.html` — https://dublin.aitinkerers.org/ — 2026-12-05 — `59b1193e26638737c11c21bf6f19c9e435b9e4c6885ff4f7925838b94967287d` — 597806 B — 200 — record: AI Tinkerers Dublin
- `meetup-pydata-dublin.html` — https://www.meetup.com/pydatadublin/ — 2026-12-05 — `be0be7c61e705212ae8a210ef9ecf48164e9f308d559e4e1dc78e18427a881c2` — 192057 B — 200 — record: PyData Ireland
- `gdg-dublin-community.html` — https://gdg.community.dev/gdg-dublin/ — 2026-12-05 — `c4072830962f0c60444331e487f231818cf400ba38ad486a6ffde8801b7f3ca5` — 544916 B — 200 — record: GDG Dublin (chapter page)
- `aicollective-dublin.html` — https://www.aicollective.com/chapters/Dublin — 2026-12-05 — `f3a11230aadf34044affba1921ef0325d749dce800727e1e54c0d4c07da21c54` — 69484 B — 200 — NO record (AI Collective Dublin chapter shell — org-level claims only; see notes)
- `meetup-dublin-data-science.html` — https://www.meetup.com/dublin-data-science/ — 2026-12-05 — `ba089f369417c430b9f4e2f63f849a7cc15e21e89f975c2b7c0e3d347a68709f` — 160268 B — 200 — record: Dublin Data Science
- `meetup-odsc-ai-dublin.html` — https://www.meetup.com/dublin-data-science-odsc/ — 2026-12-05 — `c6d58e36a228c57a3c90ae15d7ef2f368e894b480bb7873fad4810acc51a1f58` — 212766 B — 200 — record: ODSC AI Dublin
- `meetup-ai-in-action-dublin.html` — https://www.meetup.com/ai-in-action-dublin/ — 2026-12-05 — `2d87c4e9827f30de1864566bcc43d5b25c17affc8410923af002d998a1b95364` — 164126 B — 200 — record: AI in Action Dublin
- `meetup-machine-learning-dublin.html` — https://www.meetup.com/machine-learning-dublin/ — 2026-12-05 — `025bcb2056b9e552834f22f4e4e4d057565579e34c14f6c4ce36f78a7a489c23` — 168031 B — 200 — record: Machine Learning Dublin
- `meetup-dublin-ai-developers-group.html` — https://www.meetup.com/dublin-ai-developers-group/ — 2026-12-05 — `4f768081916e5c77e2e7ea68afa0322e58942cacb8b083c0f04a7699225f2154` — 177629 B — 200 — record: Dublin AI Developers Group
- `meetup-dublin-ai-collaboration-space.html` — https://www.meetup.com/dublin-ai-collaboration-space/ — 2026-12-05 — `456cf770133615ad686ec2af809dbba34521262588850f175ac9a08258bfb081` — 144488 B — 200 — record: Dublin AI Collaboration Space
- `meetup-dublin-ai-study-group.html` — https://www.meetup.com/dublin-artificial-intelligence-applications-study-group/ — 2026-12-05 — `938cedbc8860b1054532b5a69d2c2ac4a8cff2970b94c8050835f7cf7a7ca0c9` — 146428 B — 200 — record: Dublin AI Applications Study Group
- `meetup-dublin-ethereum.html` — https://www.meetup.com/Dublin-Ethereum-Development-Meetup/ — 2026-12-05 — `5f2f4d48d55e42a6c8ff1a256b783b0600ff605354a40a09c23fdb869dc97983` — 179243 B — 200 — record: Dublin Ethereum Development Meetup
- `meetup-blockchain-ireland.html` — https://www.meetup.com/blockchain-ireland-meetup/ — 2026-12-05 — `4fa5e8f63dc3fb686e6599146b624d46bd02c0bd3b4f46b918f0374db698029e` — 155494 B — 200 — record: Blockchain Ireland Meetup
- `meetup-dublin-traders.html` — https://www.meetup.com/dublin-traders-meetup/ — 2026-12-05 — `5ea6316a7c0598e9ac79e36f50bb7817503db1ba8340e97f936fdc36f9a83a68` — 199049 B — 200 — record: Dublin Traders Meetup
- `meetup-pyladies-dublin.html` — https://www.meetup.com/pyladies-dublin/ — 2026-12-05 — `dcd497303b806fa7fb5673349dca79febaceea350de3ce782698f6a2a1a836d8` — 55515 B — 200 — NO record (generic Bending Spoons shell; no group data; see notes)
- `meetup-python-ireland.html` — https://www.meetup.com/pythonireland/ — 2026-12-05 — `dd11e4939731242b26f7c5e3266c038dfde8ecb9316edd076baa3ca9dece52ff` — 169699 B — 200 — record: Python Ireland
- `dublinaiweek-about.html` — https://www.dublinaiweek.com/about — 2026-12-05 — `31f39b69cc629dbb9826a75308bfda6d3a95b66b5947ffb067a8ad7817fbf9cd` — 42387 B — 200 — record: Dublin AI Week
- `blockchain-ireland-home.html` — https://www.blockchainireland.ie/ — 2026-12-05 — `c093e97d09c9850d5a5df95a45013c9978cebb35f4ffc3bb565226a49b4d2a31` — 708902 B — 200 — NO record (Blockchain Ireland industry network; not a member community; see notes)
- `meetup-crypto-coast.html` — https://www.meetup.com/crypto-coast-meetup/ — 2026-12-05 — `008981af3178e37f0ad9f4dbcca6dc2969ec870f2f2b3e7ed08922a2f527659c` — 55531 B — 200 — NO record (generic Bending Spoons shell; no group data; see notes)
- `meetup-futurex-dublin.html` — https://www.meetup.com/futurex-dublin/ — 2026-12-05 — `b3abd9de990f9f7e86f53eccef15a6b73b612919d7b736f247a8aa8c9e4710d7` — 116525 B — 200 — record: FutureX Dublin
- `meetup-ai-dublin.html` — https://www.meetup.com/artificial-intelligence-dublin/ — 2026-12-05 — `800782e3f4814a6ca9812690713b9a962a161e47db979003abc6135bad6b2cab` — 150737 B — 200 — record: Artificial Intelligence, Dublin
- `meetup-rladies-dublin.html` — https://www.meetup.com/rladies-dublin/ — 2026-12-05 — `4dbd02466a07308467bfc5fff2cac3174800388e1a4f58b82c97708db8bf4f49` — 174526 B — 200 — record: R-Ladies Dublin
- `gdg-dublin-devfest-event.html` — https://gdg.community.dev/events/details/google-gdg-dublin-presents-devfest-ireland-2026-1/ — 2026-12-05 — `39c4f2f1a7f69297473aa726d41251746393c803f58b22105733e065532795a1` — 739654 B — 200 — record: GDG Dublin (DevFest Ireland 2026 event page — in-person corroboration)

## Notes

- **Generic shells, no record.** The PyLadies Dublin (`meetup.com/pyladies-dublin/`)
  and Crypto Coast Meetup (`meetup.com/crypto-coast-meetup/`) group pages return a
  generic "Bending Spoons" page (HTTP 200, `<title>Bending Spoons`, no group
  og:title, zero occurrences of the group name) — the group pages are not
  servable. For PyLadies Dublin the Wayback availability API has no snapshot
  (2026 query empty; CDX list empty for 2026). A 2026 call-for-speakers page for
  PyLadies Dublin exists on sessionize.com (found in search only) — a
  third-party platform, not the group's own page, so it was not used. Both
  shells are kept for the audit trail; no facts were recorded from them.
- **AI Collective Dublin chapter shell, no record.** `aicollective.com/chapters/Dublin`
  is a client-rendered shell: the visible body is "Dublin Chapter" and the only
  JSON-LD is organization-level ("The AI Collective... Uniting 250K+ pioneers
  across 150+ global chapters", foundingDate 2023). No Dublin chapter events,
  organizers or member count are present, so no record was written. (Dublin AI
  Week's own pages reference an AI Collective Dublin hackathon chapter, but that
  is a third party's page, not the AI Collective's own chapter page.)
- **Blockchain Ireland (industry network) vs Blockchain Ireland Meetup (group).**
  `blockchainireland.ie` is an industry innovation network ("An industry
  innovation network focused on the promotion of Blockchain, Crypto and Web3 in
  Ireland", founded late 2015, six working groups, corporate membership) whose
  home page prints "Blockchain Ireland Summit 2026 takes place in Dublin on
  Thursday 22 October 2026" — an industry body/conference organiser, not a
  member community; no record (the summit belongs to the calendar lane). The
  separate "Blockchain Ireland Meetup" Meetup group IS recorded (dormant).
- **Tog Hackerspace (discovery lane, not cited).** Tog Hackerspace ("The Dublin
  Hackerspace") is active — its own site prints a post dated 04/12/2026 and an
  in-person book club that "moved back to in-person meetings at the hackerspace
  in 2025". It was captured by the Run A discovery card under
  `../discovery/tog-hackerspace.html` as a venue candidate; it is not an
  audience-lane community, so no community record was written and no community
  record cites that capture.
- **R user-group lane.** The R User Groups directory
  (jumpingrivers.github.io/meetingsR/r-user-groups.html, search only) lists
  "Dublin: Dublin-R"; no active Dublin-R own page was found (the 2011/2016
  references are historical). A directory listing is not evidence, so no
  Dublin-R record; the R audience is covered by the dormant R-Ladies Dublin
  record.
- **Numerai lane.** No Numerai/Dublin community was found: the Council of Elders
  hub (councilofelders.github.io, search only) lists 17 Decentralized AI Days,
  none in Dublin or Ireland; a 2020 Kerry Data Science meetup referenced
  Numerai (Kerry is outside Dublin and historical). Joe's Numerai Eventbrite
  collection (community_sources.md) is past-campaign context only; no community
  record was drawn from it.
- **Vendor/tool user groups, not recorded.** The Dublin Tableau User Group and
  the OpenSearch Project Dublin Meetup (both with recent in-person editions per
  search results) are data-viz/search tooling user groups outside this lane's
  audience focus; found in search only, not captured, not recorded.
- **Contact-route rule.** No email addresses, phone numbers or private handles
  are recorded. The Dublin AI Week About page prints a mailto contact link for
  the 2027 partner route (not recorded; the recorded route is the About page's
  "Partner for 2027" section). Machine Learning Dublin's About text prints an
  email sponsor contact (not recorded; the Meetup organiser-messaging route is
  used). R-Ladies Dublin prints an obfuscated email route (not recorded).
- **Activity-window grading.** The schema grades `active` only from in-person
  activity dated within the 12 months preceding `accessed_on` (2025-12-05
  through 2026-12-05). Records graded `intermittent` despite in-window
  scheduling because every captured edition carries eventType ONLINE (Dublin AI
  Developers Group, ODSC AI Dublin, Dublin Ethereum Development Meetup, Dublin
  Traders Meetup, Dublin AI Collaboration Space) or because the in-person
  editions cluster months before the access date (Dublin AI Applications Study
  Group — three editions 9-27 June 2026). The four `dormant` records have no
  dated edition inside the window (Blockchain Ireland Meetup — last April 2024;
  Artificial Intelligence, Dublin — last 23 September 2025; R-Ladies Dublin —
  last 15 February 2021; AI in Action Dublin — last 11 November 2020).
- **Print-form quirks.** PyData Ireland's About text prints "PyData\u00a0Dubin"
  (non-breaking spaces U+00A0 plus the "Dubin" typo) — recorded with `\u00a0`
  escapes in the JSON. Meetup "Past events"/"Upcoming events" headings print
  their counts in separate elements (96, 32, 5, 3, 25, 12, 53 — each named in
  its record). The GDG Dublin member count 1804 and the label "Group members"
  print in separate elements. Event titles print "&" as "&amp;" in the HTML
  attributes (the Dublin AI Collaboration Space and Artificial Intelligence,
  Dublin titles are recorded in entity form). GDG Dublin past-event dates print
  in day-month-year form ("28 nov 2026"); ISO equivalents are given in
  observed_facts.
- **Similarly named entities, recorded separately.** "Blockchain Ireland
  Meetup" (Meetup group, dormant) vs "Blockchain Ireland" (industry network, no
  record). "AI in Action Dublin" (formerly "Data Science Ireland", dormant) vs
  "Dublin Data Science" (active, separate group) vs "Artificial Intelligence,
  Dublin" (dormant, separate group).
- **Dublin AI Week is an event brand, recorded as a collaboration entry.** It is
  the only record whose "community" is a community-led event week (presented by
  Give(a)Go with Baseline) rather than a standing member group; it is recorded
  because its own About page carries the explicit 2027 host/partner invitation
  quoted in `cohost_evidence_phrase`. Reviewer judgment is welcome on whether
  this belongs in the merge output.
- **Registry stub context (read-only).** The `dublin-ie` registry stub declares
  `hub_evidence` tiers as `unvalidated` with an empty evidence array (per
  `../candidates.json` `seeds_and_gaps`), so no registry-side community
  corroboration exists; the records rest on the captures above. The Run A
  discovery card (t_1690a4ab) captured venue pages under `../discovery/`; none
  of those captures is cited by a community record.
- **File-naming convention.** The skill's bundle-assembler convention names this
  collection `communities.raw.json`; this card and the four-city programme's
  decomposition use `communities.json` (the approved Paris precedent t_1133914b
  and the London card t_16beb123 set the precedent). The merge/bundle card
  should point `--communities` at this file.
- Validation: `python3 scripts/validate_schema.py local_community
  research/dublin/2027/communities.json` → `PASS ... [local_community]`, exit 0
  (run 2026-12-05 from the plan-event skill tree).