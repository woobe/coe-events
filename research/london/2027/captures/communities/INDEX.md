# Captures index — London Run A communities (t_16beb123)

Consulted sources for `research/london/2027/communities.json`, fetched 2026-12-05
with `curl` (Firefox UA unless noted, `--max-time 40-60`, redirects followed).
Fetches ran inline from the worker session; no helper scripts live in this tree
(the count-audit script lives in worker scratch
`~/repo_dev/local/hermes-scratch/jnr-data/london-communities/`). Every fetch is
recorded in `fetch_status.txt` with its HTTP status, byte size and sha256.
Every record in `../../communities.json` names the capture file(s) that contain
each quoted value; the quoted strings were verified verbatim in the captures.

## Counts (must equal the JSON)

- Records in `../../communities.json`: **16** (active 9, intermittent 7, dormant 0; `cohost_open: true` on 1: AI Signals).
- Capture files here: **27** — 23 back the 16 records, 4 document consulted lanes with no record (London Blockchain home/about, the AI Signals home shell, and the blocked LondonR page — see notes).

## Capture table

- `aitinkerers-london.html` — https://london.aitinkerers.org/ — 2026-12-05 — `777afdf9bd4da88fe21911b6cf88491f2e723767201af63d8e4633b96a34d34e` — 857330 B — 200 — record: AI Tinkerers London
- `pydata-london-home.html` — https://london.pydata.org/ — 2026-12-05 — `4c815ac8d84b84920ef73ef45c9e366d8d0ae4a84515d76c51aba51ae1ba2c3b` — 331955 B — 200 — record: PyData London (identity, "Since 2014", first-Tuesday cadence, AHL sponsorship, 2025 conference)
- `pydata-london-faq.html` — https://london.pydata.org/faq — 2026-12-05 — `c8e2981d5bac54bdf7059782599877742ca7fbfa4152ef396873346c0faa24f5` — 329391 B — 200 — record: PyData London (contact route: the Meetup "Contact" button; "First Tuesday of every month."; 250-member cap)
- `meetup-pydata-london.html` — https://www.meetup.com/pydata-london-meetup/ — 2026-12-05 — `46d0a43907e331495d29e5cb45b170342348c03c36609cda9823cd741e5775b9` — 191322 B — 200 — record: PyData London (16,803 members; 111th/112th meetups; Birkbeck venue string)
- `meetup-london-machine-learning.html` — https://www.meetup.com/london-machine-learning-meetup/ — 2026-12-05 — `caf0c8bc39c0486643cd7dabf04955f45bc68a2052301c3dd81e9cd58332dba6` — 194429 B — 200 — record: London Machine Learning Meetup
- `aisignals-about.html` — https://aisignals.org.uk/about — 2026-12-05 — `e59f3ea7a8ca9b96415e8ba21fc25a02c9eaf313021a15dd3d15e43f08ac5c3f` — 666069 B — 200 — record: AI Signals (identity/history, Old Street venues, sponsorship/co-hosting language)
- `aisignals-events.html` — https://aisignals.org.uk/events — 2026-12-05 — `8da72404b859a55331ad8d4f0db1eb89424c9297309b8fe65094c5e6e45ded2f` — 577905 B — 200 — record: AI Signals (dated editions #23-#37, ISO dates)
- `meetup-ai-signals.html` — https://www.meetup.com/ai-signals-community/ — 2026-12-05 — `4cdbb4ba6e73f8ba1fb6ba1f04cc61a438ed88d756d329afe3b0c33f2f1c31d2` — 191792 B — 200 — record: AI Signals (5,263 members; Civo Tech Junction / Tessl venue strings)
- `london-pytorch-home.html` — https://pytorch.co.uk/ — 2026-12-05 — `d91d0f47e9a92021102ce0bd432d0c7f7e58e32ca07c28a4462c28ffa4cf64e5` — 11807 B — 200 — record: London PyTorch Meetup (client-rendered shell: title, "Join 1,900+ …", monthly-events description)
- `london-pytorch-events-bundle.js` — https://pytorch.co.uk/__l5e/events.1851fa895e86309c.js — 2026-12-05 — `757d1388e384bb91344365ab1ce52cc3b89aac2d0ee77df408fd95f4aa482982` — 29818 B — 200 — record: London PyTorch Meetup (the site's own event-list bundle; it carries NO event data — the Luma embed loads events at view time; kept to document that limit)
- `meetup-london-pytorch.html` — https://www.meetup.com/london-pytorch-meetup/ — 2026-12-05 — `5499b3c9e57c4706baad72e7cb1f04ac16b0fa2348304e853d28fd5329cca820` — 162351 B — 200 — record: London PyTorch Meetup (2,713 members; editions #26-#29 with venues)
- `gdg-london-community.html` — https://gdg.community.dev/gdg-london/ — 2026-12-05 — `fa9677c17b89a55d6c827aa28eec01872b8ef89b2e2c0ae686ad1cbf205c2fa6` — 608813 B — 200 — record: GDG London (3526 members; five dated event title/start_date pairs; independence disclaimer)
- `meetup-data-science-festival-london.html` — https://www.meetup.com/data-science-festival-london/ — 2026-12-05 — `ca615ecfc2eed6a763d63d7508a8a2da478d749c4e35e0d80c3b4be52148279a` — 183523 B — 200 — record: Data Science Festival - London
- `meetup-ai-london.html` — https://www.meetup.com/ailondon/ — 2026-12-05 — `9068b52666fcaadb5ea79529c13079270b382eee2b08e5ce37da8f16dca4f768` — 162416 B — 200 — record: AI London
- `meetup-crypto-london.html` — https://www.meetup.com/crypto-london/ — 2026-12-05 — `40cd9eb292a4f70d9a40c5b39efe3d5862626cf0cdbc63dd8363614a5edcb9d9` — 229126 B — 200 — record: Crypto London
- `meetup-crypto-london-past.html` — https://www.meetup.com/crypto-london/events/past/ — 2026-12-05 — `d61f962f65dc52071fafb642a04cd7c7f7c9d5240aba7f0a1faa6162867c4b94` — 22920 B — 200 (Meetup login page) — record: Crypto London (login-wall fact named in its verification question)
- `meetup-london-quant-club.html` — https://www.meetup.com/london-quant-club/ — 2026-12-05 — `2dca12e78f85229eab0907a5068aca7d5c8a271c73267fe830a124e4a261e4a8` — 157346 B — 200 — record: London Quant Club
- `meetup-london-ai-chapter.html` — https://www.meetup.com/london-ai-chapter/ — 2026-12-05 — `b6fb476d52f57399f558e7308ec38e78f6a85d3faea2becf2c85293e92ea2300` — 162880 B — 200 — record: London AI (the group whose h1 prints "London AI"; distinct from "AI London" above)
- `meetup-london-algorithmic-trading.html` — https://www.meetup.com/london-algorithmic-trading/ — 2026-12-05 — `0f0c7e79d44a91d641941df6c66de9d9a224c95a9c3f459aae457ba86ac4bb32` — 158798 B — 200 — record: London Algorithmic Trading
- `cryptonetworking-home.html` — https://www.cryptonetworking.co.uk/ — 2026-12-05 — `08be94ac3a468851690927d45f5dc6a882ac2406706269ca8e66946698ff4075` — 36574 B — 200 — record: Crypto Networking (London Crypto Networking)
- `london-ai-home.html` — http://www.london.ai/ — 2026-12-05 — `afcbd21a1e029b38eec1da095d5595ebf07effe26a9602b6b6e5a1565bb8f250` — 120997 B — 200 (over http; the site's own Luma event page — see notes) — record: London.ai
- `meetup-london-ai-python.html` — https://www.meetup.com/london-ai-python/ — 2026-12-05 — `03a5b0e3d9859484cd36fcca1cf51e457dbd687f0c6056cb3d127eeebe6cf07b` — 169236 B — 200 — record: London AI & Python Community
- `meetup-web3-crypto-startups-london.html` — https://www.meetup.com/web3cryptostartupslondon/ — 2026-12-05 — `12e73f3f2a1e944b23008535a1b5756b8ca8dfb20ba74a0d9fb7b48df8db548c` — 113893 B — 200 — record: Web3 Crypto Startups London
- `londonblockchain-home.html` — https://londonblockchain.net/ — 2026-12-05 — `4b6c5fe2fd632a56a77f816b5daa51dfeb2bd708dd94dea1a8da055c87c4d4fa` — 341339 B — 200 — NO record (events hub/conference organiser, not a member community — see notes)
- `londonblockchain-about.html` — https://londonblockchain.net/about/ — 2026-12-05 — `4a6a1d7aed255733c6884f966ef17d35e520ac256669e595e109ce3dc34c17d0` — 283139 B — 200 — NO record (same lane; the page is the conference's "Why attend?" page)
- `aisignals-home.html` — https://aisignals.org.uk/ — 2026-12-05 — `b5d1bbf90c2c7a31c163cd13b7c4208b2d2631c346d71206270a9ae0788cbcac` — 913231 B — 200 — NO record (client-rendered shell; no claims taken from it — the about and events captures carry the record)
- `londonr-home.html` — https://www.londonr.org/ — 2026-12-05 — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty sha256 — 0-byte body) — 0 B — 503 ×3 — NO record (blocked — see notes)

