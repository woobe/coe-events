#!/usr/bin/env python3
"""Build events.json, city_input.json, calendar_conflicts.json for Doha 2027 (card t_ceb7d20a).

Every quoted span is extracted verbatim from the capture text (captures/text/*.txt)
or raw bytes (mode 'raw') at build time and asserted present — never from memory.
Run from research/doha/2027/.
"""
import json, re, sys, os

ACCESSED_ON = "2026-12-12"
CITY_SLUG = "doha-qa"
TEXT_DIR = "captures/text"

def load_text(slug):
    p = os.path.join(TEXT_DIR, slug + ".txt")
    return open(p, encoding="utf-8").read()

def load_raw(slug):
    name = slug if slug.endswith((".html", ".txt", ".pdf")) else slug + ".html"
    return open(os.path.join("captures", name), encoding="utf-8", errors="replace").read()

def extract(slug, mode, pattern):
    """Extract the matched quote verbatim; fail loudly if absent."""
    hay = load_raw(slug) if mode == "raw" else load_text(slug)
    m = re.search(pattern, hay, re.S)
    if not m:
        raise SystemExit(f"QUOTE MISS [{mode}] {slug}: {pattern!r}")
    return m.group(0)

# ---------------------------------------------------------------- events ----
# Each spec: (event_id, name, start, end, venue, relevance_class, kind,
#             severity, source_url, source_title, [(slug, mode, pattern), ...],
#             class_support, verification_questions)
EVENTS = [
    dict(
        event_id="doha-ev-wsq-2027",
        event_name="Web Summit Qatar 2027 (fourth edition)",
        start_date="2027-01-31", end_date="2027-02-03",
        venue="Doha Exhibition and Convention Center (DECC), Doha",
        relevance_class="ai", kind="related", severity="high",
        source_url="https://qatar.websummit.com/",
        source_title="Web Summit Qatar | Doha | January 31 - February 3, 2027 (qatar.websummit.com)",
        quotes=[
            ("websummit_qatar_home", "text", r"Returning to Doha from January 31 to February 3, 2027\. Join us\."),
            ("websummit_qatar_home", "text", r"Doha • Jan 31 - Feb 3, 2027"),
            ("websummit_ai_track", "text", r"AI Summit \| Web Summit Qatar \| January 31 - February 3, 2027"),
            ("websummit_ai_track", "text", r"Reasoning, agentic systems, and the open-source battlefront"),
            ("websummit_ai_track", "text", r"The agentic era"),
            ("qna_wsq_strategic_meeting", "text", r"preparations continue for its fourth edition, which will take place from 31 January to 3 February 2027"),
            ("peninsula_wsq", "text", r"Web Summit Qatar will bring more than 30,000 founders, investors and tech leaders to the Doha Exhibition and Convention Center \(DECC\) from January 31 to February 3, 2027\."),
            ("gulftimes_runway", "text", r"from vibe coding and venture capital to the Gulf.s economic diversification and AI"),
            ("websummit_qatar_en", "raw", r"Join 30,000\+ founders, investors, and global media in Doha"),
            ("visitqatar_calendar", "text", r'"startDate":\{[^}]*"iso":"2027-01-31"\}.{0,2000}?"name":"web-summit-qatar-2027"'),
            ("visitqatar_calendar", "text", r'"name":"web-summit-qatar-2027".{0,500}?"title":"Web Summit Qatar 2027".{0,300}?"location":"Doha Exhibition & Convention Center"'),
        ],
        class_support=("The organiser's own site prints the 2027 dates (home page and AI Summit track page) and the AI class is "
                       "supported by the track page body — 'AI's next act', 'Reasoning, agentic systems, and the open-source "
                       "battlefront', 'The agentic era', 'The ROI of AI' — not by the title alone. QNA (official news agency) "
                       "confirms the fourth edition, 31 January to 3 February 2027. The Peninsula and Gulf Times print the DECC "
                       "venue and 30,000+ scale; Gulf Times quotes the organisers on 'vibe coding and venture capital to the "
                       "Gulf's economic diversification and AI'. Travel impact: 30,000+ attendees at DECC — the region's largest "
                       "tech event week in Doha."),
        verification_questions=[
            "Confirm the January 31 - February 3, 2027 dates, DECC venue, ticketed format and AI-track programme with the Permanent Web Summit Organising Committee before any travel booking.",
        ],
    ),
    dict(
        event_id="doha-ev-qef-2027",
        event_name="Qatar Economic Forum 2027 (Powered by Bloomberg)",
        start_date="2027-04-27", end_date="2027-04-29",
        venue="unpublished (Doha; the organiser page prints the city only)",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://www.qatareconomicforum.com/",
        source_title="Qatar Economic Forum (qatareconomicforum.com)",
        quotes=[
            ("qef_home", "text", r"The Qatar Economic Forum, Powered by Bloomberg, returns to Doha on April 27–29, 2027"),
            ("qef_home", "text", r"one of the world.s most important events dedicated to global business and investment"),
            ("qef_home", "text", r"Technology Hype & Reality AI is now an economic bet, not a tech experiment"),
            ("eatdoha_events", "text", r"Qatar Economic Forum, Powered by Bloomberg 2027 27 to 29 April 2027"),
        ],
        class_support=("The organiser site (Powered by Bloomberg) prints the April 27-29, 2027 return to Doha and the "
                       "global-business framing; the same page carries an AI-themed session ('Technology Hype & Reality — "
                       "AI is now an economic bet, not a tech experiment'). Not a topic event for a CoE audience; retained as "
                       "major travel impact: heads of state, central-bank governors and global CEOs over three days — hotel "
                       "and transport demand across Doha. No venue printed at access time."),
        verification_questions=[
            "Confirm the April 27-29, 2027 dates and venue with the organisers; the 2026 edition ran in a different month, so the 2027 schedule move should be re-verified.",
        ],
    ),
    dict(
        event_id="doha-ev-wta-2027",
        event_name="Qatar Open (WTA 1000) Doha 2027",
        start_date="2027-02-07", end_date="2027-02-13",
        venue="Khalifa International Tennis and Squash Complex, Doha",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://wtatennis.com/tournaments/1003/doha/2027",
        source_title="Qatar Doha Bank Open 2027 Overview | WTA Official (wtatennis.com)",
        quotes=[
            ("wta_doha_2027", "text", r"Level WTA 1000 Duration February 7 - February 13, 2027 Location DOHA , Qatar"),
            ("wta_doha_2027", "text", r"Doha Bank Open 2027 DOHA • Qatar Official Website Hard Starts in 57 Days Feb 7 - Feb 13, 2027"),
            ("wta_doha_2027", "text", r"hosted at the Khalifa International Tennis and Squash Complex in Doha since 2008"),
            ("visitqatar_calendar", "text", r'"startDate":\{[^}]*"iso":"2027-02-07"\}.{0,2200}?"name":"qatar-totalenergies-open-2027"'),
            ("visitqatar_calendar", "text", r'"name":"qatar-totalenergies-open-2027".{0,500}?"title":"Qatar TotalEnergies Open 2027".{0,300}?"location":"Khalifa International Tennis and Squash Complex"'),
            ("visitqatar_calendar", "text", r"Experience world-class tennis as the biggest stars compete at the Qatar Open in Doha!"),
        ],
        class_support=("WTA's official tournament page prints the WTA 1000 level, the February 7-13, 2027 duration, the Doha "
                       "location and the Khalifa International Tennis and Squash Complex venue ('hosted ... since 2008'). The "
                       "Visit Qatar calendar (official DMO) corroborates the same dates and venue under the name 'Qatar "
                       "TotalEnergies Open 2027'. Naming conflict logged: the WTA page title prints 'Doha Bank Open 2027' "
                       "while its body and Visit Qatar use 'Qatar TotalEnergies Open' — both versions retained, never combined. "
                       "Major travel impact: a WTA 1000 week at West Bay — hotel and transport demand; coincides with Sports "
                       "Day (9 February 2027, attested QA public-holiday row — reference only)."),
        verification_questions=[
            "Confirm the official 2027 tournament name (WTA page title prints 'Doha Bank Open 2027'; body and Visit Qatar print 'Qatar TotalEnergies Open') and the February 7-13, 2027 dates with the Qatar Tennis Federation.",
        ],
    ),
    dict(
        event_id="doha-ev-atp-2027",
        event_name="Qatar ExxonMobil Open 2027 (ATP 500)",
        start_date="2027-02-15", end_date="2027-02-20",
        venue="Doha (Khalifa International Tennis and Squash Complex per the shared Qatar Open venue listing; ATP 2027 venue confirmation pending)",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://www.tennistv.com/tournaments/451_2027/doha",
        source_title="Tennis TV — ATP 2027 tournaments: Qatar ExxonMobil Open, Doha (tennistv.com)",
        quotes=[
            ("tennistv_doha_2027", "text", r"All Tournaments 2027 Qatar ExxonMobil Open More Info Doha Mon, 15 Feb - Sat, 20 Feb 46 Matches Hard Court"),
            ("qtf_tennis", "text", r"Qatar Tennis Federation Open main menu Qatar ExxonMobil Open Qatar TotalEnergies Open"),
            ("wta_doha_2027", "text", r"has been hosted at the Khalifa International Tennis and Squash Complex in Doha since 2008"),
        ],
        class_support=("Tennis TV (ATP Media's official platform) prints the 2027 tournament list with the Qatar ExxonMobil "
                       "Open in Doha, Mon 15 Feb - Sat 20 Feb, hard court. The Qatar Tennis Federation site operates both Doha "
                       "tournaments (menu quote). The WTA page's shared-venue line ('hosted at the Khalifa International Tennis "
                       "and Squash Complex in Doha since 2008') supports the venue for the Qatar Open identity; the ATP-specific "
                       "2027 venue is not printed on the captured pages. Blocked source: atptour.com returned a CAPTCHA shell "
                       "for the 2027 calendar PDF and /en/tournaments (captures atp_calendar_2027.pdf, atp_calendar_2027_v2.pdf, "
                       "atp_tournaments_jina.txt); the PDF's search-index rendering lists DOHA in the 15-Feb week — "
                       "corroborating only, not captured. Major travel impact: back-to-back tennis week after the WTA 1000 at "
                       "the same complex — hotel and transport demand."),
        verification_questions=[
            "Confirm the February 15-20, 2027 dates and the exact venue (Khalifa International Tennis and Squash Complex) with the Qatar Tennis Federation / ATP once the 2027 order of play is published.",
        ],
    ),
    dict(
        event_id="doha-ev-qm-2027",
        event_name="Qatar Masters 2027 (DP World Tour)",
        start_date="2027-02-03", end_date="2027-02-06",
        venue="Doha Golf Club, Doha",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://www.europeantour.com/dpworld-tour/qatar-masters-2027/",
        source_title="Qatar Masters 2027 - DP World Tour (europeantour.com)",
        quotes=[
            ("qatar_masters_2027", "text", r"Shop 03 - 06 Feb 2027 Qatar Masters Doha GC, Doha, Qatar"),
        ],
        class_support=("The official DP World Tour tournament page prints '03 - 06 Feb 2027 Qatar Masters Doha GC, Doha, "
                       "Qatar'. Major travel impact: international professional golf week at Doha Golf Club — hotel and "
                       "transport demand; its opening day (3 February) coincides with Web Summit Qatar's final day "
                       "(31 January - 3 February), stacking the same-week hotel demand."),
        verification_questions=[
            "Confirm the February 3-6, 2027 dates and Doha Golf Club venue with the DP World Tour / Qatar Golf Association.",
        ],
    ),
    dict(
        event_id="doha-ev-marathon-2027",
        event_name="Doha Marathon by Ooredoo 2027 (15th edition)",
        start_date="2027-01-15", end_date="2027-01-15",
        venue="Hotel Park, Doha (corniche route)",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://dohamarathonooredoo.com/en/",
        source_title="Ooredoo Marathon 2027 | Join the Premier Doha Marathon (dohamarathonooredoo.com)",
        quotes=[
            ("doha_marathon", "text", r"The 15th edition of the Doha Marathon by Ooredoo, scheduled for 15 January 2027, is set to be the largest ever\. With over 25,000 participants expected"),
            ("doha_marathon", "text", r"Starting and finishing at Hotel Park, the marathon route along Doha.s picturesque corniche"),
            ("visitqatar_calendar", "text", r"The 15th edition will be the biggest yet, with over 20,000 attendees and activities for all\."),
        ],
        class_support=("The organiser site prints the 15 January 2027 date, the 15th-edition scale ('over 25,000 participants "
                       "expected') and the Hotel Park start/finish with a corniche route. The Visit Qatar calendar (official "
                       "DMO) corroborates the date and venue with 'over 20,000 attendees' — both scale versions retained, "
                       "never combined. Major travel impact: corniche road closures and 20-25k runners on race morning; "
                       "January hotel demand; sits inside the QIFF window (13-23 January, Lusail)."),
        verification_questions=[
            "Confirm the 15 January 2027 date, the corniche route and road-closure plan with the organiser; the 25,000 (organiser) vs 20,000 (Visit Qatar) attendance figures should be reconciled.",
        ],
    ),
    dict(
        event_id="doha-ev-qoc-half-2027",
        event_name="Qatar Olympic Committee Half Marathon 2027",
        start_date="2027-01-29", end_date="2027-01-29",
        venue="Lusail Boulevard, Lusail",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://visitqatar.com/intl-en/events-calendar",
        source_title="Qatar Calendar — Visit Qatar (official DMO events calendar) (visitqatar.com)",
        quotes=[
            ("visitqatar_calendar", "text", r"Get ready for the Qatar Olympic Committee Half Marathon 2027, taking place on 29 January 2027 in Lusail, Qatar!"),
            ("visitqatar_calendar", "text", r"the event offers four exciting race distances: 21KM, 10 KM, 5 KM, and 1 KM"),
            ("visitqatar_calendar", "text", r"QAR 500,000 total prize pool"),
            ("visitqatar_calendar", "text", r'"startDate":\{[^}]*"iso":"2027-01-29"\}.{0,2800}?"name":"qatar-olympic-committee-half-marathon-2027"'),
            ("visitqatar_calendar", "text", r'"name":"qatar-olympic-committee-half-marathon-2027".{0,500}?"title":"Qatar Olympic Committee Half Marathon 2027".{0,300}?"location":"Lusail Boulevard"'),
        ],
        class_support=("The official Visit Qatar calendar prints the 29 January 2027 date, the Lusail venue, the four race "
                       "distances and the QAR 500,000 prize pool. Blocked source: olympic.qa (Qatar Olympic Committee) "
                       "returned 403 on the registration-announcement page and no Wayback snapshot exists (404) — the QOC's "
                       "own 'Friday, 29 January 2027, at Lusail Boulevard' wording appears only in search results, not "
                       "captured. Major travel impact: Lusail Boulevard closures for a multi-distance road race; the same "
                       "week as Art Basel Qatar (28-30 January, Msheireb)."),
        verification_questions=[
            "Confirm the 29 January 2027 date and Lusail Boulevard route with the Qatar Olympic Committee (olympic.qa blocked at capture time).",
        ],
    ),
    dict(
        event_id="doha-ev-artbasel-2027",
        event_name="Art Basel Qatar 2027",
        start_date="2027-01-28", end_date="2027-01-30",
        venue="Msheireb Downtown Doha (M7 and the Doha Design District)",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://www.artbasel.com/qatar",
        source_title="Qatar - Art Basel (artbasel.com)",
        quotes=[
            ("artbasel_qatar", "text", r"Welcome, January 28-30, 2027 Qatar"),
            ("artbasel_qatar", "text", r"Art Basel Qatar Jan 28 - 30, 2027 Get tickets"),
            ("artbasel_qatar", "raw", r"M7 and in the Doha Design District\."),
            ("visitqatar_calendar", "text", r'"startDate":\{[^}]*"iso":"2027-01-28"\}.{0,2000}?"name":"art-basel-qatar"'),
            ("visitqatar_calendar", "text", r'"name":"art-basel-qatar".{0,500}?"title":"Art Basel Qatar".{0,300}?"location":"Msheireb Downtown Doha"'),
            ("visitqatar_calendar", "text", r"Art Basel Qatar offers an unparalleled gateway for outstanding artistic talent from the Global South and beyond\."),
        ],
        class_support=("Art Basel's official page prints 'Welcome, January 28-30, 2027' and the venue line 'M7 and in the "
                       "Doha Design District' (raw capture; the venue text sits inside a script block, quoted raw). The Visit "
                       "Qatar calendar corroborates the 28-30 January 2027 dates and 'Msheireb Downtown Doha' location. Major "
                       "travel impact: international art fair with galleries and VIP buyers in Msheireb — hotel demand in "
                       "downtown Doha; the same week carries the QOC Half Marathon (29 January) and the Web Summit Qatar "
                       "opening (31 January)."),
        verification_questions=[
            "Confirm the 28-30 January 2027 public dates (secondary listings mention 26-27 January preview days — not captured) and the M7 / Doha Design District venue with Art Basel Qatar.",
        ],
    ),
    dict(
        event_id="doha-ev-ironman-2027",
        event_name="IRONMAN 70.3 Doha 2027 (inaugural edition)",
        start_date="2027-03-18", end_date="2027-03-20",
        venue="Old Doha Port, Doha",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://visitqatar.com/intl-en/events-calendar/ironman",
        source_title="IRONMAN 70.3 — Visit Qatar event page (visitqatar.com)",
        quotes=[
            ("visitqatar_ironman", "text", r"18 - 20 March 2027 IRONMAN 70.3 Doha"),
            ("visitqatar_ironman", "text", r"Taking place at Old Doha Port, this iconic race challenges participants across swimming, cycling, and running"),
            ("visitqatar_ironman", "text", r"Part of the world.s largest triathlon series An iconic triathlon weekend"),
        ],
        class_support=("The official Visit Qatar event page prints the 18-20 March 2027 race weekend, the Old Doha Port "
                       "venue and the 'world's largest triathlon series' framing. Blocked sources: ironman.com returned 403 "
                       "(block shell captured); the r.jina.ai reader returned a CAPTCHA shell; Wayback returned 402 for the "
                       "live URL and the December 2025 snapshot (captured) prints 'TBD January 16, 2027' — superseded by the "
                       "Visit Qatar listing. iloveqatar.net returned 403 with no Wayback snapshot. Major travel impact: "
                       "triathlon weekend — swim/bike/run course closures around Old Doha Port and West Bay; hotel demand; "
                       "the inaugural edition adds promotional weight."),
        verification_questions=[
            "Confirm the 18-20 March 2027 dates, the Old Doha Port course and the race-day schedule with IRONMAN / Visit Qatar (ironman.com blocked at capture time).",
        ],
    ),
    dict(
        event_id="doha-ev-fiba-2027",
        event_name="FIBA Basketball World Cup Qatar 2027",
        start_date="2027-08-27", end_date="2027-09-12",
        venue="Doha (Duhail Arena, Al Attiyah Arena, Al Janoub Arena, Lusail Arena)",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://www.fiba.basketball/en/events/fiba-basketball-world-cup-2027",
        source_title="FIBA Basketball World Cup 2027 in Qatar - Official Website (fiba.basketball)",
        quotes=[
            ("fiba_wc_2027", "text", r"FIBA Basketball World Cup 2027 in Qatar - Official Website \| FIBA Basketball 27 Aug 12 Sept 2027"),
            ("fiba_wc_2027", "text", r"Be part of the first-ever World Cup in the region Tickets Available Now"),
            ("fiba_venues_news", "text", r"The four venues set to be used in Doha are: Duhail Arena , Al Attiyah Arena , Al Janoub Arena and finally Lusail Arena , which will be the setting for the title game\."),
            ("fiba_venues_news", "text", r"92 games during the competition, with the action starting on August 27 and concluding on September 12"),
            ("visitqatar_calendar", "text", r"Qatar will host the historic FIBA Basketball World Cup 2027, with 32 teams competing for glory and Olympic spots!"),
        ],
        class_support=("FIBA's official site prints the 27 Aug - 12 Sept 2027 window, the Doha host city and the "
                       "'first-ever World Cup in the region' framing; the FIBA venues news page prints the four Doha arenas "
                       "and the 92-game, 32-team scale ('largest edition ever hosted in a single city'). The Visit Qatar "
                       "calendar corroborates. Blocked source: AFP (9 December 2026, 'FIBA is adamant it will keep the 2027 "
                       "men's World Cup in Qatar') returned 403 — block shell captured. Major travel impact: 17 days of "
                       "basketball across four arenas — city-wide hotel, transport and crowd demand; the largest single-city "
                       "FIBA edition."),
        verification_questions=[
            "Confirm the 27 August - 12 September 2027 dates, the four-arena venue plan and ticketing scale with FIBA / QBF.",
        ],
    ),
    dict(
        event_id="doha-ev-f1-2027",
        event_name="Formula 1 Qatar Grand Prix 2027 (sprint weekend)",
        start_date="2027-12-03", end_date="2027-12-05",
        venue="Lusail International Circuit, Lusail",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://www.formula1.com/en/racing/2027/qatar",
        source_title="Qatar Grand Prix 2027 - F1 Race - Formula 1 (formula1.com)",
        quotes=[
            ("f1_qatar_gp_2027", "text", r"FIA FORMULA 1 QATAR AIRWAYS QATAR GRAND PRIX 2027 Schedule"),
            ("f1_qatar_gp_2027", "text", r"03 Dec Practice 1 13:30 - 14:30 03 Dec Sprint Qualifying 17:30 - 18:14 04 Dec Sprint 14:00 - 15:00 04 Dec Qualifying 18:00 - 19:00 05 Dec Race 16:00"),
            ("f1_qatar_gp_2027", "text", r"The Lusail International Circuit, located on the outskirts of the capital city of Doha"),
        ],
        class_support=("The official F1 race page prints the 2027 Qatar GP schedule — 3 Dec practice and sprint qualifying, "
                       "4 Dec sprint and qualifying, 5 Dec race — at the Lusail International Circuit 'located on the "
                       "outskirts of the capital city of Doha'. Major travel impact: sprint-format race weekend at Lusail "
                       "(~20 km from central Doha) — hotel and traffic demand across Doha/Lusail in December; the 2026 "
                       "edition ran 27-29 November 2026 (eatdoha capture, corroboration only)."),
        verification_questions=[
            "Confirm the 3-5 December 2027 dates and session times with Formula 1 / the QAF once the 2027 calendar is finalised.",
        ],
    ),
    dict(
        event_id="doha-ev-qiff-2027",
        event_name="Qatar International Food Festival 2027 (QIFF)",
        start_date="2027-01-13", end_date="2027-01-23",
        venue="Lusail Stadium Precinct, Lusail",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://visitqatar.com/intl-en/events-calendar",
        source_title="Qatar Calendar — Visit Qatar (official DMO events calendar) (visitqatar.com)",
        quotes=[
            ("visitqatar_calendar", "text", r'"startDate":\{[^}]*"iso":"2027-01-13"\}.{0,2100}?"name":"qatar-international-food-festival-2027"'),
            ("visitqatar_calendar", "text", r'"name":"qatar-international-food-festival-2027".{0,500}?"title":"Qatar International Food Festival 2027".{0,300}?"location":"Lusail Stadium"'),
            ("visitqatar_calendar", "text", r"Experience QIFF 2027 at Lusail Stadium Precinct with global food, live cooking, family entertainment"),
            ("eatdoha_events", "text", r"the 2027 edition moves from Stadium 974 to the Lusail Stadium precinct"),
        ],
        class_support=("The official Visit Qatar calendar prints the QIFF 2027 fragment with the 13-23 January 2027 dates and "
                       "the 'Lusail Stadium' location, plus the 'global food, live cooking, family entertainment' framing; "
                       "eatdoha (aggregator capture) corroborates the move from Stadium 974 to the Lusail Stadium precinct. "
                       "Major travel impact: an eleven-day festival at the Lusail Stadium precinct — Lusail hotel and traffic "
                       "demand; the Doha Marathon (15 January) sits inside the window."),
        verification_questions=[
            "Confirm the 13-23 January 2027 dates and the Lusail Stadium Precinct venue with the organisers (Ministry of Commerce / QIFF).",
        ],
    ),
    dict(
        event_id="doha-ev-halal-2027",
        event_name="Halal Expo 2027",
        start_date="2027-03-29", end_date="2027-03-31",
        venue="Qatar National Convention Centre (QNCC), Doha",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://visitqatar.com/intl-en/events-calendar",
        source_title="Qatar Calendar — Visit Qatar (official DMO events calendar) (visitqatar.com)",
        quotes=[
            ("visitqatar_calendar", "text", r"Halal Expo is an ideal international platform that enables participants from around the world to promote their halal products, whether consumer or non-consumer goods\."),
            ("visitqatar_calendar", "text", r'"startDate":\{[^}]*"iso":"2027-03-29"\}.{0,2000}?"name":"halal-expo"'),
            ("visitqatar_calendar", "text", r'"name":"halal-expo".{0,500}?"title":"Halal Expo".{0,300}?"location":"Qatar National Convention Center"'),
        ],
        class_support=("The official Visit Qatar calendar prints the Halal Expo at the Qatar National Convention Center with "
                       "29-31 March 2027 dates and the international-platform framing ('participants from around the world'). "
                       "eatdoha (aggregator capture) corroborates the 29-31 March 2027 window. Major travel impact: an "
                       "international trade exhibition at QNCC — exhibitor and visitor flows, Msheireb-area hotel demand; "
                       "shares the last week of March with ONE Championship (25-26 March, Aspire Dome)."),
        verification_questions=[
            "Confirm the 29-31 March 2027 dates and QNCC venue with the Halal Expo organisers.",
        ],
    ),
    dict(
        event_id="doha-ev-one-2027",
        event_name="ONE Championship 2027 (ONE 174: Qatar)",
        start_date="2027-03-25", end_date="2027-03-26",
        venue="Aspire Dome, Doha",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://visitqatar.com/intl-en/events-calendar/one-championship",
        source_title="ONE Championship 2027 — Visit Qatar event page (visitqatar.com)",
        quotes=[
            ("visitqatar_one", "text", r"26 March 2027 ONE Championship 2027 Experience the thrill of ONE Championship as it returns to Qatar\."),
            ("visitqatar_calendar", "text", r'"startDate":\{[^}]*"iso":"2027-03-25"\}.{0,2200}?"name":"one-championship-2027"'),
            ("visitqatar_calendar", "text", r'"name":"one-championship-2027".{0,500}?"title":"ONE 174: Qatar".{0,300}?"location":"Aspire Dome"'),
            ("visitqatar_calendar", "text", r"ONE Championship returns to Qatar, bringing world-class martial arts action, elite fighters, and thrilling matchups for an unforgettable night of combat sports\."),
        ],
        class_support=("Visit Qatar's official event page prints '26 March 2027 ONE Championship 2027 ... as it returns to "
                       "Qatar' at the Aspire Dome; the Visit Qatar calendar fragment prints ONE 174: Qatar at the Aspire "
                       "Dome with 25-26 March 2027 dates. DATE CONFLICT logged: the calendar fragment carries 25-26 March "
                       "while the event page prints 26 March only — both versions retained, never combined; ticketing is "
                       "'announced soon' per the event page. Major travel impact: international combat-sports event at the "
                       "Aspire Dome (West Bay) — hotel and traffic demand."),
        verification_questions=[
            "Resolve the 25-26 March vs 26 March 2027 date conflict with ONE Championship / Visit Qatar and confirm ticketing.",
        ],
    ),
    dict(
        event_id="doha-ev-designdoha-2026",
        event_name="Design Doha Biennial 2026 (5 Nov 2026 - 31 Jan 2027, spanning into the window)",
        start_date="2026-11-05", end_date="2027-01-31",
        venue="Fereej Al Asmakh, Doha (district-wide exhibitions)",
        relevance_class="other", kind="major_other", severity="none",
        source_url="https://designdoha.org.qa/en/biennial/",
        source_title="Biennial - Design Doha (designdoha.org.qa)",
        quotes=[
            ("designdoha_biennial", "text", r"Design Doha Biennial 2026 Opening 5 November 2026"),
            ("designdoha_biennial", "text", r"The 2026 edition builds on this foundation through three months of exhibitions, public commissions, awards and exchange\."),
            ("designdoha_biennial", "text", r"Discover more about the MENASA Region.s leading Design Biennial"),
            ("designdoha_calendar", "text", r"Until 31 January 2027"),
            ("designdoha_calendar", "text", r"Baseqat Collection 5 November 2026 - 31 January 2027"),
        ],
        class_support=("The official Design Doha site (Qatar Museums) prints the 2026 edition opening on 5 November 2026, the "
                       "'three months of exhibitions, public commissions, awards and exchange' scale and the 'MENASA Region's "
                       "leading Design Biennial' framing; the official calendar page prints runs 'Until 31 January 2027' and "
                       "'Baseqat Collection 5 November 2026 - 31 January 2027'. The edition therefore spans into the 2027 "
                       "window: the in-window portion is 1-31 January 2027. No 2027 edition dates are published at access "
                       "time (third-party listings reference a 'Biennial 2027' — unconfirmed). Major travel impact: "
                       "district-scale cultural programme activating Fereej Al Asmakh — central-Doha hotel and footfall "
                       "demand during January 2027, overlapping the Marathon, Art Basel and Web Summit weeks."),
        verification_questions=[
            "Confirm with Qatar Museums whether the biennial runs on a 2026-2028 cycle (next edition 2028) or whether a 2027 edition is planned; the 'Biennial 2027' references in third-party listings are unconfirmed.",
        ],
    ),
]

