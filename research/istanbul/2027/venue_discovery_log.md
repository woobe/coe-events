# Venue discovery log — Istanbul 2027 (R1, card t_571a68ff)

Access dates: 2026-12-13 (all batches). Work root `~/repo_dev/coe-events`, research only —
no store, no page, no render, no publish, no git, no registry edits, no memory_bank.md.

## Starting list

This card researches venues, communities and events in one pass (the Dubai/Rio bundle shape,
`research/istanbul/2027/`). No prior Istanbul venue leads existed (first city in Turkey); the
list below was built from web_search discovery across the three requested clusters (Beşiktaş,
Şişli, Kadıköy) plus two labelled adjacent-district venues (Sarıyer, Güngören) that surfaced in
the mandatory event-source captures.

## Venue records (27)

Cluster split (recomputed from venues.raw.json evidence.cluster): {"besiktas": 7, "sisli": 8, "kadikoy": 10, "adjacent-sariyer": 1, "adjacent-gungoren": 1}.
Published capacity figures: 15 records carry a printed figure (Rasyo Creative Community, Workinton Maçka Nişantaşı, Meetora — Abbasaga meyhane listing (Beşiktaş), Kolektif House — Levent (KoLounge), DC Kozmos — toplantı ve eğitim salonları, Wen Offices — Şişli (Halaskargazi), İ.D.E.A. Kadıköy — Event Rooms A/B and Garden, Story Roasters Kadıköy — Moda Bahçe + Yeldeğirmeni rooms, Wen Offices — Kadıköy, Kamara Ofis — Kadıköy (Nabizade salonu), Umay Mekan Suadiye — UMAY SALON, Holiday Inn Istanbul - Kadikoy, DoubleTree by Hilton Istanbul - Moda, Vesta Marmara Yelken Kulübü, Meetora — Kozyatağı multi-purpose space (Kadıköy)); the rest are stored as capacity_comfortable 0 with capacity_basis "unknown", each with a capacity or room-assignment question (6 room-assignment, 6 capacity). Priced records: 6 — Wen Offices — Şişli (Halaskargazi) (TRY 400 hour → USD 7.81); Harmoni İstanbul — toplantı ve etkinlik salonları (TRY 4000 day → USD 78.08); İ.D.E.A. Kadıköy — Event Rooms A/B and Garden (TRY 9000 hour → USD 175.67); Wen Offices — Kadıköy (TRY 400 hour → USD 7.81); Kamara Ofis — Kadıköy (Nabizade salonu) (TRY 400 hour → USD 7.81); Vesta Marmara Yelken Kulübü (TRY 4500 package → USD 87.84). FX TRY->USD 0.019519 (open.er-api.com, "Sun, 13 Dec 2026 00:02:32 +0000",
captures/events/fx-TRY-usd.json). Unsourced pins: Regus Beşiktaş (Kore Şehitleri Street + Kanyon).
Closed venues: none found among candidates at access date (declared in reviewed-inputs.json).

## Searches performed (web_search, 16 queries)

- "Istanbul tech event 2027 conference dates"
- "İstanbul yapay zeka AI etkinliği 2027 tarih konferans"
- "Istanbul AI conference 2027 dates organizer announced"
- "Istanbul Web3 blockchain crypto conference 2027 dates"
- "İstanbul teknoloji zirvesi 2027 etkinlik tarih girişimciler startup"
- "İstanbul toplantı salonu kiralama 50 kişi Beşiktaş Şişli Kadıköy fiyat kapasite"
- "event space rental Istanbul Kadikoy Besiktas Sisli 50 people capacity price"
- "Beşiktaş Kadıköy Şişli coworking etkinlik salonu kiralama İstanbul 50 kişilik oda"
- "woba İstanbul düğün etkinlik mekanı kiralama Kadıköy Beşiktaş"
- "QNBEYOND Esentepe Şişli kiralama etkinlik alanı"
- "DoubleTree by Hilton Istanbul Moda meeting rooms capacity Kadikoy Vesta Marmara Yelken Kulubu etkinlik"
- "EduAI 2027 İstanbul Üniversitesi resmî site konferans February 2027"
- "İstanbul AI topluluğu meetup Komünite Claude community PyData Istanbul web3 grup 2026"
- "Istanbul startup community meetup group 2026 Entrepreneurs Organization İTÜ Çekirdek GTIA"
- "Istanbul Web3 blockchain kripto topluluğu meetup 2026 Istanbul Blockchain Week community"
- "Workinton Maçka Nişantaşı toplantı salonu kiralama capacity"