## Notes

- **Blocked source, no record.** `londonr.org` (London R User Group / LondonR) returned
  HTTP 503 with an empty body on three attempts (Firefox, Chrome and plain UAs,
  2026-12-05; see the two 503 lines in `fetch_status.txt` plus the plain-UA attempt).
  The Wayback availability API's closest snapshot (20260420163410) serves only
  archive.org's lander shell, and the CDX list shows ~640-byte placeholder snapshots
  with one repeated digest — no usable official page content exists to record. The
  0-byte 503 body is kept as `londonr-home.html` for the audit trail. No facts were
  recorded from it.
- **Client-rendered sites.** `pytorch.co.uk` is a client-rendered app: only its shell
  carries claims (title, "Join 1,900+ PyTorch developers and ML practitioners in
  London", the monthly-events description); its own event-list JS bundle
  (`london-pytorch-events-bundle.js`) carries no event data because the Luma embed
  loads events at view time. All dated PyTorch event evidence therefore comes from
  the group's Meetup page. `aisignals.org.uk`'s home page is likewise a shell; its
  /about and /events pages carry the record. `london.ai` presents a TLS certificate
  whose subjectAltName does not match either `www.london.ai` or `london.ai` from this
  egress (both https attempts returned connection failure code 000); the capture was
  taken over `http://` and is the site's own page (a Luma event page on the
  community's domain).
- **Login wall.** `meetup.com/crypto-london/events/past/` returned the Meetup login
  page (HTTP 200, "Login to Meetup | Meetup"); the full past-events list is not
  capturable without an account. The Crypto London record's verification question
  names this.
- **Recommendation-module caution (Crypto London).** On the Crypto London group page,
  event cards adjacent to the group's own event sections (the Connector®/Wealth
  Connector/Luxury Connector/Property series) belong to other networking groups and
  are NOT attributed to Crypto London; only cards carrying the group's own
  `eventOrigin=group_past_events` / `group_upcoming_events` links were treated as
  the group's own events. The group's own dated past events are the 23 November 2026
  Property Networking edition (Hay Hill) and the 26 November 2026 State of Sales
  Breakfast (Institute of Directors), each printing "1 attendee".