EXCLUDED = [
    {"name": "World Summit AI Qatar (Doha edition)", "listed_dates": "15-16 December 2026",
     "reason": "Series page prints the Doha edition as 15-16 December 2026 and lists the 2027 editions in Amsterdam and Montréal — no dated 2027 Doha event (qatar.worldsummit.ai captured)."},
    {"name": "Future AI Summit Qatar (FAIS), 3rd edition", "listed_dates": "30 November 2026",
     "reason": "Organiser page prints the 3rd edition on 30 November 2026, Mandarin Oriental Doha; no dated 2027 edition (qatar.futureaisummit.com captured)."},
    {"name": "Doha International Conference on AI & Security", "listed_dates": "30 October 2028",
     "reason": "Captured page prints the 2028 edition (30 October 2028, co-located Milipol Qatar); no 2027 date (dohaais.com captured)."},
    {"name": "IARED conference-mill lane (GCNBCDG 20-21 Jan; ICQABI 8-9 Jan; WCBAIISI 10-11 Jan; ICBDF 13 Jan; ICAGLLMBT 10-11 Apr; ICBNVDT 21-22 Apr; GCBRDCFG 13 May 2027)",
     "listed_dates": "Jan-May 2027, Doha",
     "reason": "Conference-mill CFP listings; the captured organiser page (iared.org GCNBCDG) prints no named venue (venue block returns a PHP 'Undefined variable' error) and federated-organisation boilerplate — excluded as generic paper-only academic listings."},
    {"name": "WRFER conference-mill lane (GCACBDT 12-13 Jan 2027 and related listings)", "listed_dates": "Jan 2027, Doha",
     "reason": "Second conference-mill lane (wrfer.org via allinternationalconference/allconferencealert listings; 582 conferences on the organiser network); generic 'Doha, Qatar' venue — excluded as generic listings."},
    {"name": "Qatar Esports Forum", "listed_dates": "12-19 January 2027, 3-2-1 Qatar Olympic and Sports Museum",
     "reason": "Niche domestic esports forum on the Visit Qatar calendar; limited international travel impact (visitqatar_calendar.html captured)."},
    {"name": "Global Champions Arabians Tour Doha", "listed_dates": "5 February 2027, Katara Cultural Village",
     "reason": "Single-day international equestrian stop; the calendar title carries a 2026 edition label against a 2027 date; limited travel impact (visitqatar_calendar.html captured)."},
    {"name": "Doha Winter Trade Fair", "listed_dates": "6-8 January 2027, DECC",
     "reason": "Domestic consumer trade fair ('the largest trade exhibition in Qatar' per the DECC site); limited international travel impact (decc_home.html + visitqatar_calendar.html captured)."},
    {"name": "Arabian Drag Racing League rounds", "listed_dates": "10-12, 14-23, 28-30 January 2027, Qatar Racing Club",
     "reason": "Domestic motorsport series rounds; limited travel impact (visitqatar_calendar.html captured)."},
    {"name": "Qatar Drift Championship / Free Style Drifting Championship rounds", "listed_dates": "Feb-Apr 2027 and 27 Aug-12 Sep 2027, Qatar Racing Club",
     "reason": "Domestic motorsport series rounds; limited travel impact (visitqatar_calendar.html captured)."},
    {"name": "Souq Waqif fairs (Equestrian Festival 13-23 Jan; Honey Exhibition 15 Jan; Dates Exhibition 27-29 Jan; Nuts and Dried Fruits 18-19 Feb; Eid Sweets 5 Mar 2027)",
     "listed_dates": "Jan-Mar 2027, Souq Waqif",
     "reason": "Local cultural/commercial fairs at Souq Waqif; limited travel impact (visitqatar_calendar.html captured)."},
    {"name": "Entertainment listings (Harry Potter in Concert 7-13 Feb QNCC; This is Michael 29 Jan QNCC; Sid Sriram Live 5 Feb QNCC; Laughtrip with Alex Calleja 20-22 Jan Holiday Inn; Candlelight 13 Dec-31 Jan; Peter Pan Panto 21 Nov-30 Apr; Cinderella Ballet 15 Jan U Venue; Bubble Planet 25 Nov-15 Mar)",
     "listed_dates": "various 2026-2027",
     "reason": "Concert, comedy, theatre and exhibition listings; routine entertainment outside the strict relevance scope (visitqatar_calendar.html captured)."},
    {"name": "Hosh Msheireb; Al Ghorrah for Literature and Arts", "listed_dates": "13-16 Jan and 14-18 January 2027",
     "reason": "Cultural programme listings with limited travel impact (visitqatar_calendar.html captured)."},
    {"name": "Samla International Race 2027", "listed_dates": "23 January 2027, Sealine",
     "reason": "Regional race at Sealine, outside the 50 km metro radius; limited city travel impact (visitqatar_calendar.html + qatar_sports_calendar_2627.html captured)."},
    {"name": "K7 – Khalifa Challenge", "listed_dates": "29 January 2027, Khalifa International Stadium",
     "reason": "Domestic running/functional event; limited travel impact (visitqatar_calendar.html captured)."},
    {"name": "Tarsheed Carnival 2027", "listed_dates": "24 January - 4 February 2027, Kahramaa Awareness Park",
     "reason": "Local carnival; limited travel impact (visitqatar_calendar.html captured)."},
    {"name": "Al Khor Challenge 2026", "listed_dates": "19 December 2026 - 3 January 2027",
     "reason": "2026 edition straddling the window start; domestic event (visitqatar_calendar.html captured)."},
    {"name": "Hospitality Qatar 2027 / Food Qatar 2027", "listed_dates": "12-14 October 2027 (per event listings)",
     "reason": "Dates published 'per event listings; confirm with organiser' only (eatdoha capture); absent from the Visit Qatar calendar capture; no dated organiser source."},
    {"name": "Doha Jewellery and Watches Exhibition; Katara International Hunting and Falconry Exhibition; Qatar 1812 KM FIA WEC", "listed_dates": "late Sep / Sep / Oct 2027, TBC",
     "reason": "Marked TBC on the eatdoha calendar capture; no dated organiser source at access date."},
    {"name": "2026 editions outside the window (MotoGP Qatar 6-8 Nov 2026; FIFA U-17 World Cup 19 Nov-13 Dec 2026; F1 Qatar GP 27-29 Nov 2026; Doha Film Festival 19-27 Nov 2026; Qatar T100 Triathlon Final 10-12 Dec 2026; FIP World Cup 2-7 Nov 2026)",
     "listed_dates": "Nov-Dec 2026",
     "reason": "2026 editions outside the 2027 window (eatdoha + qatar_sports_calendar_2627 captures); a stale 2026 listing is not a 2027 event."},
]

