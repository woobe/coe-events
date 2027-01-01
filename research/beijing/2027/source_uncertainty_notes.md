# Beijing 2027 — source uncertainty notes

## Declared gaps (for a reader)
- No room prints a 09:00–21:00 hire interval or a closing time — the preferred 12-hour window is unknown for all 24 rooms.
- No room prints a 2027 availability, hold or priced offer — every record needs a written 2027 quote.
- Catering, food delivery and alcohol are unknown on all 24 rooms (no captured page prints a rule).
- Screen, wifi, recording and transit (station plus source) are unknown on all 24 rooms.
- 18 of 24 pins are unsourced (no saved geocoder response yet); 6 rooms are sourced from 5 distinct saved Nominatim captures (JW Marriott x2 share one).
- The 2027/28 `CN:beijing` school year is pending (BJ-COV-02) — no 2027学年 校历 published at the access date.
- `CN:beijing` is the compulsory-education stage 校历 only; the non-compulsory segment prints different starts (winter break from 2027-01-25, summer break from 2027-07-13).
- No organiser-dated 2027 events were captured with a printed venue and capture in this pass.

## Holiday interaction
- `CN` 8 public rows: New Year 2027-01-01..03; Spring Festival 2027-02-05..13; Qingming 2027-04-03..05; Labour Day 2027-05-01..05; Dragon Boat 2027-06-09; Mid-Autumn 2027-09-15; National Day 2027-10-01..07; 2028-01-01.
- The 5 `substitute_workday` rows (2027-01-31, 2027-02-14, 2027-05-08, 2027-09-26, 2027-10-09) are proven excluded from holiday spans — stored as workdays, never as holidays.
- `CN:beijing` school rows (京教办〔2026〕4号, edition `c0db3d96`): 寒假 2027-01-18→2027-02-21; 暑假 2027-07-06→2027-08-31.
- No operator gallery photo was captured for any room: `photos.raw.json` is 0 records with all 24 rooms listed in rooms_without_image (declared photo gap, not a missing file).
