# Source uncertainty notes (2026-12-13)

- ddgs backend failed repeatedly during this run (search served by keenable/exa); results
  cross-checked against direct captures before any claim.
- A search snippet is never a locator: snippet-only claims are either confirmed in a capture
  or declared unknown.
- Meetup.com group pages are client-rendered shells at capture time; member counts/cadence are
  unknown except where the raw HTML carries them (Global AI Berlin "1,921").
- eventlocations.com and r.jina.ai both answered 403 for the Rollbergkiez space; both soft-failure
  bodies are kept on disk.
- The registry HOL-BERLIN card (t_12e62e7a) was still running at read time; "DE:berlin" had zero
  rows, so the approved layers read here are "DE" and "DE-BE" exactly as printed.
- FX: single dated rate EUR->USD 1.07961 (open.er-api.com, time_last_update_utc Sun, 13 Dec 2026
  00:02:32 +0000). Every EUR figure is converted with it; printed figures are preserved verbatim.
- Photo HTTP statuses were best-effort live-checked (Range GET, 8s timeout); 0 = check failed.