GAP = {
    "searched_on": ACCESSED_ON,
    "period_gaps": {
        "2027-01-01..12": "No included event before QIFF (13 January). The Doha Winter Trade Fair (6-8 Jan, domestic) and the Hosh Msheireb / Al Ghorrah cultural listings (excluded) are the only dated January items before 13 Jan. No topic-related (AI/ML/data-science/crypto/Web3/blockchain) event in early January.",
        "2027-02-21..28": "No included event after the ATP week (15-20 Feb). Global Champions Arabians Tour (5 Feb) and entertainment listings excluded.",
        "2027-03-01..06, 07..12, 13..17, 21..24, 27..28": "No included event around the Ironman weekend (18-20 Mar), ONE Championship (25-26 Mar, date conflict logged) and Halal Expo (29-31 Mar). The Eid al-Fitr envelope (7-12 Mar 2027) is an unknown/unpublished row in the QA holiday fragment (reference only). The mill lane (ICAGLLMBT 10-11 Apr is outside March) — no March mill events captured.",
        "2027-04-01..26": "No included event before the Qatar Economic Forum (27-29 Apr). The mill lane (ICAGLLMBT 10-11 Apr, ICBNVDT 21-22 Apr) was excluded as generic listings.",
        "2027-05": "No included event. The Doha International Book Fair 2027 (36th edition) is expected in May with exact dates unannounced (eatdoha capture; the 35th edition ran 14-23 May 2026). The mill lane GCBRDCFG (13 May) excluded. The Eid al-Adha envelope (15-19 May 2027) is an unknown/unpublished row (reference only). Hala Summer campaign opens from May 2027, dates not announced (eatdoha capture).",
        "2027-06": "No included event found. Searched: visitqatar.com events calendar (captured), eatdoha calendar (captured), sportstourismnews 2026-27 season article (captured), dohaforum.org (captured), qfc.qa events page (captured), qatar.worldsummit.ai (captured), dohafilm.com (captured). Museum/gallery summer programming noted but undated (eatdoha capture).",
        "2027-07": "No included event found across the same search set.",
        "2027-08-01..26": "No included event before the FIBA Basketball World Cup (27 Aug). Hala Summer Shopping Festival August 2027 partly TBC (eatdoha capture).",
        "2027-09-13..30": "No included event after the FIBA World Cup (12 Sep). Doha Jewellery and Watches Exhibition (late Sep, TBC) and Katara International Hunting and Falconry Exhibition (Sep, TBC) unannounced (eatdoha capture).",
        "2027-10": "No included event. Qatar 1812 KM FIA WEC (Oct 2027, TBC) and Hospitality/Food Qatar (12-14 Oct, 'per event listings' only) unconfirmed (eatdoha capture).",
        "2027-11": "No included event. Doha Film Festival 2027 (mid-to-late November expected, organiser has not confirmed dates — dohafilm.com/royist search results; the official DFI site carries the 2026 edition only). Design Doha Biennial 2026 spans INTO January 2027 but not November 2027.",
        "2027-12-01..02, 06..17, 19..31": "No included event beyond the F1 Qatar Grand Prix weekend (3-5 Dec). Doha Forum 2027 (December expected; the official site prints the 2026 edition, 5-6 December 2026, with no 2027 dates at access time — dohaforum.org captured). Qatar National Day (18 December 2027) is an attested QA public-holiday row (me-qa.json fragment — reference only, not re-derived).",
    },
    "crypto_web3_lane": ("EMPTY of dedicated dated events. Searched: qfc.qa events page (captured — no 2027 dates), "
                         "hashtagweb3.com (captured — lists Web Summit Qatar only, 'Hashtag Web3 is not the organizer'), "
                         "allconferencealert.com + allinternationalconference.com (mill CFP listings only: ICBDF 13 Jan, "
                         "GCNBCDG 20-21 Jan, GCBRDCFG 13 May 2027 — excluded as generic listings), travala.com (search "
                         "result — Web Summit Qatar only), visitqatar.com calendar + eatdoha calendar (captured — no crypto "
                         "event). The only crypto-adjacent dated event is Web Summit Qatar, whose organiser page supports an "
                         "AI track, not a dedicated crypto/Web3 track; conferencegrid.com's 'blockchain & web3 conference' "
                         "label is aggregator-only."),
    "data_science_lane": ("EMPTY of credible non-mill events. The January-April 2027 Doha 'AI conference' listings "
                          "(conferencealert.com: 99 conferences Dec 2026-May 2027, 'most in Doha and Al Wakrah') are "
                          "conference-mill CFP pages; luminik.io returned 403; allai.events (search result) confirms Qatar "
                          "AI events centre on DECC (Web Summit Qatar, World Summit AI)."),
    "unannounced_flagships": [
        "Doha Forum 2027 — December expected; official site (dohaforum.org, captured) prints the 2026 edition (5-6 December 2026) with no 2027 dates.",
        "Doha International Book Fair 2027 (36th edition) — May expected; exact dates unannounced (eatdoha capture; harabia 'expected' listing).",
        "Qumra 2027 (Doha Film Institute) — DFI official page (dohafilm.com, captured) prints the 2026 edition (19-24 March in person); no 2027 dates. Third-party 'from 27 March 2027' listings unconfirmed.",
        "Doha Film Festival 2027 — mid-to-late November expected; organiser has not confirmed dates.",
        "Premier Padel Qatar Major (Ooredoo Qatar Major) — postponed from 6-11 April 2026 (premierpadel.com/padel-magazine search results); 2027 edition details unannounced (iloveqatar, 13 Oct 2026 search result; page 403).",
        "World Summit AI Qatar 2027 — no dated Doha edition; the 2026 edition ran 15-16 December 2026 and the 2027 series editions listed are Amsterdam and Montréal (qatar.worldsummit.ai, captured).",
    ],
    "blocked_sources": [
        "gco.gov.qa — 403 on the live Web Summit Qatar overview page; Wayback snapshot 20261007000559 (7 Oct 2026) captured (gco_websummit_wayback.html) but its extracted text prints no 2027 dates.",
        "atptour.com — 403 CAPTCHA shell on the 2027 calendar PDF (captures/atp_calendar_2027.pdf, atp_calendar_2027_v2.pdf) and on /en/tournaments (atp_tournaments.html); r.jina.ai reader returned a CAPTCHA shell (atp_tournaments_jina.txt); Wayback CDX reported 'Temporarily Offline'. The PDF's search-index rendering lists DOHA in the 15-Feb week (ATP 500, Qatar ExxonMobil Open) — corroborating only, not captured.",
        "ironman.com — 403 block shell (ironman_doha.html); r.jina.ai reader CAPTCHA shell (ironman_jina.txt); Wayback 402 for the live URL; the December 2025 Wayback snapshot (ironman_doha_wb_dec2025.html, captured) prints 'TBD January 16, 2027' — superseded by the Visit Qatar 18-20 March 2027 listing.",
        "iloveqatar.net — 403 on the Ironman 2027 page; Wayback CDX empty (no snapshot).",
        "olympic.qa — 403 on the QOC Half Marathon media page; Wayback 404 (no snapshot).",
        "luminik.io — 403 on the AI/ML events listing.",
        "afp.com — 403 on the FIBA Qatar confirmation article (9 December 2026); block shell captured (afp_fiba_qatar.html).",
        "r.jina.ai — CAPTCHA/403 shells on atptour.com and ironman.com targets.",
    ],
}

