# FX evidence — Vancouver 2027 (Bank of Canada rate, 2026-11-30)

Source: `captures/fx_boc_2026-12-01_range.xml` -> https://www.bankofcanada.ca/valet/observations/FXUSDCAD/xml?start_date=2026-11-24&end_date=2026-12-01 -> HTTP 200, 777 bytes, fetched 2026-12-01.
The Valet file's most recent observation is `<o d="2026-11-30"><v s="FXUSDCAD">1.4275</v></o>`; the 2026-12-01 observation was not yet published at the access time. The series is 'Daily average exchange rate of the US dollar in Canadian dollars', so **USD 1 = CAD 1.4275** and **CAD 1 = USD 0.7005** for this run.

Cross-check: `captures/fx_ecb_2026-12-01.xml` (ECB, dated 2026-12-01) prints USD 1.0907 and CAD 1.5550 per EUR, which implies USD 1 = CAD 1.4257 (1.5550 / 1.0907), 0.13% below the Bank of Canada figure. The Bank of Canada rate is the conversion basis because it is the Canadian authority and the only source that quotes USD/CAD directly; the ECB cross is recorded so a reader can see the spread.

## Hand recomputations (every USD figure in venues.raw.json)

- Dunbar Community Centre — Room 202: CAD 48.25/hour x 8 h = CAD 386.00 = USD 270.4028 -> stored USD 270.40; hourly USD 33.8004 -> stored USD 33.80; reverse check 270.40 / 1.4275 = CAD 386.00 against the printed CAD basis.
- Dunbar Community Centre — Room 212: CAD 48.25/hour x 8 h = CAD 386.00 = USD 270.4028 -> stored USD 270.40; hourly USD 33.8004 -> stored USD 33.80; reverse check 270.40 / 1.4275 = CAD 386.00 against the printed CAD basis.
- Dunbar Community Centre — Room 209 (Dance Studio): CAD 43.00/hour x 8 h = CAD 344.00 = USD 240.9807 -> stored USD 240.98; hourly USD 30.1226 -> stored USD 30.12; reverse check 240.98 / 1.4275 = CAD 344.00 against the printed CAD basis.
- Dunbar Community Centre — Room 006: CAD 53.50/hour x 8 h = CAD 428.00 = USD 299.8249 -> stored USD 299.82; hourly USD 37.4781 -> stored USD 37.48; reverse check 299.82 / 1.4275 = CAD 427.99 against the printed CAD basis.
- Kitsilano Community Centre — Lobby Room: CAD 50.00/hour x 8 h = CAD 400.00 = USD 280.2102 -> stored USD 280.21; hourly USD 35.0263 -> stored USD 35.03; reverse check 280.21 / 1.4275 = CAD 400.00 against the printed CAD basis.
- Kitsilano Community Centre — Multipurpose Room: CAD 40.00/hour x 8 h = CAD 320.00 = USD 224.1681 -> stored USD 224.17; hourly USD 28.0210 -> stored USD 28.02; reverse check 224.17 / 1.4275 = CAD 320.00 against the printed CAD basis.
- Hillcrest Community Centre — Multipurpose Room 322: CAD 45.00/hour x 8 h = CAD 360.00 = USD 252.1891 -> stored USD 252.19; hourly USD 31.5236 -> stored USD 31.52; reverse check 252.19 / 1.4275 = CAD 360.00 against the printed CAD basis.
- Hillcrest Community Centre — Multipurpose Room 328: CAD 45.00/hour x 8 h = CAD 360.00 = USD 252.1891 -> stored USD 252.19; hourly USD 31.5236 -> stored USD 31.52; reverse check 252.19 / 1.4275 = CAD 360.00 against the printed CAD basis.
- Hillcrest Community Centre — Kitchen & Multipurpose Room 320: CAD 45.00/hour x 8 h = CAD 360.00 = USD 252.1891 -> stored USD 252.19; hourly USD 31.5236 -> stored USD 31.52; reverse check 252.19 / 1.4275 = CAD 360.00 against the printed CAD basis.
- Kerrisdale Community Centre — Room 015: CAD 61.20/hour x 8 h = CAD 489.60 = USD 342.9772 -> stored USD 342.98; hourly USD 42.8722 -> stored USD 42.87; reverse check 342.98 / 1.4275 = CAD 489.60 against the printed CAD basis.
- Kerrisdale Community Centre — Room 221: CAD 61.20/hour x 8 h = CAD 489.60 = USD 342.9772 -> stored USD 342.98; hourly USD 42.8722 -> stored USD 42.87; reverse check 342.98 / 1.4275 = CAD 489.60 against the printed CAD basis.
- Kerrisdale Community Centre — Room 222: CAD 61.20/hour x 8 h = CAD 489.60 = USD 342.9772 -> stored USD 342.98; hourly USD 42.8722 -> stored USD 42.87; reverse check 342.98 / 1.4275 = CAD 489.60 against the printed CAD basis.
- Kerrisdale Community Centre — Room 109: CAD 71.40/hour x 8 h = CAD 571.20 = USD 400.1401 -> stored USD 400.14; hourly USD 50.0175 -> stored USD 50.02; reverse check 400.14 / 1.4275 = CAD 571.20 against the printed CAD basis.
- Mount Pleasant Community Centre — Multipurpose Room 2: CAD 45.00/hour x 8 h = CAD 360.00 = USD 252.1891 -> stored USD 252.19; hourly USD 31.5236 -> stored USD 31.52; reverse check 252.19 / 1.4275 = CAD 360.00 against the printed CAD basis.
- West End Community Centre — Denman Room: CAD 60.00/hour x 8 h = CAD 480.00 = USD 336.2522 -> stored USD 336.25; hourly USD 42.0315 -> stored USD 42.03; reverse check 336.25 / 1.4275 = CAD 480.00 against the printed CAD basis.
- West End Community Centre — Bidwell Room: CAD 50.00/hour x 8 h = CAD 400.00 = USD 280.2102 -> stored USD 280.21; hourly USD 35.0263 -> stored USD 35.03; reverse check 280.21 / 1.4275 = CAD 400.00 against the printed CAD basis.
- Coal Harbour Community Centre — Multi-Purpose Room: CAD 120.00/hour x 8 h = CAD 960.00 = USD 672.5044 -> stored USD 672.50; hourly USD 84.0630 -> stored USD 84.06; reverse check 672.50 / 1.4275 = CAD 959.99 against the printed CAD basis.
- Coal Harbour Community Centre — Activity Room: CAD 75.00/hour x 8 h = CAD 600.00 = USD 420.3152 -> stored USD 420.32; hourly USD 52.5394 -> stored USD 52.54; reverse check 420.32 / 1.4275 = CAD 600.01 against the printed CAD basis.
- The Beaumont Studios — B1 Gallery: CAD 75.00/hour x 8 h = CAD 600.00 = USD 420.3152 -> stored USD 420.32; hourly USD 52.5394 -> stored USD 52.54; reverse check 420.32 / 1.4275 = CAD 600.01 against the printed CAD basis.
- The Beaumont Studios — Main Hall: CAD 100.00/hour x 8 h = CAD 800.00 = USD 560.4203 -> stored USD 560.42; hourly USD 70.0525 -> stored USD 70.05; reverse check 560.42 / 1.4275 = CAD 800.00 against the printed CAD basis.
- Centre for Digital Media — Classrooms A & B (combined): CAD 700.00 (printed day rate) / 1.4275 = USD 490.3700; reverse check 490.37 x 1.4275 = CAD 700.00 against the printed CAD 700.00.
- Heritage Hall — Ballroom: CAD 3440.00 (printed day rate) / 1.4275 = USD 2409.8100; reverse check 2409.81 x 1.4275 = CAD 3440.00 against the printed CAD 3440.00.

The reverse check returns every printed CAD amount within 0.01 CAD, so no figure is rounded into a different price.

## Notes

- All prices are printed Canadian rates and are recorded as published; GST is not added or removed. Records with 'plus GST', '+TAX' or an unstated tax status carry a final-quote question.
- Hourly rates are materialised at the 8-hour fallback window (09:00-17:00), never silently turned into a day rate; the multiplication is stated in each record's `rate_estimate_note`.
- No price in the bundle exceeds USD 5,000: the highest is Heritage Hall's printed Saturday block, CAD 3,440 = USD 2,409.81.
