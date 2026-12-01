# Source uncertainty notes — Stockholm 2027

Access date **2026-12-01**. This file states where the evidence is thin, contradictory or silent. Nothing here upgrades to a fact by being repeated.

## 1. Capacity
- The 21 records split by `capacity_basis` as follows: **13 `seated`**, **5 `venue_claim`**, **1 `standing`** and **2 `unknown`**. Eighteen quote a room-level or layout seat figure in `observed_facts` (the nineteenth, Färgfabriken, prints only a building-wide 40–1,100 range); none was derived from floor area.
- Five records are `venue_claim`, each on purpose: Convendum Brahegatan 10 (location-level "mötesrum med plats för upp till 80 personer", no room chart), Epicenter Technium ("up to 45 people"), Westmanska Adlersparre ("Max 50 personer"), Färgfabriken Lilla salen (building-wide 40–1,100 only) and Ulfsunda Rikssalen (venue-wide "mötesrum för 2-100 personer"). A booking reply should name the room and the layout before any of the five is treated as a 50-seat room.
- SNS "Stor konferenssal" prints **45 boardroom / 90–100 theatre**. The record stores 45 (the smaller, defensible figure) and carries a room-assignment question; using 100 would overstate the seated capacity.
- Two records store 0 with `capacity_basis: unknown` (Impact Hub Stockholm, Nordic Light Hotel). Zero here means "not published", not "no capacity"; the scorer treats them as leads and they are never selectable.

## 2. Price
- Ten records carry a printed SEK figure from the operator's own page. Eleven carry none, and every one of those carries a `final_quote`/`cost_unknown` question.
- VAT is the largest single ambiguity: SIS, SNS and Sjöfartshuset print prices whose VAT status is stated on the page in two cases only (Sjöfartshuset: "excl. VAT"; SNS: "Moms tillkommer"). SIS prints a day rate without a VAT line. Adding 25% Swedish VAT to the SIS or 7A figures would raise them materially, and that is exactly why the question is attached rather than assumed.
- 7A Aulan and Cecil Ivar print **"from"** figures (SEK 32,900 and SEK 16,000). A floor is not a Saturday quote.
- Per-person conference packages (hotels, Westmanska, Ulfsunda) were **not** multiplied by 50. That would be a derived price presented as a published one.

## 3. Transit
- Ten rooms name a stop on their own pages: SIS (St Eriksplan, plus Odenplan commuter rail), 7A Posthuset (Stockholm Central), Färgfabriken (Liljeholmen), SU Aula Magna (Universitetet), Convendum Brahegatan 10 (Östermalmstorg), Westmanska (Hötorget / Rådmansgatan / Stockholm City), Nordic Light (Centralstationen).
- Eleven print only an address. Their nearest stop is **unknown**, not inferred from the postcode, and each carries a `location` question. A booking reply naming the stop moves them from lead to shortlist_ready.
- Westmanska has a named stop but **no street number** on the captured page, so its coordinate is null and its map location is unknown. Ulfsunda's address lookup returned no hit, so its coordinate is null too.

## 4. Venue status and conflicts
- **Wenner-Gren Center** is under renovation; the owner prints "2027 öppnar vi återigen portarna" and "klart under andra kvartalet 2027", and a directory listing says it opens in March 2027. The two do not agree, and neither is a booking date. The building is separated into `venues.closed.json` and not scored.
- **Convendum** carries "CONVENDUMS REKONSTRUKTION HAR LYCKATS OCH VUNNIT LAGA KRAFT" on its own page — a completed company reconstruction. The page is current, but solvency is a question for a booking reply, not something a research record can settle.
- **Nacka konferenscenter**: the room is at Griffelvägen 11 while Dieselverkstaden's own "hitta hit" text describes Marcusplatsen 17. They are different buildings, so the Sickla transit text is **not** transferred to the conference centre.

## 5. Calendar
- The Data Innovation Summit page prints "18 – 20 MAY 2027" but the captured page does **not** print the venue; Kistamässan appears only in third-party listings, so the venue is left out of the record and carried as a verification question.
- AWS Summit Stockholm 2027 is **not recorded**: AWS's own page still shows the 2026 edition (7 May 2026), and the only 2027 date found (12 May 2027) comes from a Dutch trade-fair aggregator. An unannounced edition is an unknown, not a date.
- Two 2027 virtual talk-series dates (2027-01-14, 2027-01-21) exist in the community data but are **online**, so they are not calendar rows for an in-person day.

## 6. Holiday registry
- Source is the plan-event registry edition 2026-11-28, read-only: 12 SE public rows and 7 SE:stockholm school rows touching 2027, plus one coverage row per scope attesting 2027-01-01..2028-01-07.
- **The registry carries no SE public row for 1 May 2027**, although the date is a Saturday inside the attested coverage window. This research does not fill it and does not assert a holiday; it is declared as a registry gap for the holiday card to resolve.
- The registry carries **no Stockholm civic/municipal holiday row**, so no patron-saint or city day is asserted.

## 7. Platform policy
- Venuu.se was used to discover rooms and to cross-check names and capacities. It is **not** a registered platform in `references/venue_platforms.json`, so no record uses it as `source_url`. Where a capacity or a price appears only on venuu (Nordic Light "Coron" 52, Studio Biblom 35, Klarabiografen 78), that number is named in a verification question or a discovery-log rejection, never in a record field.
- Tagvenue was opened for Stockholm and returned 404; Giggster and Space Cloud have no Stockholm coverage in the registry. No platform lane produced a record.

## 8. Sourcing habits that limited this run
- Several operator pages are JavaScript-rendered. Headless Chromium (`chrome-headless-shell`, `--dump-dom`) was used for Kulturhuset and for four rooms whose galleries curl could not reach; the plain `curl` HTML is what most records cite.
- Meetup delists groups aggressively: six plausible slugs returned "Group not found", and a 2019–2022 event history is often all that remains. Dormant groups are kept only as labelled historical context.
