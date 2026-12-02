# Source uncertainty notes — Ho Chi Minh City, 2027

Access date 2026-12-02. This file records conflicts and things the evidence does not settle. It is not a date proposal.

## Conflicts and dual dates

- **Tết closure.** The brief gives 5-13 February 2027 as the practical closed window. The Government's published 2027 leave schedule gives the statutory public-employee block as 4-10 February 2027 (five statutory days 4-8 February plus compensatory 9-10 February). Both are recorded: the statutory block as sourced fact, the 5-13 February window as planning guidance. They are not the same thing, and the bundle does not merge them.
- **Novotel's district.** The hotel's own page prints "167 Hai Ba Trung, Xuan Hoa Ward, District 3". Some third-party guides describe the same address as District 1. The record keeps the hotel's own wording.
- **White Palace's address.** White Palace operates multiple sites. The capacity evidence used here is for "White Palace Phạm Văn Đồng" at 588 Pham Van Dong; the 194 Hoang Van Thu address belongs to a different branch and is not merged.
- **Riverside Palace's ward.** The venue prints both "Phường 1, quận 4" and "Phường Vĩnh Hội" in different places, reflecting the 2025 ward merger. The record uses the street address and District 4.
- **GDG membership.** The chapter page prints 2,567 group members; a Google Developer Program page quoted 14,000 for HCMC. The 2,567 figure is used because it is the chapter page's own count; the 14,000 is noted as a different surface, not averaged.
- **Startup Grind.** The page prints 3,500 followers and 42 events but says there are no upcoming events; a sibling page prints an April 2026 fireside. The record is graded intermittent, not active.
- **Web3 Saigon.** The series text says "monthly", but the only captured edition is dated 2024-07-14. It is graded dormant; the monthly claim is not upgraded to current activity.

## Secondary-source facts

Four capacity claims come from a captured planning article rather than the venue's own page, because the venue's capacity table is script-rendered and printed no numbers in the saved HTML:

- GEM Center Grand Pollux — Next Level, "checked against venue websites on 15 November 2026".
- Thiskyhall Sala Skylar 1 — same article.
- White Palace Hall B — same article.
- Adora Center — Inspire Hub's 18 November 2026 venue guide.

Tini Coworking's capacity and eight-hour package price also come from the Inspire Hub guide, not the operator's own page. Each record says so in `source_title` and in `evidence.observed_facts`, and each carries a verification question.

## Price ambiguities

- **BeBee Space** prints "From VND 1,000,000" and "From VND 1,800,000" without a unit. The page title says "Book by Hours or Day" but the price lines do not say which. Neither figure is converted; both records are cost-unknown.
- **Deutsches Haus (Regus)** prints "Meeting rooms Prices from VND 550,000 Per hour" on its own page in search results, but the live Regus page was blocked by Incapsula and no capture carries the figure. The record is cost-unknown rather than citing an uncaptured price.
- **Tini's** VND 9.6m is the bottom of a printed 8-hour range (VND 9.6-12.5m). The record stores the lower bound and states the range.
- **Inspire Hub's** room rate is printed as a range (VND 250,000-500,000/hour). The record uses the top of the range (VND 500,000) for a conservative estimate and states the range.
- **Toong's** VND 1.2m is a "from" floor across the event-venue band; a 50-person event may be quoted above it.

## What is not asserted

- No 2027 availability, hold, quote, deposit or cancellation term.
- No alcohol permission or licence route for any venue.
- No food-delivery permission for any venue.
- No recording capability anywhere.
- No closed venue: no operator page in the set states a closure, so `venues.closed.json` is empty rather than populated from an unverified directory status.
- No 2027-2028 HCMC school decision: the 2027-2028 bounds are the annual rule printed in the 2026-2027 decision, not a new dated table.
- No dated pupil Tết break: the registry marks that span pending.

## Geocoding

Every pin was re-queried on 2026-12-02 with Nominatim (`nominatim.openstreetmap.org/search`, jsonv2, addressdetails) and, for one address (Toong's Itaxa Building), Photon. The full response for each address is saved in `captures/geo/<slug>.json`, and every record coordinate equals a coordinate printed in its own saved response — none is hardcoded or copied from a directory. The query URL used is stored on each record as `evidence.geo`.

- `building` (17 records): the chosen response carries a house number matching the record's address (e.g. 87A Ham Nghi, 33 Le Duan, 127 Pasteur, 360D Ben Van Don) or names the venue (GEM Center, New World Hotel, Sherwood Residence, Novotel Saigon Centre, The Adora Center, Itaxa Building).
- `street` (11 records): no house-number match was returned, so the pin is a road segment of the named street, chosen as the segment nearest the venue's block. This covers Toong Nguyen Binh Khiem, Toong Thi Sach, Toong Vo Thi Sau, Toong Vo Van Tan, Toong The Global City, W200 Pasteur, W Signature Phu My Hung, Inspire Hub 1, Inspire Hub 2, The Factory and White Palace.

Known limits, stated rather than papered over: Toong Pham Ngoc Thach's "1Bis" resolves to the southern end of Pham Ngoc Thach; Inspire Hub 2's "122-124 B2" did not resolve as a house number, so its pin sits on Đường B2 in An Khanh ward (about 1.2 km from the street segment the earlier draft carried); Toong Nguyen Binh Khiem and W200 Pasteur are street segments without a house number. Three earlier saved responses that resolved to the wrong place (a cinema at 59-61 Pasteur) were discarded and replaced by the responses now on disk.
