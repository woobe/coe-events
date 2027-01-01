# Evidence summary — Istanbul 2027 (R1, card t_571a68ff)

Prepared 2026-12-13. Research only: no store, no page, no render, no publish, no git, no registry edits,
no memory_bank.md. Every count below is recomputed from the JSON files in the same run that
wrote this summary.

## Declared gaps (above Sources, per the card contract)

- 1 [venue_lane_platforms]: references/venue_platforms.json has 3 active platform entries (giggster: new-york-ny-us; space-cloud: seoul-kr; tagvenue: boston-ma-us, new-york-ny-us) and no TR/Istanbul coverage, so per venue_research_quality.md the lane is web-search + operator sites only. Meetora and TurkeyEvent marketplace/aggregator listings were used as captured web sources with source_support questions where the capture is third-party.
- 2 [tool_failure]: web_extract probe at card start failed: the configured backend 'ddgs' is search-only ("DuckDuckGo (ddgs) is a search-only backend and cannot extract URL content"); per research-bundle-review-rules.md the lane fell back to curl captures and the tool failure is recorded here instead of being debugged mid-card.
- 3 [blocked_lane]: aitinkerers.org/all_cities — HTTP 403 Cloudflare challenge shell (5,330 bytes, "Just a moment..."); r.jina.ai reader fallback captured (reader=r.jina.ai, 75,152 bytes) listing the Istanbul chapter.
- 4 [blocked_lane]: ihg.com Holiday Inn Istanbul-Kadikoy events page — HTTP 403 (465 bytes) direct; r.jina.ai 403 twice; Wayback snapshot 20260518045310 captured (171,575 bytes) and used.
- 5 [blocked_lane]: odarama.com Workinton Maçka page — HTTP 403 direct; r.jina.ai 403 twice; Wayback snapshot 20260208235413 captured (852,819 bytes) and used.
- 6 [blocked_lane]: sanamekan.com Nisbetiye venue page — HTTP 200 JavaScript shell (62,139 bytes, 59-byte text extract); no Wayback snapshot; r.jina.ai 403 twice. Capacity/amenity figures appear only in the search-result description (unconfirmed signal).
- 7 [blocked_lane]: regus.com/tr/tr/istanbul/meeting-rooms and /kadikoy/meeting-rooms — JavaScript shells (957/961 bytes, 82-byte text extracts); no Wayback snapshot for the /tr/tr/istanbul page; r.jina.ai 403 twice. The Wayback snapshot 20260103183734 of regus.com/en-us/turkey/istanbul/besiktas/meeting-rooms was captured and used for the Beşiktaş record.
- 8 [blocked_lane]: digitalagesummit.com — HTTP 403 direct (5,210 bytes); r.jina.ai 403; Wayback snapshot 20261002075635 captured (131,888 bytes) but predates the 2027 announcement (prints the 2026 edition at Zorlu PSM and "2027'de görüşmek üzere!").
- 9 [blocked_lane]: conferencealert.com/eventdetail/2806132 (ICGAWAWL 2027) — HTTP 403 (5,300 bytes); no Wayback snapshot; r.jina.ai 403. Excluded from the events file.
- 10 [blocked_lane]: iaseai.org/our-programs/iaseai27 — 2,359-byte JavaScript shell (text "IASEAI"); Wayback snapshot 20261125204104 is a 4,393-byte archive page (6-byte text). Excluded from the events file (city unconfirmed).
- 11 [blocked_lane]: waset.org/conferences-in-august-2027-in-istanbul/program (ICBC organiser) — HTTP 403 (5,357 bytes) kept as a soft-failure evidence file; the two aggregator captures (conferenceindex, wiredcurrencies) carry the printed dates.
- 12 [blocked_lane]: hilton.com DoubleTree Moda events page — HTTP 403 (121,973-byte challenge page, no text extract); the TurkeyEvent and Hire Space captures were used instead (source_support questions retained).
- 13 [blocked_lane]: komunite.co — HTTP 200 but a 114-byte shell (no text); Komünite evidence comes from the luma and clauders captures.
- 14 [blocked_lane]: eduai.istanbul.edu.tr conference page — 5,230-byte JavaScript shell (49-byte text extract); the announcement is captured via the Okan Üniversitesi repost (okan.edu.tr/duyuru/13980) and the EduAI project page (eduaiproject.eu).
- 15 [coordinate_gap]: Regus Beşiktaş pin unsourced: Nominatim returned empty results for "Yüzbaşı Kaya Aldoğan Caddesi No:4, Beşiktaş", "Yüzbaşı Kaya Aldoğan Caddesi, Beşiktaş" and "Kore Şehitleri Caddesi, Beşiktaş" (saved captures/geo/regus-besiktas-kore-nominatim.json); latitude/longitude are null and the pin is marked unsourced.
- 16 [address_gap]: Holiday Inn Istanbul-Kadikoy: no address printed in the Wayback capture; the Nominatim hotel hit resolves to "Holiday Inn Kadıköy, Poyraz Sokak, Levazım Mahallesi, Beşiktaş" — a district mismatch with the hotel's own "Kadikoy" name, carried as a verification question.
- 17 [address_gap]: Street addresses not printed in operator captures (district/locality or Nominatim-only): Workinton Maçka, Wen Şişli ("Halaskargazi"), Wen Kadıköy, Harmoni İstanbul ("Kadıköy'ün merkezinde"), Sanamekan Nisbetiye, Marriott Sisli (embedded JSON "Abideümi Hurriyet Caddesi No.142" only), DoubleTree Moda (Nominatim "31, Albay Faik Sözdener Caddesi" only), Vesta Marmara (Nominatim "17, Erenköy Camii Sokağı" only), Hilton Bomonti (Nominatim "42, Silahşör Caddesi" only).
- 18 [closed_venues]: No closed venues were found among candidates at access date; every captured venue page responded (200/403/JS shell — none printed a closure notice). The closed split is therefore empty and declared here.
- 19 [event_gap]: Four 2027-dated event leads are excluded for lack of a capture printing their 2027 dates (IBW 2027 TBA; ICGAWAWL 403; IASEAI'27 thin shell, city unconfirmed; Digital Age Tech Summit 2027 blocked, wayback predates the announcement). See events.json excluded_candidates.
- 20 [photo_gap]: No visual verification in this lane: photo candidates carry filename/alt-derived view kinds only; the allowlist and visual verdicts belong to the photo card (per the T14 ruling).
- 21 [contact_masking]: Some operator pages obfuscate contacts at capture time: Story Roasters, İ.D.E.A. and Meetora print Cloudflare-obfuscated "[email protected]" (NBSP artefact inside the label — do not read as an address). Harmoni prints an unmasked phone "+905322433272" — no contact gap there.

## Sources (captured pages behind every claim)

- Registry (holiday/school rows, verbatim): plan-event/references/editions/school_holidays-f8744935.json
  (sha256 f8744935a6f0978c2d8f563c36ee3f441abdb3702ddd313b4ccb15706019412b); exact jurisdiction keys "TR" and "TR:istanbul"; underlying captures
  references/tr-captures/ (Diyanet 2027 table, Law 2429, MEB genelge, İstanbul Çalışma Takvimi).
- FX: open.er-api.com/v6/latest/TRY — captures/events/fx-TRY-usd.json (TRY->USD 0.019519, "Sun, 13 Dec 2026 00:02:32 +0000").
- Venue operator/platform pages: see captures/INDEX.md (116 file→URL table rows) and
  captures/venues/*.html|*.txt; geo: captures/geo/*-nominatim.json (27 saved responses).
- Event pages: captures/events/* (organiser and announcement captures).
- Community pages: captures/text/* (chapter/group pages).
- Tool note: web_extract backend failure at card start (ddgs is search-only); captures made with
  curl per research-bundle-review-rules.md; jina/Wayback fallbacks recorded in the fetch log.

## Counts (recomputed)

- Venue records: 27 (Beşiktaş 7, Şişli 8, Kadıköy 10, adjacent 2). Priced: 6. Unsourced pins: 1.
- Events included (organiser-dated 2027): 6. Excluded with reasons: 9.
- Communities: 9, contact routes 9/9, grades {"intermittent": 6, "active": 3}.
- Calendar interaction rows: 35 (TR public 21 + TR:istanbul school 10 + coverage 4).
- Declared gaps: 21.
