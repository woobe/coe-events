# Source uncertainty notes (2026-12-14)

- A search snippet is never a locator: every venue fact is taken from its own captured Eventective page; snippet-only claims are declared unknown.
- Eventective venue pages are marketplace listings; they print capacity, a "for 50 Guests/People" price range, an amenities block and an address, but no screen/recording/transit/event-window statements. Those fields are `unknown` with questions, not guessed.
- Meetup.com group pages are client-rendered shells at capture time; member counts and cadence are unknown unless the raw HTML carries them. The shared phone "13368510965" and "x.com/Meetup" link on the four Meetup captures are Meetup template artifacts, not group-specific contacts.
- aitinkerers.org/all_cities answered 403 (Cloudflare challenge); the soft-failure body is kept on disk. The Edmonton chapter page edmonton.aitinkerers.org is live but lists past 2026 meetups only.
- luma.com/decentralized_ai_events?period=past is client-rendered; 8 past-event timestamps are printed but no event names or venues, and no Edmonton event appears.
- Nominatim geocoding: `ecvo` failed both queries (pin unsourced); `the-villa-by-nerval` and `university-of-alberta-botanic-garden` carry address/postal conflicts recorded, not resolved. Where a POI name differs from the venue name (e.g. "The Whiskey Barn" at the Smoke BBQ Bar address), the address-level match is recorded as printed.
- FX: single dated rate CAD->USD 0.695663 (open.er-api.com/v6/latest/CAD, time_last_update_utc Mon, 14 Dec 2026 00:02:31 +0000). Every CAD figure is converted with it; printed figures are preserved verbatim.
- Registry: the CA/CA-AB/CA-AB:edmonton rows are copied verbatim from `school_holidays.json`; the same 41-row set (hash 33c2528b13333b71) appears in editions 1838bd48, a7ca434d and e03d9ce2. AB-EDM-SCH-09 Summer Break is rule_derived with needs_human_verify true.
- Photo HTTP statuses were best-effort live-checked (Range GET, 5s timeout); 0 = check failed. View kinds are filename/alt-derived, NOT visually verified (no vision tooling in this lane).
