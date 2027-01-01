# Riyadh 2027 community discovery log

Every row names the source capture behind it. Access date 2026-12-30. All 10 records in `communities.raw.json` have a real group/contact URL and its own capture; no generic `luma.com/` or `meetup.com/` root or placeholder record is counted.

- `captures/comm_cycls_community.html` (`https://cycls.com/community`) — Cycls Community / Sabtiah: "Sabtiah, our tech community, meets every Saturday in Riyadh. It brings together more than 800 developers, founders and AI enthusiasts"; WhatsApp, Liqa and Discord routes. Auxiliary `captures/comm_sabtiah.html` (`https://sabtiah.cycls.com/`) prints "600+ builders", "WhatsApp group", "Discord", "Dates, venue and RSVP for upcoming sessions."
- `captures/comm_saacc_contribute.html` (`https://saacchq.org/contribute`) — sa/acc (Saudi Acceleration): "Join the Discord", "Every Saturday at 7 PM (Riyadh)". Auxiliary `captures/comm_saacc.html` (`https://saacchq.org/`) prints the AI builders manifesto and the same Saturday meeting time.
- `captures/comm_rain_meetup.html` (`https://www.meetup.com/riyadh-ai-network/`) — Riyadh AI Network (RAIN), "101 members", description quotes AI experts/researchers/students/business leaders in Riyadh; also prints `https://www.riyadhainetwork.org`. Direct fetch of that domain (`captures/comm_rain.html`) returned curl code 0 / 0 bytes and is recorded as a failed capture, not evidence.
- `captures_src/riyadh_aitinkerers.html` (`https://riyadh.aitinkerers.org/`) — AI Tinkerers Riyadh: "AI meetup in Riyadh for builders", "Riyadh is one of 287 chapters, and 159,000+ builders around the world", "Message the AI Tinkerers - Riyadh organizers". `captures_src/aitinkerers_all_cities.txt` line 369 prints "Riyadh".
- `captures/comm_lfdt_riyadh.html` (`https://www.meetup.com/lfdt-riyadh/`) — LFDT Riyadh, "1,280 members"; prints dated January 2027 online/learning-group sessions and Discord coordination.
- `captures/comm_offchain_riyadh.html` (`https://offchain.social/chapter/riyadh`) — Riyadh - OffChain Community: "Telegram Group", "Currently no event scheduled", past Riyadh events dated 2023–2025 only.
- `captures/comm_wasa.html` (`https://saudiweb3alliance.com/`) — Web3 Alliance of Saudi Arabia: blockchain/Web3 adoption mission, workshops/seminars/conferences, "Contact" and "Email Address" routes; no dated 2027 event printed.
- `captures/comm_data_meetup.html` (`https://www.meetup.com/riyadhdatacommunity/`) — Riyadh Data Community, "5,252 members"; printed past event is May 23, 2023.
- `captures/comm_startupipo.html` (`https://www.meetup.com/riyadh-startup-idea-to-ipo/`) — Saudi Startup: Idea to IPO, "5,011 members"; upcoming title mentions 2027 but no full date/venue is asserted.
- `captures/comm_startupmajlis.html` (`https://www.meetup.com/saudistartupmajlis/`) — Saudi Startup Majlis, "388 members"; founder/operator/investor gathering description, no dated 2027 in-person event printed.

## Checked required discovery sources
- `captures_src/miragather_root.html`, `miragather_side.html`, `miragather_ai.html` (HTTP 200) are JS shells with no Riyadh group or dated event in extracted text; not counted as contacts.
- `captures_src/luma_decentralized_past.html` (HTTP 200) prints "2027" only as a filter label; no Riyadh group contact route asserted from it.
- `captures/event_luma_web3riyadh.html` prints "Hosted by 3.0 Social" and a past Riyadh Web3 gaming event with registration-gated address; recorded as an excluded event in `events_2027.json`, not as a contact route with a dated 2027 plan.
