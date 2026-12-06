# Captures — London 2027 calendar research (Run A, card t_f73e62da)

Fetched 2026-12-05 with curl (browser UA); every fetch recorded in `fetch_status.txt` with its HTTP status.
Helper fetch scripts live in worker scratch (`~/repo_dev/local/hermes-scratch/jnr-data/`), NOT in this tree.
Every record in `../../../calendar_conflicts.json` cites one of these captures; prose counts equal what the JSON contains (18 records: 9 `related`, 9 `major_other`).
The school-holiday pass is recorded in `school_holiday_research.json` in this directory (research evidence only; no registry file was read for write or modified).

## Official organiser captures cited by calendar_conflicts.json

| file | url | accessed_on | sha256 | bytes | status |
|---|---|---|---|---|---|
| londonnydparade_archive.html | https://londonparade.com/parade-location-timing/ (via web.archive.org/web/20260206201321/) | 2026-12-05 | dce1d82553031eb0bcf7fb4da551a3dddbf49d6bcdd46662f61a5c8016df2a14 | 48648 | ok (HTTP 200 archive; live page 403 — see londonnydparade_official.html) |
| digitalassetsforum_official.html | https://digitalassets-forum.com/london | 2026-12-05 | f6e2a53692da9b563afe68bcae9bee73554b85ffcb009d49f9661b3a201120ba | 169228 | ok (HTTP 200) |
| aiengineer_europe_official.html | https://ai.engineer/europe/2027 | 2026-12-05 | 48f7253bbef050d349b517171f15ef6c453bd3e54c5443ac0fa70ef94af3930f | 72091 | ok (HTTP 200) |
| moneylive_summit_official.html | https://moneylive-insights.com/events/summit/ | 2026-12-05 | 44ed5f1df46915d281ea2fa2c7e78c1b82cc8f513d72299f32fc6a4e69addd0d | 381332 | ok (HTTP 200) |
| moneylive_bdc_venue.html | https://www.businessdesigncentre.co.uk/event/moneylive-summit-2027/ | 2026-12-05 | 51d389e7544c8d8b727dc1f8d4722d921ccecad953f5b9a64277cbf0ebb2c0a1 | 111364 | ok (HTTP 200) — venue corroborates the organiser dates |
| ifgs2027_official.html | https://www.innovatefinance.com/ifgs2027/ | 2026-12-05 | 6210396e384098dd7d1d3e985af3cca0f74706faf2e6ae3d225660e246ffbf25 | 82603 | ok (HTTP 200) |
| pay360_official.html | https://pay360event.com/ | 2026-12-05 | 22a7df8b55a5363490670587b78257b8f294d768f72e0a22345b1481f385b8d3 | 399198 | ok (HTTP 200) |
| paymentsweekuk_official.html | https://paymentsweek.com/uk | 2026-12-05 | f69d15252e4581ba8fcc19ed25158f975781703ffd00718f389569b267ceb53b | 446648 | ok (HTTP 200) — umbrella week cited inside the PAY360 record, not a separate record |
| londonmarathon_official.html | https://www.londonmarathonevents.co.uk/london-marathon | 2026-12-05 | ea5ab561ec24b634d42d1bf9d7cd665d9099eefda3060d6763d678d83d55e36e | 272794 | ok (HTTP 200) |
| londonmarathon_double_article.html | https://www.londonmarathonevents.co.uk/london-marathon/article/announcing-2027-tcs-london-marathon-double-two-days-one-event-100000-people | 2026-12-05 | 488240d4bd191f0537ee60e0c477d1f492cc9358c058e12b31cb750779efde4c | 80798 | ok (HTTP 200) — corroborates the two-day format |
| chelseafowershow_official.html | https://www.rhs.org.uk/shows-events/rhs-chelsea-flower-show | 2026-12-05 | a58c5a27e55e172ccf92fa6b10d7fc801c90e3549d8bda55a88c605192217aac | 203877 | ok (HTTP 200) |
| sxswlondon_official.html | https://sxswlondon.com/about | 2026-12-05 | 0723d0b3ae5d02522766c846d84e6b27b4a0d1774a75c9c6780ac0497ca8e1e1 | 265666 | ok (HTTP 200) |
| sxswlondon_home.html | https://sxswlondon.com/ | 2026-12-05 | 82ab002cec9e1656a87f4788d31d8ec38d30530eccf31d32400e557ea635feca | 398602 | ok (HTTP 200) — London edition listed beside Austin/EDU editions |
| sxswlondon_org.html | https://sxswlondon.org | 2026-12-05 | 82ab002cec9e1656a87f4788d31d8ec38d30530eccf31d32400e557ea635feca | 398602 | ok (HTTP 200) — identical bytes to sxswlondon_home.html |
| superai_london_official.html | https://www.superai.com/london | 2026-12-05 | f0ec35a7f86b2c27df8cdb128bf3c4735c7aced463c701ea1b6d8c873538980a | 178187 | ok (HTTP 200) |
| mcm_london_may_official.html | https://www.mcmcomiccon.com/london/en-us.html | 2026-12-05 | dab5b8c7f34a8ea99cdcfb39e622b1c4d3bc9fec9ab4f88a6711815dec60d849 | 158884 | ok (HTTP 200) |
| londontechweek_official.html | https://londontechweek.com/ | 2026-12-05 | c3f14fc9d09165bbc7dabc7e1727fd2d8a073b547e41909d8f40833f8288ffe9 | 181668 | ok (HTTP 200) |
| wimbledon_dates_official.html | https://www.wimbledon.com/en_GB/the_championships/dates | 2026-12-05 | abb37b6699c0bca0f86250c8265848bfe04619769ade1eafdebb1a85e065ef7e | 215439 | ok (HTTP 200) |
| prideinlondon_official.html | https://events.prideinlondon.org/parade2027 | 2026-12-05 | c80ff839cbd9737eba2a70dce7d30220f915aba78a8ab8fe386f726619ae74aa | 92448 | ok (HTTP 200) — organiser event platform |
| nottinghillcarnival_official.html | https://nhcarnival.org/ | 2026-12-05 | 4eeb25fa5482f33047d362050928db9d590ae83010f9cbb7e53529164e002a55 | 83898 | ok (HTTP 200) |
| londondesignfestival_official.html | https://londondesignfestival.com/ | 2026-12-05 | 3e516ead0bc28f35bb7bf9c70deb10b2675a23d928411ea70b0fd65ed38346b4 | 242947 | ok (HTTP 200) |
| finnext_london_official.html | https://finnextcon.com/editions/fintech-conference-london-2027/ | 2026-12-05 | f4bd24f79c1b0fc74b48e8069aeede24230a7af198ad04558cb2261fae2ba940 | 146175 | ok (HTTP 200) — venue not yet announced by the organiser |
| mcm_london_oct_official.html | https://www.mcmcomiccon.com/ | 2026-12-05 | c8240971ff3da8434b874321a867bb204b5d78f4ad8c18a8040e8c864c550d5e | 98898 | ok (HTTP 200) — October edition printed on the hub |