# ------------------------------------------------------------- build files ----
events_out = []
conflicts_out = []
CLASH = {
    "doha-ev-wsq-2027": "Clash context: closes on the Qatar Masters opening day (3 February, Doha GC); the Design Doha Biennial tail (until 31 January) overlaps the opening; Art Basel Qatar (28-30 January, Msheireb) and the QOC Half Marathon (29 January, Lusail) stack the same two weeks. No attested QA public-holiday row overlaps 31 January - 3 February 2027 (Sports Day is 9 February).",
    "doha-ev-qef-2027": "Clash context: standalone late-April window; no overlap with any other included 2027 event or attested QA public-holiday row (Eid al-Adha envelope 15-19 May 2027 is an unknown/unpublished row — reference only). Three-day heads-of-state/CEO programme — hotel and transport demand across Doha.",
    "doha-ev-wta-2027": "Clash context: Sports Day (Tuesday 9 February 2027, attested QA public-holiday row in me-qa.json — reference only, not re-derived) falls inside the tournament week — alignment, not clash; the ATP 500 week (15-20 February) follows immediately at the same complex; the Qatar Masters week (3-6 February) precedes it. A WTA 1000 week brings international player and fan flows — hotel and transport demand across West Bay and central Doha.",
    "doha-ev-atp-2027": "Clash context: back-to-back with the WTA 1000 week (7-13 February) at the Khalifa International Tennis and Squash Complex; the Qatar Masters (3-6 February) precedes both. No attested QA public-holiday row overlaps 15-20 February 2027. Two consecutive international tennis weeks stack hotel and traffic demand at the same complex.",
    "doha-ev-qm-2027": "Clash context: opens on Web Summit Qatar's final day (3 February); the WTA 1000 week (7-13 February) follows immediately — stacked hotel demand across Doha in the first half of February.",
    "doha-ev-marathon-2027": "Clash context: sits inside the QIFF window (13-23 January, Lusail Stadium precinct); the Art Basel Qatar (28-30 January) and QOC Half Marathon (29 January, Lusail) follow within two weeks — dense January road-closure and hotel stacking along the corniche and Lusail.",
    "doha-ev-qoc-half-2027": "Clash context: the same weekend as Art Basel Qatar (28-30 January, Msheireb); Web Summit Qatar opens 31 January — stacked Lusail/Msheireb/DECC hotel demand in the last week of January.",
    "doha-ev-artbasel-2027": "Clash context: the QOC Half Marathon (29 January, Lusail Boulevard) falls inside the fair window; Web Summit Qatar opens 31 January at DECC — stacked downtown/Msheireb hotel demand in late January.",
    "doha-ev-ironman-2027": "Clash context: the Eid al-Fitr envelope (7-12 March 2027, unknown/unpublished row — reference only) precedes the race weekend; ONE Championship (25-26 March, Aspire Dome) and Halal Expo (29-31 March, QNCC) follow in the same month — March sports/trade stacking.",
    "doha-ev-fiba-2027": "Clash context: 27 August - 12 September across four arenas — the largest single-city FIBA edition; no attested QA public-holiday row overlaps; QA:doha school rows for Aug-Sep 2027 are mostly unknown spans (me-qa.json — reference only). City-wide hotel, transport and crowd demand.",
    "doha-ev-f1-2027": "Clash context: Qatar National Day (Saturday 18 December 2027, attested QA public-holiday row — reference only) follows the race weekend by 13 days; the Doha Forum 2027 edition (December, dates unannounced) would land in the same month — December hotel stacking at Lusail and across Doha.",
    "doha-ev-qiff-2027": "Clash context: the Doha Marathon (15 January) and Samla International Race (23 January, Sealine — excluded) fall inside or on the edge of the window; Art Basel Qatar (28-30 January) follows — January Lusail/corniche stacking.",
    "doha-ev-halal-2027": "Clash context: shares the last week of March with ONE Championship (25-26 March, Aspire Dome — date conflict logged); the Ironman 70.3 weekend (18-20 March) precedes it. Trade-show visitor flows at QNCC; Msheireb-area hotel demand.",
    "doha-ev-one-2027": "Clash context: DATE CONFLICT logged (Visit Qatar calendar fragment 25-26 March vs event page '26 March 2027'); the Halal Expo (29-31 March, QNCC) follows in the same week window; Aspire Dome/West Bay hotel and traffic demand.",
    "doha-ev-designdoha-2026": "Clash context: the in-window tail (1-31 January 2027) overlaps the Doha Marathon (15 January), Art Basel Qatar (28-30 January), the QOC Half Marathon (29 January) and the Web Summit Qatar opening (31 January) — district-scale footfall and hotel demand in central Doha throughout January.",
}
for spec in EVENTS:
    quoted_spans = []
    for slug, mode, pattern in spec["quotes"]:
        q = extract(slug, mode, pattern)
        quoted_spans.append({"capture": f"captures/{slug}.html", "mode": mode, "quote": q})
    events_out.append({
        "event_id": spec["event_id"],
        "event_name": spec["event_name"],
        "start_date": spec["start_date"],
        "end_date": spec["end_date"],
        "venue": spec["venue"],
        "relevance_class": spec["relevance_class"],
        "kind": spec["kind"],
        "source_url": spec["source_url"],
        "source_title": spec["source_title"],
        "accessed_on": ACCESSED_ON,
        "quoted_spans": quoted_spans,
        "class_support": spec["class_support"],
        "needs_human_verify": True,
        "verification_questions": spec["verification_questions"],
    })
    conflicts_out.append({
        "event_name": spec["event_name"],
        "city_slug": CITY_SLUG,
        "start_date": spec["start_date"],
        "end_date": spec["end_date"],
        "kind": spec["kind"],
        "relevance": spec["relevance_class"] if spec["kind"] == "related" else "other",
        "conflict_severity": spec["severity"],
        "source_url": spec["source_url"],
        "source_title": spec["source_title"],
        "accessed_on": ACCESSED_ON,
        "needs_human_verify": True,
        "verification_questions": spec["verification_questions"],
        "evidence": {
            "observed_facts": "Captured source prints: " + " | ".join(q["quote"] for q in quoted_spans[:3]) + " || " + CLASH[spec["event_id"]],
            "inference": spec["class_support"][:400],
        },
    })

