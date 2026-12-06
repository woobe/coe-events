# Captures — Dublin 2027 calendar research (Run A, card t_ce7b3847)

Fetched 2026-12-05 with curl (browser UA; first pass Chrome UA, retries with a Safari UA where a host
returned 403/5xx — dublintechsummit.com 403→200, irishlifedublinmarathon.ie 502→200). Every fetch is
recorded in `fetch_status.txt` with its HTTP status; sizes in that log are curl transfer sizes (compressed),
the tables below carry on-disk byte sizes and sha256.
Helper fetch/verification scripts live in worker scratch (`~/repo_dev/local/hermes-scratch/jnr-dev/dublin_cal/`),
NOT in this tree.
Every record in `../../../calendar_conflicts.json` cites one of these captures; prose counts equal what the
JSON contains (8 records: 5 `related`, 3 `major_other`). One record carries an internal date conflict flagged
for confirmation (NextGen: visible organiser content prints 17 June 2027; the page's metadata layer prints
10 June 2027) — see that record's `verification_questions`.
The school-holiday pass is recorded in `school_holiday_research.json` in this directory (research evidence
only; no registry file was read for write or modified).
Capture encoding note: captures keep server byte forms. Some pages HTML-entity-encode apostrophes and dashes
(`&#8217;`, `&#8211;`, `&amp;`) or split labels and values across elements; quoted strings in the records
keep the capture's byte-exact form, and label/value pairs (e.g. the marathon's "Race Date:" + date) are
quoted as separate contiguous strings. `circular-0018-2026.txt` is the PDF's text layer with the PDF's hard
line wraps joined (hyphenated breaks rejoined; words and order unchanged) so printed sentences are
contiguous and greppable — the PDF remains the official capture.

## Official organiser captures cited by calendar_conflicts.json

| file | url | accessed_on | sha256 | bytes | status |
|---|---|---|---|---|---|
| stpatricksparade_official.html | https://stpatricksfestival.ie/st-patricks-day-parade | 2026-12-05 | d6099a67de962926071e15e786502798743b3bd6c9564eb44b8029a47363d1b0 | 191970 | ok (HTTP 200) |
| stpatricksparade_route.html | https://stpatricksfestival.ie/the-parade-map-and-route | 2026-12-05 | 41ea228dddaac3f4fc17c2717f771e3213fabb5f2534d8cff189a5638ad50022 | 182764 | ok (HTTP 200) |
| icse2027_official.html | https://conf.researchr.org/home/icse-2027 | 2026-12-05 | 4567bc0d286b6c04e32c5dd44539b1356263618eca5fd39e1659fefc95180605 | 103940 | ok (HTTP 200) |
| dublintechsummit_faq.html | https://dublintechsummit.com/faq/ | 2026-12-05 | 780413557f124853e98c600c2a99d364a168a29970a1d8790830b37af3fc439a | 122161 | ok (HTTP 200 on retry; first attempt 403 — see fetch_status.txt) |
| dublintechsummit_official.html | https://dublintechsummit.com/ | 2026-12-05 | de36f913ab0a7778cf95f03161299f805a52194df2d9ecc51d1d47280555a062 | 176540 | ok (HTTP 200 on retry; first attempt 403) |
| fincon_official.html | https://nationalfinanceconference.ie/ | 2026-12-05 | a29b308c79094886af55326d5ca42612b964ca4f88f5a38d41497f20989d6cbe | 309388 | ok (HTTP 200) — visible body is JavaScript-rendered ("Loading site"); the cited claims live in the captured page title, meta description and structured event data |
| knowledgesummit_official.html | https://www.knowledgesummitdublin.com/ | 2026-12-05 | b9bad227c04f60477c8af158bbee2e426f41010b70f3ddf219b47ef392281ef8 | 1688974 | ok (HTTP 200) |
| nextgen_official.html | https://www.qubevents.com/nextgen-payments-regtech-dublin | 2026-12-05 | 526558380d8fd3beab771c056b8804adbeecb7ad0ec488d61bc1e1cee0dda938 | 2640989 | ok (HTTP 200) — visible 17 June 2027 vs metadata-layer 10 June 2027 conflict; flagged in the record |
| dublinpride_parade.html | https://dublinpride.ie/parade/ | 2026-12-05 | f8a202ef04aca502fdc9c5cb682babd0f9dc0096be887795216d38d7dba2fe32 | 137620 | ok (HTTP 200) |
| dublinpride_official.html | https://dublinpride.ie/ | 2026-12-05 | d8c7a1fee76a0fbd5ba633c35b34972a3057747e62c0f8730654910f80b164d3 | 70315 | ok (HTTP 200) |
| dublinmarathon_dates.html | https://irishlifedublinmarathon.ie/2027-event-dates-entry-information/ | 2026-12-05 | 28404d4eb0db920c267a578541f769dab9ff5311a33a48ea18684ab10447d5d3 | 310015 | ok (HTTP 200 on retry; first attempt 502) |
| dublinmarathon_article.html | https://irishlifedublinmarathon.ie/entry-dates-and-details-announced-for-2027-irish-life-dublin-marathon-and-irish-life-dublin-race-series/ | 2026-12-05 | a8dad146c1ff6011c368af90a4e028bf329a9f8dce6019cd5a87e491961739db | 221712 | ok (HTTP 200 on retry; first attempt 502) |
| dublintechweek_programme_2027.html | https://dublintechweek.com/events-programme-2027/ | 2026-12-05 | 42957d6b03ef9a1b3b239c4b627fbbca62d4f058226819c06357c8bd2de81214 | 95055 | ok (HTTP 200) — Dublin Tech Week 2027 umbrella programme; host event is Dublin Tech Summit 2027 |

