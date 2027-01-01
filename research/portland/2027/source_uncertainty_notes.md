# Portland 2027 — source uncertainty notes (declared gaps)

These are the claims that could not be backed by a capture, or the inputs that are pending. Each is written as unknown rather than guessed. No date is recommended.

## Registry / holiday gaps

1. **Registry merge pending (US-OR:portland).** The approved fragment `references/holiday-fragments/us-or-portland.json` (scope `US-OR:portland`, card `t_a2ebce38`, APPROVED round 1) is the school authority, but `references/school_holidays.json` carries **0 rows** for `US-OR:portland` at the access date (edition `f8744935`). The fragment is cited verbatim; the pending edition merge is a declared gap. Recheck trigger: PPS publishes or adopts the 2027-28 District Calendar, or the registry merge card lands.
2. **PPS 2027-28 District Calendar unpublished.** The summer-break **end** is unknown (PPS-SCH-08 derived start 2027-06-12, end `null`, status `unknown`; coverage row PPS-COV-02 2027-06-12..2028-01-07 is `unknown`/`pending`). The 2027-28 autumn and winter breaks are a pending gap, never inferred.
3. **No US-OR state layer.** The registry carries no Oregon state-scope row, so no Oregon state holiday is asserted. An Oregon state-scope card would be a separate decision.
4. **No City of Portland municipal holiday row.** Only the US federal layer is used; no Portland city holiday is asserted.
5. **Name collision (Maine PPS).** The Maine "PPS 27-28_Draft Calendar" board-portal document is Portland Public Schools, **Maine**, not Oregon; it is not merged into `US-OR:portland`.

## Venue gaps

6. **Revolution Hall — Show Bar:** no published capacity or rate in the capture; recorded `capacity_comfortable 0` + `capacity_basis unknown`, `cost_unknown`. Needs a final quote and a capacity figure.
7. **Portland State University — Native American Student & Community Center (NASCC):** the page prints a venue range "24 to 230" with no per-room figure; recorded `capacity_comfortable 0` + `capacity_basis unknown`, `cost_unknown`. Which room seats near 50 is unconfirmed.
8. **Leftbank Annex / Greatroom:** **CLOSED** (kept and separated in `venues.closed.json`). The capacity one-sheet (`Greatroom_OneSheet_FullCapacity_jan2021.pdf`) is historical; no 2027 availability is printed.
9. **Cost unknown across many rooms:** Portland Meeting Space, CENTRL Office, OSU Portland Center (Heritage/Pioneer), Pittock Mansion, PAM (Swigert Warren Community Commons, Boyle West Plaza), Residence Inn Everett A, The Garden Tavern, Alberta Abbey, Enterprise Blockchain Club venue — no printed rate; each is `cost_unknown` with a cost verification question, never a manufactured figure.
10. **Screen / Wi-Fi unknown:** several rooms print no screen or Wi-Fi figure (OMSI Fishbowl, PSU Smith 298, The Den, Revolution Hall, Multnomah Community Room, Lan Su, Pittock, Garden Tavern, Taborspace Annex/Muir/Day, United Way 103, Portland Meeting Space, OSU Heritage, PAM West Plaza). Each carries a soft screen/Wi-Fi verification question.
11. **Accessibility:** rooms that print nothing about accessibility carry an accessibility verification question and a declared gap; no ADA claim is manufactured.
12. **Enterprise Blockchain Club (venue + activity):** `enterpriseblockchain.club` returned **HTTP 522 (empty body)** at access; the "3rd Thursday at NedSpace" pattern is a search snippet, not a captured fact. Activity status and venue are unknown, not dormant. NedSpace itself closed December 1, 2026.
13. **Web3Collab Portland:** the Meetup group page returns **"Group not found"**; the "2000+ members in 25 U.S. cities" figure is a search snippet, not a captured fact. Membership and activity are unknown.

## Community / event gaps

14. **Miragather:** no Portland records in any of the three parsed arrays; zero organiser-dated Portland 2027 events. The home/side pages print only the global conference-series menu.
15. **AI Tinkerers all_cities:** client-rendered city grid; "Portland" appears once as a chapter link with no event dates. The Portland chapter site prints past events (Nedspace, 2024–2026) and "Last updated: December 2026" but no 2027 date.
16. **Decentralized AI Days (luma):** client-rendered past-events list; no event names or venues in the capture; no "Portland" string. The owner's own past events carry no Portland edition.
17. **AI Portland fair venue conflict:** aipdx.info names "Upstart Collective" while the Meetup listing prints "Location not specified yet"; both versions are recorded, never combined. The venue is unconfirmed.
18. **Captured community editions print month/day without a year** (AITTG Portland, Web3 Developer Meetup): the year is not printed, so no 2027 date is asserted from them.

## Coordinate provenance

19. All 21 unique venue addresses geocoded and matched (Census `Public_AR_Current`, saved under `captures/geo/`). No venue pin is marked unsourced. The Census match for "116 SE Yamhill St. Portland, OR 97217" returned `116 SE YAMHILL ST, PORTLAND, OR, 97214` (the operator page printed 97217; the Census match is 97214) — the printed address is recorded as-is and the coordinate traces to the saved response.