## School-holiday pass captures (evidence for school_holiday_research.json)

| file | url | accessed_on | sha256 | bytes | status |
|---|---|---|---|---|---|
| govuk_school_term_dates.html | https://www.gov.uk/school-term-holiday-dates | 2026-12-05 | 245b17599d0a94a217c559f0be548cfb130ebf387d8fad8e66fb5457b45e3fc6 | 66457 | ok (HTTP 200) — official GOV.UK page; routes term dates to local council websites, prints no England-wide 2027 calendar |
| camden_term_dates_archive.html | https://www.camden.gov.uk/term-dates (via web.archive.org/web/20260822050055/) | 2026-12-05 | ca88161defdaf3bd2eb852a9e4423a318e74ada2db6d717ad4b5e0ed18463de6 | 128453 | ok (HTTP 200 archive; live page 403 — see camden_term_dates.html) — London borough worked example; same snapshot the registry's GB-ENG:camden rows cite |

## Access-failure captures (kept for the audit trail; not evidence)

| file | url | accessed_on | sha256 | bytes | status |
|---|---|---|---|---|---|
| londonnydparade_official.html | https://londonparade.com/parade-location-timing/ | 2026-12-05 | cc7852ba1122d418e7dcd765084ef260814f530f7ad914ee05bbd251cd31750b | 5296 | 403 challenge page |
| troopingthecolour_army.html | https://www.army.mod.uk/events/trooping-the-colour/ | 2026-12-05 | 2c8714d5f244a86aa9de23b16823a9a743e1b346a14dad0323cfbe8d50f1a597 | 5686 | 403 challenge page |
| troopingthecolour_archive.html | https://www.army.mod.uk/events/trooping-the-colour/ (via web.archive.org/web/2026/) | 2026-12-05 | 037220f8b4f1c61669ac65e004c86fa9cb9bb36185a30d0426801e9cbb0e1112 | 71552 | ok (HTTP 200 archive) — prints only "takes place each June"; no 2027 date |
| camden_term_dates.html | https://www.camden.gov.uk/term-dates | 2026-12-05 | fc3f1e8e2d36a4c925f38666443b6f5f48b76bd5368cbed77fc3ac9fbf7635ae | 5289 | 403 challenge page (Cloudflare) |
| digitalmoney_summit_official.html | https://www.omfif.org/dms2027/ | 2026-12-05 | 369817ee3c51a57c50763a2595bffb5374f5b89b10d3bd5d488f31f2dec9eba1 | 1217 | 403 Cloudflare challenge; retry with full browser headers also 403; no Internet Archive snapshot exists (wayback availability API returned empty for all three OMFIF DMS URLs) |
| omfif_dms2027_archive.html | https://web.archive.org/web/2026/https://www.omfif.org/dms2027/ | 2026-12-05 | 3431396297c8e3fbea18ea72b66f7e6a797d1171a24954bb139c3089ba99c67b | 4605 | 404 — no snapshot |
| token2049_london_probe.html | https://www.token2049.com/london | 2026-12-05 | a845f9ada056a322f9c680d24b4b2432e039d4cac3fb4c65468562b048c72bd5 | 52430 | 404 — no London edition page on the official site |