- **Consulted lanes with no record.** London Blockchain (`londonblockchain.net`) is an
  events hub/conference organiser (home + about captured), not a member community;
  its one dated event (London Blockchain Institutional Investment Summit, 11 March
  2027, Travers Smith, London) belongs to the calendar lane, not the community lane.
  London Data Brief (`londondatabrief.com`) is a weekly newsletter, not a community
  (found in search only; not captured). The R User Groups network lane is covered by
  the blocked LondonR above; the "Global R User Group" meetup is an
  organiser-coordination group, not a London local group. The Databento "London Quant
  Meetup 2026" blog post is a single-company event write-up, not a community page.
  Joe's Numerai Eventbrite collection (community_sources.md) is past-campaign context
  only; no London community record was drawn from it.
- **Two similarly named groups, recorded separately.** "AI London" (meetup.com/ailondon,
  3,186 members, Twickenham editions) and "London AI" (meetup.com/london-ai-chapter,
  1,925 members, Old St/Monzo editions) are distinct groups; each record names its own
  capture and cross-references the other in uncertainty_notes.
- **Activity-window grading.** The schema grades `active` only from in-person activity
  dated within the 12 months preceding `accessed_on` (2025-12-05 through 2026-12-05).
  Records whose only in-window edition is a single older event (London Quant Club
  2026-02-26; London AI 2026-03-04; London AI & Python Community 2026-01-26 and
  earlier) or whose in-window editions lack printed venues/dates (London Algorithmic
  Trading 2026-05-14 "Location not specified yet"; Crypto Networking — every printed
  date falls after the access date; London.ai — its only edition, 2025-12-02, falls
  three days before the window opens; Web3 Crypto Startups London — no dated event in
  the capture) are graded `intermittent`, never `active` or `dormant`.
- **Contact-route rule.** No email addresses, phone numbers or private handles are
  recorded. AI Signals' About page links a speaker-contact route (`/contact-us-1`)
  that returned HTTP 404 on 2026-12-05; its partners/sponsors route (HTTP 200) is
  recorded instead. Crypto Networking publishes no email on its homepage (a
  `#tempcontact` section anchor only). Web3 Crypto Startups London's recorded route is
  the public Twitter page its own description points to (a social route, per the card).
- **Registry stub context (read-only).** The `london-gb` registry stub declares
  `hub_evidence` as `unvalidated` with an empty evidence list, so no registry-side
  community corroboration exists; this card's records rest on its own captures above.
  The Run A discovery card (t_9a52eaa4) captured venue pages under `../discovery/`;
  none of those captures is cited by a community record.
- **File-naming convention.** The skill's bundle-assembler convention names this
  collection `communities.raw.json`; this card, the approved Paris precedent
  (t_1133914b) and the four-city programme's card decomposition use `communities.json`.
  The merge/bundle card should point `--communities` at this file.
- Validation: `python3 scripts/validate_schema.py local_community
  research/london/2027/communities.json` → `PASS ... [local_community]`, exit 0
  (run 2026-12-05 from the plan-event skill tree). One first-pass failure (an ISO
  date inside the AI Signals contact label tripped the validator's phone-number
  pattern) was fixed by moving the reachability note into `uncertainty_notes`.