## School-holiday pass captures (evidence for school_holiday_research.json)

| file | url | accessed_on | sha256 | bytes | status |
|---|---|---|---|---|---|
| circular-0018-2026.pdf | https://assets.gov.ie/static/documents/2602a673/2026.01.30_FINAL_Circular_SSY_2026.29_30_Jan_2026_English.pdf | 2026-12-05 | 542b2bfef3a91814640f08ee652bc2d93ffe839079b2d72b15120578ab7eb6a0 | 287637 | ok (HTTP 200) — byte-identical (sha256) to the copy the skill tree's references/ie-captures/MANIFEST.json records for the same URL (read-only cross-reference) |
| circular-0018-2026.txt | https://assets.gov.ie/static/documents/2602a673/2026.01.30_FINAL_Circular_SSY_2026.29_30_Jan_2026_English.pdf | 2026-12-05 | 6d6e29003e25539dcf931ddff597cebb6e7e4a0c68f5bb8b470adff3ae0757dc | 19080 | derived text layer of circular-0018-2026.pdf (line-joined; words/order unchanged) — the PDF remains the official capture |
| gov-ie-school-holiday-dates.html | https://www.gov.ie/en/department-of-education/services/school-holiday-dates/ | 2026-12-05 | 867055ad83446a03fde5dfb407e2951e58920c323e5af52a7c22cf6e517c18ec | 341285 | ok (HTTP 200 live) — the November curation of this page needed an Internet Archive snapshot; the live page answered from this host |

## Discovery-layer captures (discovery/corroboration only; never evidence per references/event_sources.md)