## Discovery-layer captures (discovery/corroboration only; never evidence per references/event_sources.md)

| file | url | accessed_on | sha256 | bytes | status |
|---|---|---|---|---|---|
| discovery_coinpulsehq_london.html | https://coinpulsehq.com/events/city/london/ | 2026-12-05 | d8b30437e8560737730653f0e9eb6f570b8952752d569b3db3cd70411a99434f | 76277 | ok (HTTP 200) — led to Digital Assets Forum + Digital Money Summit official-page checks |
| discovery_finnext_top10.html | https://finnextcon.com/top-fintech-events-london-uk-2027/ | 2026-12-05 | ab466e552667393b411d5f4aac69e1cdf7b2a1743c85e3f6eaaf291241394840 | 168748 | ok (HTTP 200) — led to MoneyLIVE/IFGS/PAY360/FinNext official-page checks; also the source of the "networking-led" Fintech Week London exclusion |
| aiworldcongress_london.html | https://aiconference.london/ | 2026-12-05 | daac4057e15e71e6a12ffa68cfde589cefc6dd9da63d29898ebdc50005a9eccc | 25102 | ok (HTTP 200) — not recorded; conflicting dates across sources (see dispositions) |
| lgf27_notrecorded.html | https://games.london/lgf27test/ | 2026-12-05 | 902ae8203b125410318cb70820ed7467c74c138b688c860c46e401001bce3060 | 287403 | ok (HTTP 200) — not recorded (see dispositions) |
| token2049_hub_notrecorded.html | https://www.token2049.com/ | 2026-12-05 | e22bf1cd2ecc59b8cedc1c1a6d3cfc7f46e33b5e390e4fa4fb721ba770de4434 | 70693 | ok (HTTP 200) — 2027 hub shows New York/Singapore editions; no London edition |

## Dispositions — checked, deliberately NOT recorded

- **Trooping the Colour 2027** — the official organiser page (army.mod.uk, archived) prints only "The event takes place each June on Horse Guards Parade, Whitehall"; no 2027 date is published by the organiser in any capture. The 12 June 2027 claim exists only on non-official sites. Not recorded (no official organiser-dated evidence).
- **TOKEN2049 London 2027** — the official hub prints 2027 editions for New York (16–17 June 2027) and Singapore (6–7 October 2027) only; token2049.com/london returns 404. No London edition announced. Not recorded; no date extrapolated from prior editions.
- **AI World Congress London 2027** — aiconference.london prints "June 22nd-23rd" but aggregator listings contradict it (9–10 June 2027, Kensington Conference and Events Centre); the organiser identity is unresolved across lookalike sites. Not recorded (conflicting evidence).
- **Fintech Week London 2027** — described in the discovery capture as "a smaller, networking-led week organised by Fintech Fringe". The networking-only exclusion rule applies. Not recorded.
- **London Games Festival 2027** (12–19 April 2027, official games.london) — a venue-based games festival (Business Design Centre, BFI Southbank, V&A); no evidence of material city logistics impact (road access, transport, hotel/venue demand, city crowding) in the official material, and it is not a named major_other class. Not recorded.
- **Digital Money Summit 2027 (OMFIF)** — official page returns 403 (Cloudflare) on retry with full browser headers; no Internet Archive snapshot exists for any OMFIF DMS URL. Access-blocked; not recorded. Unknowns stay unknown.
- **UK FinTech Week (umbrella, 19–23 April 2027)** — dates appear only in aggregator listings; the official IFGS page records the flagship day (20 April 2027, recorded). Not recorded separately.
- **Payments Week UK (19–23 April 2027)** — cited inside the PAY360 record's evidence as the umbrella week; not a separate record (avoids double-counting one ecosystem week).

## Adjacent events

Not scoped in this research-only pass: adjacent-event records (opportunity_kind/status/rail) live only in the calendar-context input at build time, and this pass selects no venue and fixes no dates. Same-city related events are the 9 `related` records in `../../../calendar_conflicts.json`. See `school_holiday_research.json` → `adjacent_events`.