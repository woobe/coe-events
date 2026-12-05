# Captures — Paris 2027 calendar research (Run A, card t_e01e7bb7)

Fetched 2026-12-05 with `fetch1.sh` (curl, browser UA, HTTP 200 recorded in `fetch_status.txt`).
Every record in `../../calendar_conflicts.json` and `../../calendar_context.raw.json` (adjacent_events)
cites one of these captures. The school-holiday pass cites the two France captures already mapped in
the parent `../INDEX.md` (service-public-jours-feries-2027.html, ac-paris-vacances-2026-2027.html);
those were reused as-is and not re-fetched.

| file | url | accessed_on | sha256 | bytes | status |
|---|---|---|---|---|---|
| marathon_official.html | https://www.asicsmarathondeparis.com/ | 2026-12-05 | 2abbf3a0ca7095d887a71e6c87df7553fb0fbb71af6aaf16a76bd20a3be6bab7 | 213872 | ok (HTTP 200) |
| hokasemi_official.html | https://www.hokasemimarathondeparis.com/en | 2026-12-05 | 2dac6b395feb74b14d0132666b926344c56421a297b468305cea4665737d6b05 | 192912 | ok (HTTP 200) |
| rolandgarros_official.html | https://www.rolandgarros.com/en-us/ | 2026-12-05 | b3cba4ed32275db10f7ee169eaba65465e2de613070aee50b0f8ef6a897bd434 | 878686 | ok (HTTP 200) |
| letour_official.html | https://www.letour.fr/en/ | 2026-12-05 | 99ab9c522b80f1d572d5cfae71a88d89d214ad8a4aeded291e4109a3e4ed2985 | 230459 | ok (HTTP 200) — discovery entry; the Tour record cites letour_route_2027.html |
| letour_route_2027.html | https://www.letour.fr/en/overall-route | 2026-12-05 | a912337363583fd6dd5b23720cdbdd672412c616397e9b3506209ef1e29a0158 | 136176 | ok (HTTP 200) |
| vivatech_official.html | https://vivatech.com/ | 2026-12-05 | c62b0a6edddabdfd553acb948f5418a0477b7594b6139c6d129c33226a4b4975 | 430366 | ok (HTTP 200) |
| vivatech_themes.html | https://vivatech.com/themes | 2026-12-05 | 749ec928ba32aef88e12de8fa1286e8225734a4bfaf0c41c3ce68fc7a8e8ac61 | 226794 | ok (HTTP 200) |
| siae_official.html | https://www.siae.fr/en/ | 2026-12-05 | d15a50f1a76d0f89e8854ba292452a89bf9675809241b9c10bc370b2c81fa5a5 | 100482 | ok (HTTP 200) |
| devoxx_official.html | https://www.devoxx.fr/ | 2026-12-05 | 8ef73d2af3d71147425e9f35247b6e23c668eaa4b78443609b941e903a129d3f | 23554 | ok (HTTP 200) |
| signalweek_official.html | https://www.signalweek.com/ | 2026-12-05 | 1301c8bc9620079a7957c144fc5827ef3f427776b3530f1b055954cadcd3fba2 | 402257 | ok (HTTP 200) |
| raisesummit_official.html | https://www.raisesummit.com/ | 2026-12-05 | 4a19b4bd240b6b494f70d0beda261d08beab69f782787be8160c905a157d8f2f | 705309 | ok (HTTP 200) |
| machina_official.html | https://machinasummit.com/ | 2026-12-05 | 8c359412ede1b348386d6527c431e02965c9b042b079c6f170100ad52e00e131 | 567624 | ok (HTTP 200) |

Analysis helpers (dump.py, ctx.py, verify.py, check_evidence.py, audit_final.py) live one level up in `../../`;
`fetch1.sh` and `fetch_status.txt` stay here with the captures they produced.