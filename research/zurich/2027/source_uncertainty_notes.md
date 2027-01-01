# Source uncertainty notes (2026-12-14)

- Search backends were flaky this run (ddgs failed repeatedly; results served by keenable/exa/
  firecrawl/parallel). Every claim was cross-checked against a direct capture before it was written.
- A search snippet is never a locator: snippet-only claims are either confirmed in a capture or
  declared unknown. The Seatsmatch price snippets for Westhive/Bluelion are snippets, not locators;
  those venues are recorded cost-unknown.
- Meetup.com group pages were captured (HTTP 200, 158-236 KB); member counts appear in the captured
  HTML and are quoted from it. Cadence and co-host policy are unknown where not printed.
- The task brief says "Prices in EUR"; every Zurich venue prints CHF. CHF is the operative currency;
  the EUR->USD rate is captured only for completeness.
- FX: single dated rate CHF->USD 1.159533 (open.er-api.com, time_last_update_utc Mon, 14 Dec 2026
  00:02:31 +0000). Every CHF figure is converted with it; printed figures are preserved verbatim.
- Photo HTTP statuses were NOT live-checked in this run (0 = not checked); view kinds are
  filename/alt-derived, not visually verified (no vision tooling in this lane).
- The registry CH:zurich layer is school-only (fragment card t_1a848324 added no public parent);
  Zurich cantonal public holidays are printed in the city ICS/PDF but are not registry rows —
  declared as a gap, not copied as holiday rows.
- The Christmas-break end date differs by one day between the city Volksschule print and the canton
  Mittelschulen table (ZUR-SCH-01, ZUR-SCH-10) — carried as verification questions, not merged.
- Blocked sources kept on disk: LanguageMasters HTTP 404 (soft-404 shell), Naboo HTTP 429
  (rate-limit shell), Spacebase HTTP 202 (challenge shell; r.jina.ai reader fallback used and kept
  beside the shell with reader="r.jina.ai").
- ema-house / stageone / zone-halle / swiss-game-hub / spacebase street addresses are not printed in
  their captures; their geo is derived from a Nominatim name/locality query (precision tier noted in
  each record's geo.precision_tier).