| file | url | accessed_on | sha256 | bytes | status |
|---|---|---|---|---|---|
| token2049_hub.html | https://www.token2049.com/ | 2026-12-05 | e22bf1cd2ecc59b8cedc1c1a6d3cfc7f46e33b5e390e4fa4fb721ba770de4434 | 70693 | ok (HTTP 200) — 2027 editions are Dubai/New York/Singapore only; byte-identical (sha256) to the London card's hub capture |
| icaimlce_theiier.html | https://www.theiier.org/Conference/33737/rules-and-regulations | 2026-12-05 | 090d6aa07f3d2a3e0adb6fe390507c217bc14ab30b35787a2aa1472cd6e38cef | 65233 | ok (HTTP 200) — ICAIMLCE 2027 organiser page (disposition below) |
| womentech_ccd.html | https://www.theccd.ie/event/women-in-tech-dublin/ | 2026-12-05 | 824df12c911bec48ecf415103a2c3d659be6e6e57fd4a3c409558bd4da863fba | 184970 | ok (HTTP 200) — returns the venue's general events listing; no Women in Tech entry on it (disposition below) |
| discovery_allconf_ie.html | https://all-conf.com/en/topics/data/ie/ | 2026-12-05 | 92fe980aec0882540370a81ccae5a4700702ef5dae60823f90e4a26cbc16578f | 12229 | ok (HTTP 200) — Ireland data/AI events listing; led to the job-fair, OutGeekWomen, Disrupt Dublin and NMSC checks |
| discovery_eventbrite_wit.html | https://www.eventbrite.com/e/women-in-tech-dublin-outgeekwomen-tickets-1545448852119 | 2026-12-05 | 8035a052edb20266d2ef7a8a98a1d50e7b70a52ca43a0235fe2fbc939a3700eb | 202218 | ok (HTTP 200) — OutGeekWomen "Women in Tech Dublin" 27 Apr 2027 listing (disposition below) |
| discovery_disrupthr_dublin.html | https://disrupthr.co/city/dublin/ | 2026-12-05 | e9986561a79f7537833e0c0080fbbe66399f4d539f70a7848c08fa4605473bfe | 67807 | ok (HTTP 200) — DisruptHR Dublin 4 Mar 2027 (disposition below) |
| discovery_nmsc_official.html | https://manufacturingevent.com/faqs | 2026-12-05 | ad136f380e0855a12154b5472873161bc8c858718f7c204fd9b193eca9aabf46 | 221370 | ok (HTTP 200) — National Manufacturing & Supply Chain Expo official FAQ (disposition below) |
| discovery_devevents_blockchain.html | https://dev.events/EU/IE/Dublin/blockchain | 2026-12-05 | ea7a51de2bedc7871851a013653285f3b446021cd99ac189228514a40c06e54d | 33012 | ok (HTTP 200) — Dublin crypto/blockchain conference listing; its one 2027 Dublin entry is the NextGen forum (corroborates the official-page check above; listing dates are not evidence) |
| dublintechweek.html | https://dublintechweek.com/ | 2026-12-05 | 93003d2772d4a9a281a6bfdf7f10566733fb96be856187df5eca87367e62181f | 104108 | ok (HTTP 200) — Dublin Tech Week home (umbrella context for the DTS record) |

## Access-failure captures (kept for the audit trail; not evidence)

| file | url | accessed_on | sha256 | bytes | status |
|---|---|---|---|---|---|
| ethdublin_archive.html | https://web.archive.org/web/2026/https://ethdublin.io/ | 2026-12-05 | 2c86aa2799cd4361d2351a958b21112aadce032f6558bcf6b2b5de0829e6e138 | 2620 | 404 — no Internet Archive snapshot exists |
| womentech_global.html | https://www.womentech.net/women-tech-conference | 2026-12-05 | efc0179b694a55404e9e88f7ad97d70d5ca3df81a0d17c70e933653be490272e | 6049 | 403 challenge page |

Also kept: `ethdublin.html.err` and `ethdublin_www.html.err` (curl error 35, OpenSSL "tlsv1 unrecognized
name" — the live ethdublin.io host could not be reached over TLS on 2026-12-05). ETHDublin's 2027 dates and
status stay unknown (access-blocked); see `school_holiday_research.json` → `adjacent_events.hackathon_check`.

## Dispositions — checked, deliberately NOT recorded

- **TOKEN2049 (any 2027 Dublin edition)** — the official hub prints "Join us in Dubai", "Join us in New
  York" and "Join us in Singapore" for 2027; the string "Dublin" appears 0 times in the hub capture. No
  Dublin edition announced. Not recorded; no date extrapolated from other editions. (token2049_hub.html)
- **ICAIMLCE 2027 (TheIIER)** — the organiser's own page prints "01st - 02nd June 2027", "Dublin,Ireland"
  and "Organized by: TheIIER", but describes the event as "a premier, annual forum for researchers and
  scholars from multiple disciplines", the same page lists 13 IC-conference codes under "Other Tracks"
  (ICAIMLCE among them), and the captured rules page prints no conference venue. A multi-discipline conference series
  without AI-specific crowd evidence does not meet the `related` topic-and-crowd rule, and it is not a
  major-city logistics event. Not recorded. (icaimlce_theiier.html)
- **Women in Tech Dublin (2027 edition)** — the Convention Centre Dublin's women-in-tech event URL returns
  the venue's general events listing; the captured page contains no Women in Tech entry (the string "women"
  appears 0 times) and lists no dated 2027 Dublin Women in Tech edition. The global organiser site
  (womentech.net) returned HTTP 403 on fetch. No official dated 2027 Dublin edition found. Not recorded.
  (womentech_ccd.html, womentech_global.html)