schema_note = ("Dated 2027 events for Doha (card t_ceb7d20a, run 1614). Every event carries source_url, source_title, "
               "accessed_on, verbatim quoted spans with capture paths, a class_support statement (the source page must "
               "support the relevance class, never the title alone), and a verification question. Quotes are replayed "
               "against the captures with whitespace-normalised containment; 'mode: raw' quotes are asserted verbatim "
               "against the raw capture bytes. No event is inferred from an aggregator snippet alone; stale 2026 listings "
               "are excluded with reasons. Relevance classes: ai (related) vs other (major_other = city logistics/travel "
               "impact only). Design Doha Biennial 2026 spans into the window (5 Nov 2026 - 31 Jan 2027); its in-window "
               "portion is 1-31 January 2027. The ONE Championship record carries a logged date conflict (calendar fragment "
               "25-26 March vs event page 26 March 2027).")

events_json = {
    "schema_note": schema_note,
    "city_slug": CITY_SLUG,
    "generated_on": ACCESSED_ON,
    "events": events_out,
    "excluded_candidates": EXCLUDED,
    "gap_disclosure": GAP,
}
conflicts_json = conflicts_out

city_input = {
    "budget_usd": 5000.0,
    "city_name": "Doha",
    "city_slug": "doha-qa",
    "country": "Qatar",
    "currency": "QAR",
    "timezone": "Asia/Qatar",
    "date_window": "2027-01-01 to 2027-12-31",
    "event_duration_hours": 8,
    "metro_radius_km": 50,
    "metro_radius_note": ("50 km metro radius is the convention used by comparable cities in this repo (Austin and Krakow city "
                          "build records carry metro_radius_km: 50; Paris candidates.json applies a '50 km metro radius' filter; "
                          "the Rio R1 and Washington DC R1 cards applied the same). Doha-area venues within this radius are in "
                          "scope for later venue cards; Lusail and Al Khor fall inside it, Sealine (~70 km) outside. This card "
                          "researches events only."),
    "target_attendance": 50,
    "target_date": None,
    "research_completed_on": ACCESSED_ON,
    "workflow_phase": "venue",
    "currency_assumptions": [
        "No venue costs are collected in this card (events-only scope); any future cost evidence is stored in QAR as printed by the source. No FX conversion is performed here.",
        "No date is selected or proposed; the 2027 planning window covers the whole calendar year and Saturday events are preferred; calendar conflicts are contextual evidence only and select no event date.",
    ],
    "holiday_and_school_context_note": ("Read-only reference only — this card did not edit, re-derive or re-verify any holiday "
                                        "date. plan-event/references/holiday-fragments/me-qa.json (card t_6c6f9e45, HOL-QA, "
                                        "generated 2026-12-11): scope QA public rows — Sports Day Tuesday 9 February 2027 "
                                        "(attested, rule_derived, Amiri Decision No. 57 of 2025 art. 2(2)); Qatar National Day "
                                        "Saturday 18 December 2027 (attested, rule_derived, art. 2(1)); Eid al-Fitr envelope "
                                        "7-12 March 2027 (unknown/unpublished — moon-sighting dependent); Eid al-Adha envelope "
                                        "15-19 May 2027 (unknown/unpublished). Scope QA:doha school rows (5 rows: 4 attested "
                                        "dated_table + 1 unknown) are context only. The holiday layer for Qatar is merged/"
                                        "approved separately; holiday files were not touched here."),
    "events": [
        {
            "event_id": e["event_id"],
            "event_name": e["event_name"],
            "start_date": e["start_date"],
            "end_date": e["end_date"],
            "relevance_class": e["relevance_class"],
            "kind": e["kind"],
            "venue": e["venue"],
        }
        for e in events_out
    ],
    "excluded_candidates_count": len(EXCLUDED),
    "conflicts_summary": [
        "Event-event (late Jan/early Feb 2027): Web Summit Qatar (31 Jan-3 Feb, DECC, 30,000+) closes on the Qatar Masters opening day (3 Feb, Doha GC); the Design Doha Biennial tail (until 31 Jan) overlaps the opening; Art Basel Qatar (28-30 Jan, Msheireb) and the QOC Half Marathon (29 Jan, Lusail) stack the same two weeks; the Doha Marathon (15 Jan) sits inside the QIFF window (13-23 Jan, Lusail). Dense January hotel/transport demand across Msheireb, Lusail, the corniche and DECC.",
        "Event-event (Feb 2027): back-to-back tennis at the Khalifa International Tennis and Squash Complex — WTA 1000 (7-13 Feb) then ATP 500 (15-20 Feb) — with the Qatar Masters week (3-6 Feb) preceding; Sports Day (9 Feb 2027, attested QA public-holiday row — reference only) falls inside the WTA week.",
        "Event-event (Mar 2027): ONE Championship (25-26 Mar, Aspire Dome; the event page prints 26 Mar — conflict logged) and Halal Expo (29-31 Mar, QNCC) share the last week of March, after the Ironman 70.3 weekend (18-20 Mar, Old Doha Port).",
        "Event-holiday (9 Feb 2027): Sports Day (attested QA row, me-qa.json — reference only) falls inside the WTA 1000 week — alignment, not clash.",
        "Event-holiday (18 Dec 2027): Qatar National Day (attested QA row — reference only) follows the F1 Qatar GP weekend (3-5 Dec, Lusail) by 13 days; no overlap. The Doha Forum 2027 edition (December, dates unannounced) would land in the same month.",
        "Unknown envelopes: Eid al-Fitr (7-12 Mar 2027) and Eid al-Adha (15-19 May 2027) are unknown/unpublished rows (me-qa.json — reference only); no included event overlaps either envelope at the printed dates (Ironman 18-20 Mar follows the Eid al-Fitr envelope; QEF 27-29 Apr precedes the Eid al-Adha envelope).",
        "School context: QA:doha school rows for Aug-Sep 2027 are mostly unknown spans (me-qa.json — reference only); the FIBA World Cup (27 Aug-12 Sep) sits in unknown school territory — context only, never inferred.",
    ],
    "gap_disclosure": ("See events.json gap_disclosure block (period gaps, crypto/Web3 and data-science lane emptiness, "
                       "unannounced flagships, blocked sources). Headline gaps: no credible topic-related events in May, "
                       "June, July or October-November 2027; the crypto/Web3 lane is EMPTY of dedicated dated events; "
                       "Doha Forum 2027, Doha International Book Fair 2027, Qumra 2027, Doha Film Festival 2027 and the "
                       "Premier Padel Qatar Major 2027 carry no published dates at access time."),
    "open_questions": [
        "No date is selected or proposed; the event set is date-independent and every event retains its own verification question.",
        "February 2027 is the densest month (Web Summit Qatar closing days, Qatar Masters, WTA 1000 and ATP 500 weeks plus Sports Day on 9 Feb); a 50-person CoE date must avoid stacking against that fortnight.",
        "ONE Championship carries a logged date conflict (calendar fragment 25-26 Mar vs event page 26 Mar 2027) — resolve with the organisers before any date planning.",
        "The WTA 2027 tournament name is conflicting across official pages ('Doha Bank Open 2027' title vs 'Qatar TotalEnergies Open' body/Visit Qatar) — confirm the official 2027 title.",
        "The ATP 2027 venue is not printed on captured pages (Khalifa Complex per the shared Qatar Open identity) — confirm with the Qatar Tennis Federation.",
        "Design Doha Biennial 2027 edition dates are unpublished (the 2026 edition spans into January 2027); confirm the cycle with Qatar Museums.",
        "This card covers events/calendar only; venues, photos, communities and local requirements for Doha are later cards in the 5-card per-city chain.",
    ],
    "recommendation": {
        "rationale": ("No date or venue is selected. Fifteen dated 2027-window events are evidenced from live captured "
                      "sources (1 topic-related: Web Summit Qatar, ai; 14 major travel-impact logistics events), each with "
                      "source_url, accessed_on, quoted spans with capture paths and verification questions; 20 candidates "
                      "were excluded with one-line reasons. Period gaps, lane emptiness (crypto/Web3, data science) and "
                      "blocked sources are disclosed. Use the records and their verification questions to choose after "
                      "organiser confirmations."),
        "selected_venue": None,
    },
}
json.dump(city_input, open("city_input.json", "w"), indent=2, ensure_ascii=False)

json.dump(events_json, open("events.json", "w"), indent=2, ensure_ascii=False)
json.dump(conflicts_json, open("calendar_conflicts.json", "w"), indent=2, ensure_ascii=False)
print("events.json:", len(events_out), "events |", len(EXCLUDED), "excluded")
print("calendar_conflicts.json:", len(conflicts_out), "records")
print("city_input.json written")
