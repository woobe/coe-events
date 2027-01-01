# Beijing 2027 — evidence summary

- 24 venue records in `venues.raw.json` (Chaoyang 6, Haidian 6, Dongcheng 6, Xicheng 6).
- Canonical `validate_schema.py` exit 0 (venue kind); canonical `score_venues.py` exit 0.
- `venues.shortlist.json` md5 `dbecd05fbf75004eb1d656e4b8c6047a`: 0 eligible, 21 shortlist_ready, 3 lead.
- Printed prices (CNY, at 7.2 CNY/USD working rate, 2026-12-24): Regus Shuangqiaomen CNY 50/hr ($6.94), Regus Dongbaijiacun CNY 80/hr ($11.11), Regus Zhongguancun CNY 150/hr ($20.83), Regus Zhongguancun New Oriental CNY 150/hr ($20.83), Regus Wangjing Building MR-02 CNY 459/day ($63.75), Executive Centre China Central Place L24 Room 24A CNY 660/hr ($91.67), WeWork Huihuang Boardroom CNY 1,000/hr ($138.89).
- Coordinates: 6 rooms sourced from 5 distinct saved Nominatim responses (JW Marriott Beijing Central x2 rooms share one capture, Westin Beijing Financial Street, Sheraton Grand Beijing Dongcheng, Grand Mercure Beijing Central, Wangjing); 18 rooms marked unsourced pending a geocoder response.
- Holiday layer: `CN` 8 public rows + 5 `substitute_workday` rows (never holidays) + `CN:beijing` school rows (寒假 2027-01-18→2027-02-21, 暑假 2027-07-06→2027-08-31), edition `c0db3d96` (sha `c0db3d96eb661c128a6d709338b42f4c8ffd97226015e944dcba3e7102bf0e0c`). 2027/28 school year pending (BJ-COV-02).
- Brief: 50 people, 09:00–21:00 preferred (09:00–17:00 acceptable), soft budget USD 5,000, calendar 2027 only.

- Capacity note: many 50-person capacities are assumed from generic room ranges, not printed room capacities (flagged in each record's observed_facts); shortlist tiers are unchanged (md5 dbecd05fbf75004eb1d656e4b8c6047a).
- Photos: `photos.raw.json` carries 0 photo records — no operator gallery image was captured for any of the 24 rooms; the photo gap is declared explicitly (rooms_without_image, all 24).
