# Source uncertainty notes (2026-12-13)

- The ddgs search backend failed on one call (served by the free-tier backend); results were
  cross-checked against direct captures before any claim.
- A search snippet is never a locator: snippet-only claims are either confirmed in a capture
  or declared unknown.
- Meetup.com group pages are client-rendered shells at capture time (document title renders as
  'Bending Spoons'); member counts are unknown except where the raw HTML carries them
  (Vilnius Blockchain Club '933 members').
- spacesworks.com answered an Incapsula shell (1,161 bytes) and r.jina.ai answered 403 for the
  same page; both soft-failure bodies are kept on disk.
- The govilnius Meeting Spaces table columns are unlabeled in the captures. The column order
  [reception, theatre, banquet, classroom, U-shape, boardroom] is inferred from About-text
  corroboration: Hotel Vilnia 'one conference hall for up to 50 people' vs table '55 50 ...',
  Amberton 'Max capacity: 25 delegates' vs '50 25 ...', Best Western 'Max capacity: 400 delegates'
  vs '366 400 ...'. Every govilnius-sourced capacity carries needs_human_verify.
- The Lithuanian AI Summit ticket prices are client-rendered on ai.lt ('EARLY BIRD PRICING!' with
  no figures in the capture); an aggregator snippet prints 'EUR 420–640 (excl. VAT)' — discovery
  layer only, not quoted from a capture.
- PyCon Lithuania 2027: the organiser page prints 'Autumn 2027' (no exact date); the upnext
  aggregator prints '28 Apr 2027' (source via dev.events). Conflict recorded; the official page is
  authoritative, so the event is excluded from events.json.
- FX: single dated rate EUR->USD 1.07961 (open.er-api.com, time_last_update_utc Sun, 13 Dec 2026
  00:02:32 +0000). Every EUR figure is converted with it; printed figures are preserved verbatim.
- Photo HTTP statuses were best-effort live-checked (Range GET, 5s timeout); 0 = check failed.
- Registry HOL-LT merge state: the registry carries the 7 LT:vilnius school rows + LT-VIL-COV-01;
  the fragment's pending coverage row LT-VIL-COV-02 is NOT in the registry coverage array.
