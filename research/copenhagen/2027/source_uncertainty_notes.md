# Source uncertainty notes (2026-12-14)

- Search backends: ddgs failed repeatedly during this run; results were served by exa / firecrawl /
  keenable / parallel backends. Every claim was cross-checked against a direct capture before use;
  a search snippet is never a locator — snippet-only facts are declared unknown in the records.
- The bare `DK` national public-holiday layer is absent from the registry. Only the `DK:copenhagen`
  school layer was read verbatim (10 school_holiday + 10 coverage rows, grade `authority_flagged`).
  No Danish national public rows were invented and the registry was not edited.
- Capacity tables (Crowne Plaza Copenhagen Towers, Scandic Copenhagen, Copenhagen Marriott/Pier) print
  per-room figures whose column alignment is a leading-alignment inference; some rows print fewer values
  than the header columns. Logged per record, never silently resolved or combined.
- Talent Garden Rainmaking capacity grids differ between Venuu (Seated 60 / Conference 50 / Standing 150)
  and Spacebase (Theatre 150 / "1 - 150 people"). Both versions are recorded; never combined.
- The Claude Code meetup (miragather-ai) prints a venue field "Somewhere in Gentofte" while its
  description says "back at Saxo Bank" — both recorded as a conflict, never combined.
- Blocked primaries kept as soft-failure evidence: republikken.dk (454), amalie6.dk (000, Wayback
  "not archived"), bloxhub.dk (000, Wayback 404), spacesworks.com/en/dk/4989 (Incapsula shell),
  regus.com/da/dk/4989 (957-byte shell), liquidspace (403), scandichotels.com main (403, Wayback used),
  djmag.com Ved Siden Af (403, Wayback used), spacesworks meeting-rooms (Incapsula shell).
- The Wayback snapshots for Scandic Sydhavnen (2026-01-20) and Ved Siden Af (2022-10-11) carry their
  own capture dates; freshness gaps are noted in the records.
- FX: single dated rate DKK->USD 0.144567 (open.er-api.com, time_last_update_utc Mon, 14 Dec 2026
  00:02:31 +0000). Every DKK figure is converted with it; printed figures are preserved verbatim.
- Photos: view kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane);
  `photos` arrays are empty pending the photo card.
- Community member counts/cadence are not parsed from the meetup captures this run; contact routes are
  recorded per community and each community cites its own page capture.
