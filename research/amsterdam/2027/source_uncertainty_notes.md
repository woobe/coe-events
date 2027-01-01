# Source uncertainty notes — Amsterdam 2027

Access date: 2026-12-13. Companion to `evidence_summary.md`. Everything here is derived from
the research tree; nothing is invented.

## What the captures are

- The `captures/` tree holds response bodies saved at access (html/txt/pdf/json). Per-file
  http code, bytes, sha256, effective URL and fetch time are in each directory's
  `fetch_status.tsv`; geo responses carry their own `capture_manifest.tsv`.
- The calendar lane's captures are under `captures/calendar/`, the communities lane's under
  `captures/communities/`, the discovery lane's under `captures/discovery/`, the FX capture at
  `captures/venues/fx-eur-usd.json` and the geocoder responses at `captures/geo/`.

## Blocked / degraded sources (named, not omitted)

- `aitinkerers.org/all_cities` — HTTP 403 Cloudflare challenge shell on direct fetch
  (`captures/calendar/aitinkerers_all_cities.html`, 5,340 bytes, title 'Just a moment...').
  Recorded as a challenge shell per the card rule. The `r.jina.ai` reader fallback was captured
  (200, 75,200 bytes) and the Amsterdam chapter page itself was fetched directly (HTTP 200,
  615,695 bytes) — the chapter exists and prints 'Next: Tue' with the Dec 15, 2026 event.
- `meetingroomsamsterdam.nl` — direct curl produced no body (connection failure); the
  `r.jina.ai` reader fallback was captured (200, 11,437 bytes) and carries the room rates.
- `nieuwdakota.com` — direct fetch failed (no body); `r.jina.ai` returned HTTP 422 (264 bytes,
  kept as evidence); the Wayback snapshot `web.archive.org/web/20260715070133/...` (200,
  11,457 bytes) carries the closing notice.
- `cafesoleilamsterdam.nl/nl/vergaderlocatie-amsterdam` — HTTP 200 but redirected to
  `trattoriaastoria.nl/?van=soleil`; the Wayback attempt returned 404. The meeting-room
  headcounts and hire figures therefore exist only in the search snippet and are declared
  unknown in the record.
- `corner.inc/place/27013` and `postcard.inc` (Venu) — HTTP 429 rate-limit shells kept as
  evidence; the `r.jina.ai` fallback (200, 13,501 bytes) carries the 'Permanently Closed' status.
- `dev.events` (web3/blockchain Amsterdam) — HTTP 200 but client-rendered shell: 'Something went
  wrong while talking to the server'; no dated rows in the capture.
- `conferencegrid.com` — HTTP 200; prints '3 entries' but no dates in the captured body.
- `ai-builders.amsterdam` — DNS failure (curl exit 000, no body). `emerce.nl` — HTTP 200 but a
  1,546-byte shell.
- `luma.com/decentralized_ai_events?period=past` — HTTP 200 (121,903 bytes); the
  `__NEXT_DATA__` payload carries the calendar object and `event_start_ats` (8 past dates,
  2025-03-29 .. 2026-10-10) with an empty upcoming list; no Amsterdam-printed event and no
  2027 date.

## Inference vs captured fact

- Cluster assignments are inferences from printed addresses plus the Nominatim district labels;
  the record stores both (evidence.cluster, geo_tier).
- The 50-person fit per venue is the smallest published room/configuration covering 50 (or the
  real figure with the shortfall declared); the capacity_quote carries the printed line.
- USD conversions use one dated FX rate (EUR→USD 1.07961, 2026-12-13) applied to printed EUR
  figures only; quote-only venues keep cost unknown.
- PyData's 'Thursday the 26th of March' carries no year in the capture; 26 March is a Thursday
  in 2026 and a Friday in 2027, so the printed edition is read as 2026 — flagged as a
  verification question, never asserted.
- The foundercal 'Monthly Meetup' listing prints no organiser name; the record says so.
- The AI Tinkerers past-edition ISO dates (2026-09-03, 2026-10-07, 2026-10-27, 2026-11-03) are
  printed on the chapter page capture; the Dec 15, 2026 event is the chapter's next event.

## Registry provenance

- School-break spans and holiday weekdays are copied verbatim from the approved registry rows
  (`NL`, `NL:amsterdam`; rows NL-PUB-01..08, NL-AMS-01..10, coverage NL-COV-01, AMS-COV-01..11),
  never from prose. The registry file is read-only in this run; no registry edits were made.
- The registry carries exactly two NL jurisdiction ids — no separate NL regional
  public-holiday layer exists to read; nothing was invented.