## Platform lanes

`references/venue_platforms.json` has 3 active entries (giggster: new-york-ny-us; space-cloud:
seoul-kr; tagvenue: boston-ma-us, new-york-ny-us) and no TR/Istanbul coverage, so per
venue_research_quality.md the lane is web-search + operator sites only. Meetora, TurkeyEvent,
Hire Space, Odarama, Sanamekan and Düğün.com listings were used as captured web sources, with
`source_support` questions where the capture is a third-party platform.

## Mandatory event-source checks (venues context)

- miragather.com home: 310 events in __NEXT_DATA__ allEvents; 0 Türkiye/Istanbul records (the
  "Turkey"/"Türkiye" strings in the capture are filter-menu options, not event records).
- miragather.com/?tab=side: identical 2,052,942-byte payload to the home page (client-side tab);
  captured and checked — 0 Türkiye/Istanbul records.
- miragather.com/ai: 99 aiMainEvents + 405 aiSideEvents; 4 Türkiye records, all dated December
  2026 (3 Istanbul + 1 Ankara virtual) — carried into events.json excluded_candidates and into
  the Komünite/Claude Community/AltTab venue and community records.
- aitinkerers.org/all_cities: HTTP 403 challenge shell; r.jina.ai fallback lists the Istanbul
  chapter (istanbul.aitinkerers.org) — captured.
- luma.com/decentralized_ai_events?period=past: client-rendered calendar; r.jina.ai fallback
  prints "No Upcoming Events" + 4 past cards (New York Oct 10, Warsaw Sep 26, Tokyo May 29
  2026, Vienna Mar 21) — no Istanbul edition. Captured.

## Blocked / typed-gap lanes (recorded, not hidden)

See reviewed-inputs.json declared_gaps (21 entries): blocked_lane entries for ihg.com (403 +
jina 403 ×2, Wayback used), odarama.com (403 + jina 403 ×2, Wayback used), sanamekan.com (JS
shell, no Wayback, jina 403 ×2), regus.com TR pages (JS shells, no Wayback for /tr/tr/istanbul,
jina 403 ×2), digitalagesummit.com (403 + jina 403, Wayback predates the 2027 announcement),
conferencealert.com (403, no Wayback, jina 403), iaseai.org (thin shell + archive-page
Wayback), waset.org (403), hilton.com (403 challenge page), komunite.co (114-byte shell),
eduai.istanbul.edu.tr (JS shell; Okan repost used). coordinate_gap: Regus Beşiktaş pin unsourced
(3 empty Nominatim queries). address_gap: 9 venues without operator-printed street addresses.
contact_masking: Story Roasters/İ.D.E.A./Meetora Cloudflare-obfuscated
"[email protected]" (NBSP artefact). Harmoni prints an unmasked phone "+905322433272" (no contact gap).

## Fetch inventory

- Venue batch 1 (21 URLs, captures/_fetchlog.jsonl): operator/platform pages for all candidates.
- Venue batch 2/3/6 (direct + jina/wayback fallbacks): qnbeyond, DoubleTree (hilton/turkeyevent/
  hirespace), Umay zeugma/patara, Regus Kadıköy, Vesta, Workinton pages, Meetora listings, GBC.
- Geo: 27 Nominatim captures (captures/geo/, format=jsonv2&limit=3&addressdetails=1, ~1.1 s/query;
  retries for 10 slugs; manifest captures/geo/capture_manifest.tsv).
- FX: captures/events/fx-TRY-usd.json (open.er-api.com, TRY->USD 0.019519).
- Photos: captures/venues/photos_candidates.json (<img> scan of every venue capture; view kinds
  filename/alt-derived, no visual verification in this lane).

## Yield summary

- 27 venue records (venues.raw.json).
- Scorer: venues.shortlist.json generated by score_venues.py (see handoff for md5 + validator exit).
- Events: 6 dated 2027 events included, 9 candidates excluded with reasons.
- Communities: 9 records, 9 with contact routes.
- Holiday interaction: 35 calendar_conflicts records (21 TR public-holiday rows + 10 TR:istanbul
  school rows + 4 coverage rows), weekday census in _holiday_weekday_census.json.
