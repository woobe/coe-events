# Source uncertainty notes — Shanghai 2027

Date: 2026-12-02. These are the places where two captured sources disagree, where a
number is a range rather than a room, or where the capture is weaker than it looks.
Nothing here is resolved by preference; the rule applied is stated in each case.

## Conflicts between captures

1. **上海国际会议中心 长江厅 — area and capacity.**
   - Official page (`captures/www-shicc-net-cn-zh-conference-html-62732a1a.html`):
     “长江厅 214平方米 / 接待能力 180人”.
   - 会小二 page (`captures/www-huixiaoer-com-view-hotel-86123086-2e749ddc.html`):
     “长江厅 … 380m² - 300人”.
   - **Resolution:** the operator page wins; the record uses 214 m² / 180. The 380 m²
     figure is not used. The 会小二 figure may refer to a different layout or an older
     room configuration; it is recorded here so a reviewer can re-check.

2. **上海德国中心 上海厅 — theatre capacity.**
   - Official room page: “座位最多可容纳70人”, “电影院——可容纳约70人”,
     “大教室——可容纳约50人”.
   - Conference brochure PDF: “Shanghai 100 m² … 60 people … Cinema, 60 people;
     Classroom, 50 people”.
   - **Resolution:** the room page is the current, room-specific page and is used
     (70 theatre / 50 classroom). The brochure's 60 is noted as the older print. The
     record's 50 is the classroom figure, so `capacity_basis` is `seated`.

3. **AI Tinkerers global member figure.**
   - A search snippet rendered “148,000+”.
   - The captured chapter page prints “149,000+”.
   - **Resolution:** the capture wins; 149,000+ is used and is labelled global, not
     Shanghai.

4. **2027 holiday notice weekday typo.**
   - The State Council gazette page prints 周日 for 5 February 2027; the People's Daily
     reproduction prints 周五 and 5 February 2027 is a Friday.
   - **Resolution:** the registry already stores the Friday; the dates are identical in
     both captures. Recorded as a printed weekday typo, not a date conflict.

## Numbers that are weaker than they look

5. **SHICC 5A-5J and 3A-3J are groups.** The printed “10至100人” is the range across
   ten rooms each. The record's 100 is the top of the range; `capacity_basis` is
   `venue_claim` (the schema has no range value) and the range is quoted in
   `evidence.observed_facts` so the score is not read as a single-room capacity.

6. **静安香格里拉 梧桐厅 460 m², 80 people.** The area and the capacity come from the
   same 会小二 table; a 460 m² room at 80 theatre seats suggests a dividable or
   unusually shaped room. Neither the official hotel site nor a floor plan was
   captured, so the pairing is unverified beyond the platform print.

7. **Price semantics and the missing unit.** The Hualuxe figures are printed as
   “￥6,000起” etc. beside “参考价 随季节等因素而变化”. “起” means “from”, and the
   page never states per hour, per day or per event. They are not 2027 quotes and may
   exclude tax and the 10–15% service charge common in Shanghai hotels.
   **Resolution:** schema 2.4 requires a printed unit for `published_rate`, so the
   records carry `cost_basis: unknown`, `cost_rate_unit: unknown` and a null cost; the
   printed amount, currency, FX rate and conversion stay under `evidence.price`. The
   converted USD figures (898.56 / 5,241.59 / 5,990.39 / 14,975.98) are conversions
   only, not day rates.

8. **Transit — corrected against the captures.** Three pages do print a station or a
   line:
   - Hualuxe (`captures/www-huixiaoer-com-view-hotel-86121711-9a975c1c.html.txt:138`):
     “衡山路地铁站（地铁1号线）3分钟” → 衡山路站, Line 1, 3 minutes (4 records).
   - Jing An Shangri-La (`…86144016-e7698a2f.html.txt:139`): “地铁静安寺沿线” →
     静安寺 station area; no line printed (5 records).
   - Fudan Crowne Plaza (`…86121869-50e20d17.html.txt:135`): “酒店距离地铁10号线约1公里”
     → Line 10, about 1 km; no station printed (3 records).
   The other 16 records carry `transit.status: unknown`; no station is inferred from an
   address.

9. **Coordinates.** 24 pins are building centroids from Photon/OSM, not entrances.
   The Fudan Crowne Plaza node is named “复旦皇冠假日酒店” on 国权路 while the platform
   address is 邯郸路199号; the two streets meet, so the pin is building-level but the
   entrance should be checked. The four Hualuxe pins are unsourced.

10. **Photos.** 18 of 28 rooms have one image from the 会小二 gallery whose alt text
    names the room (e.g. “上海衡山路十二号华邑酒店-至尊厅”). `view_kind` is a
    gallery-slot classification; no image was visually inspected. All 18 URLs were
    fetched on 2026-12-02 and returned HTTP 200 image/jpeg. The other 10 rooms carry a
    per-room reason in `photos.raw.json` `rooms_without_image_notes`; that is an
    absence of evidence, not evidence that no photograph exists.

## Event uncertainty

11. **WAIC 2027.** Aggregators print July 2027, 16–19 July 2027 and 30 November–2
    December 2027; one says “dates are estimated”. No organiser page prints a 2027
    date at the access date, so no row is created.

12. **SEMICON China 2027.** A search snippet of `semiconchina.org/en/1` printed
    “March 24 – March 26, 2027”, but the live organiser pages returned 5.6 KB shells
    and the exhibitor manual returned 403. With no capture holding the dates, the row
    is omitted rather than cited from a snippet.

13. **MWC27 and CIIE** are both organiser-printed and captured; their dates are the
    strongest event evidence in the bundle.

14. **Mira and AI Tinkerers all-cities lanes.** The three miragather pages are large
    (1.98–2.14 MB) but their text extracts are navigation only (104, 104 and 69
    bytes): 0 event rows were read. `aitinkerers.org/all_cities` is a Cloudflare
    interstitial (“Just a moment...”, 16-byte text): blocked, not checked-and-empty.
    The Luma Decentralized AI Days past-events page was fetched but its extract holds
    no row: 0 Shanghai events read.

## Holiday uncertainty

15. **2027/28 Shanghai school year.** The education commission has published the
    2026/27 calendar only. September 2027 onward is declared pending with
    `needs_human_verify: true`, not asserted as “no break”.

16. **Compensatory workdays.** Five 2027 dates are stored as `substitute_workday`
    with `is_holiday: false`. They must never be painted as holidays; a reader
    filtering `kind == public_holiday` will not see them.