- **Women in Tech Dublin - OutGeekWomen (27 April 2027)** — the Eventbrite listing prints "Not another
  networking event", "Every team in the room is hiring, and they come to pitch to you." and "five-minute
  pitches from CTOs and hiring teams" — a hiring/networking evening. The networking-only exclusion applies.
  Not recorded. (discovery_eventbrite_wit.html)
- **Dublin Tech Job Fair 2027 (27 May 2027)** — listed in the all-conf discovery capture with machine date
  2027-05-27. A job fair; the job-fair exclusion applies. Not recorded. (discovery_allconf_ie.html)
- **Disrupt Dublin 7.0 (4 March 2027)** — the DisruptHR city page prints "Thursday, March 4, 2027" at
  "Personio Dublin", organised by "HR Gazette" and "A Better HR Business" — an evening of rapid-fire talks
  on the future of work. Not a DeAI-relevant topic or crowd. Not recorded.
  (discovery_disrupthr_dublin.html)
- **National Manufacturing & Supply Chain Expo 2027 (19–20 May 2027)** — the official FAQ prints "19–20
  May 2027 at RDS Simmonscourt, Dublin, Ireland." and "The eight specialist stages cover 3D printing and
  precision engineering; automation and robotics; the future of work; lean, productivity and continuous
  improvement; renewable energy; supply chain and logistics; sustainability; and digital transformation and
  AI." — a manufacturing/supply-chain expo (the all-conf "Digital Transformation & AI @ NMSC Conference &
  Exhibition 2027" entry is one of its stages). The crowd is manufacturing professionals; neither
  DeAI-relevant nor a major-city logistics event. Not recorded.
  (discovery_nmsc_official.html, discovery_allconf_ie.html)
- **Other all-conf Ireland listings checked and not recorded** — names, dates and cities as printed in the
  discovery capture: Data Centres & Critical Infrastructure @NCS 2027 (7–8 Apr 2027, infrastructure topic);
  TempWeb 2027 (10–11 May 2027, an academic web-analytics workshop); European Power Platform Conference
  2027 (14–17 Jun 2027, low-code platform topic); SPELLL 2027 (Galway — not Dublin); Tech Talk - Space
  (Cork — not Dublin); 5th International Digital Health Summer School 2027 (Maynooth — not Dublin);
  France–Ireland Innovation Meetup (9 Dec 2026 — outside 2027). None meets the related topic-and-crowd rule
  or the major_other logistics rule. (discovery_allconf_ie.html)
- **Irish Life Dublin Race Series legs** — the official dates page prints "The Irish Life Dublin Race
  Series returns in 2027 with three events taking place from July to September." with the legs "Irish Life
  Fingal 10K" ("Sunday 11 July 2027", "Swords"), "Irish Life Frank Duffy 10 Mile" ("Saturday 14 August
  2027", "Phoenix Park") and "Irish Life Dublin Half Marathon" ("Sunday 19 September 2027", "Phoenix
  Park"). These are smaller-scale legs; the printed materiality evidence (22,500-runner capacity,
  city-centre start) belongs to the Marathon, so only the Marathon is recorded as `major_other`. The
  series-leg dates stay available in the capture for build-time use. Not recorded as separate records.
  (dublinmarathon_dates.html)
- **Dublin Tech Week umbrella (21–28 May 2027)** — the programme page prints "Taking place from 21-28 May
  2027, it includes tech conferences, open houses, innovation showcases, hackathons, and community
  meetups". Cited inside the Dublin Tech Summit record as the host-week context, not a separate record
  (avoids double-counting one ecosystem week). (dublintechweek_programme_2027.html)
- **Events in other cities** — events in other cities or counties that surfaced during discovery were
  outside the Dublin city scope and were not recorded.

## Adjacent events

See `school_holiday_research.json` → `adjacent_events` (research evidence only; adjacent-event records live
only in the calendar-context input at build time, never in `calendar_conflicts.json`). Same-city candidates
with official organiser-dated 2027 evidence: ICSE 2027, Dublin Tech Summit 2027 and Knowledge Summit Dublin
2027 (each `opportunity_kind: ai`, `status: confirmed`, no rail field — same city). FinCon 2027 and the
NextGen forum are fintech-topic calendar records; the adjacent-event `opportunity_kind` enum (ai | web3 |
tech_hackathon) has no fintech value, so they are not adjacent candidates in this pass. ETHDublin is
access-blocked (unknown). Different-city adjacent events are not scoped in this research-only pass: no
venue is selected and no dates are fixed, and a different-city row requires a published direct main-station
rail itinerary at build time.