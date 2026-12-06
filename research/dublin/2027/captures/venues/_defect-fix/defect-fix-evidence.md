# Dublin Run B Phase 0 — Defect-fix evidence (card t_1bc65905)

Date of all re-verification: **2026-12-05** (UTC). Worker: jnr-research.
Method note: every URL below was curled with the record's/capture's OWN byte strings
(no retyping); "slash-form" = WordPress `uploads/YYYY/MM/` URLs, "hyphen-form" =
`uploads/YYYY-MM-` URLs. Probe scripts in this folder reproduce every check.

## Fix 1 — b4 IMMA (`venues/irish-museum-of-modern-art-at-royal-hospital-kilmainham.json`)

**Defect (confirmed, then fixed):** the initial run withheld 5 North Range gallery
images (Johnston Room, Drawing Room, Oak Room, State Room, Reception Area) as
"broken operator gallery links". Its withheld URLs were mistranscriptions —
hyphen-form, e.g. `https://imma.ie/wp-content/uploads/2024-12-13-768x495.jpg`
(hex `...2f323032342d31322d31332d...`), which do return HTTP 404 (re-confirmed
2026-12-05 with default UA, browser UA + referer, and alt sizes:
`probe-404-body.html` is the site's own "Page not found - IMMA" 404 page).

**Live source:** `https://imma.ie/imma-venues/our-venues/the-north-range/`
(re-fetched 2026-12-05, HTTP 200, 128245 bytes — identical size to the Run A
capture; saved as `imma-north-range-LIVE-20261205.html`). The page's gallery
markup references the SLASH-form URLs, all verified HTTP 200 image/jpeg at BOTH
sizes on 2026-12-05 (`probe_capture_urls.py`, sizes 44556–392403 bytes):

- Johnston Room: `https://imma.ie/wp-content/uploads/2024/12/13-768x495.jpg` + `.../2024/12/13-2500x1611.jpg` — aria-label "Gallery thumbnail. The Johnston Room"
- Drawing Room: `.../2024/12/12-768x495.jpg` + `.../2024/12/12-2500x1611.jpg` — "Gallery thumbnail. The Drawing Room"
- Oak Room: `.../2024/12/15-768x495.jpg` + `.../2024/12/15-2500x1611.jpg` — "Gallery thumbnail. The Oak Room"
- State Room: `.../2024/12/16-768x495.jpg` + `.../2024/12/16-2500x1611.jpg` — "Gallery thumbnail. The State Room"
- Reception Area: `.../2024/12/17-768x495.jpg` + `.../2024/12/17-2500x1611.jpg` — "Gallery thumbnail. Reception Area"

**Fix applied:** all 5 restored into `photos.operator_gallery.images` (full-size
contentUrl form, matching the Great Hall/Chapel entry convention; URLs and alt
labels extracted programmatically from the capture — `imma_fix.py`);
`photos.withheld` now empty; `count` 12 → 21; gallery note rewritten with this
provenance. Verified: only the `photos` top-level key changed; final re-curl of
the 5 recorded full-size URLs = 200 image/jpeg.

**Audit finding in the same record (fixed):** the Cellars gallery
(`imma-the-cellars.html`) has 6 slides; the initial run recorded only 2 and
omitted 4 without documentation. All 4 omitted slides are LIVE (200 image/jpeg,
slash-form `2024/11/20230915_145226000_iOS.jpg`, `..._145227000_iOS-1.jpg`,
`..._145228000_iOS.jpg`, `..._145229000_iOS.jpg` — `probe_cellars_locators.py`).
Added above with the same generic-alt metadata as the 2 existing Cellars
entries (view_kind null, "not identifiable from alt").

## Fix 2 — b6 Wood Quay (`venues/wood-quay-venue-dublin-city-council.json`)

**Defect (confirmed, then fixed):** `booking_path.official.route` carried a
chimera — "Apply for a business licence, find business supports, pay commercial
rates or host an event in a Dublin City Council park or venue." — spliced from
the DCC business-events hub meta description and presented as verbatim.

**Live source:** `https://www.dublincity.ie/business-and-events` (re-fetched
2026-12-05, HTTP 200, 177433 bytes — same size as Run A capture; saved as
`dcc-business-events-LIVE-20261205.html`). Supporting line (verbatim,
`meta name="description"`): **"Find out how to apply for a business licence,
find business supports, pay rates or host an event in a Dublin City Council
park or venue."** The same wording is in the Run A capture
`dcc-business-events.html`. The chimera differed by dropping "Find out how to"
and substituting "pay commercial rates" for "pay rates". The hub's own links
include `/business-and-events/hosting-event-dublin`; it does NOT link the Wood
Quay venue page directly, so the "routes event hires to the venue pages"
framing was also removed.

**Fix applied (`fix_wq_tog_spaces.py`):** route sentence replaced with the
verbatim meta description + precise citation; the sentence now states the hub
describes its own scope (not that it routes to venue pages). The verbatim meta
description added to `booking_path.official.quotes`; the defect-fix live capture
added to `captures`. Also corrected: "The DCC footer carries 'Telephone Number
01 222 2222' (DCC main line)" → "(rendered as a tel:012222222 link; the page
does not label it as a main line)" — the footer placement was verified
(`wood-quay-venue-LIVE-20261205.html`: phone at byte 157847 inside `<footer>`
span 144395..175052; label "Telephone Number"; `tel:012222222`), but "main
line" is not a page claim.

**Re-verified unchanged claims (all supported):** venue mailbox obfuscated as
"[email protected]" with `data-cfemail="e0978f8f..."` decoding to
`woodquayvenue@dublincity.ie` (decoded live 2026-12-05, `probe_fixes.py`; a
second cfemail decodes to `customerservices@dublincity.ie`); DCB directory
capture prints `+353 1 222 2857` and `<b>Ailish McCarthy/Mark McLoughlin</b>`
in plain text (`wqv-dcb-directory.html`); "Get Directions" Google Maps link
present verbatim on the live venue page. Verified: only `booking_path` changed.

## Fix 3 — b7 TOG Hackerspace (`venues/tog-hackerspace.json`)

**Defect (confirmed, then fixed):** `photos.operator_gallery.note` cited a
camera filename `PXL_20260711_150501210` as an example of gallery "alt text".
That string matches NO real capture (grep over all tog-hackerspace captures:
0 hits) and NOT the live gallery (`tog-gallery-LIVE-20261205.html`: 0 hits) —
fabricated. The mechanism claim was also wrong: the live gallery's 51 alt
attributes all carry album names; camera-style filenames appear in image **src
URLs**, not alt text. The album-title example 'Retro Computer Festival
Cambridge 2025' also did not match the displayed title.

**Live source:** `https://www.tog.ie/gallery/` (re-fetched 2026-12-05, HTTP
200, 125887 bytes — same size as Run A capture; saved as
`tog-gallery-LIVE-20261205.html`). Supporting lines (src URLs, verbatim):
`.../gallery/open-social-night-july/cache/IMG_0204.jpg-nggid...` (alt
"Open Social Night July"), `.../gallery/retro-tech-day-july-26/cache/PXL_20260711_152746282.jpg-nggid...`
(alt "Retro Tech Day July 26"), `.../gallery/irish-radio-transmitters-society-93rd-agm-weekend/cache/9a16fec2-b6ad-4fc6-9113-7a768f03b4ba-copied-media2.jpg-nggid...`
(alt "Irish Radio Transmitters Society 93rd AGM Weekend"). Displayed title for
the Cambridge album: "Retro Computer Festival, Cambridge 26" (album slug
`retro-computer-festival-cambridge-2025`). Homepage post-image filenames
(`The_Mote_In_Gods_Eye_-_original_hardcover_edition.jpg`,
`ARISS-connection.jpg`, `kidsJumping-864x1024.jpeg`) re-verified present on
the live homepage (`tog-home-LIVE-20261205.html`, HTTP 200, 124516 bytes).

**Fix applied (`fix3.py`):** fabricated token removed from the record entirely
(it is not reproduced anywhere in the 9 records — grep-verified); mechanism
sentence rewritten to the verified src-URL facts with the 3 real examples
(extracted programmatically from the live gallery); album-title example
corrected to the displayed title; defect-fix provenance line added to the note.
Verified: only `photos` changed.

## Fix 4 — spaces-dublin (b6 batch record, audit finding)

`booking_path.official.quotes[1]` + route carried "we'll coordinate the
details." with a STRAIGHT apostrophe; the source
(`captures/venues/spaces-dublin/spaces-meeting-rooms-jina.txt`, line 392, and
the discovery capture's RSC payload) has the CURLY apostrophe "we'll".
Character-level fix to match the source exactly (`fix3.py`);
`spaces-meeting-rooms-jina.txt` added to the node's `captures` (it carries the
clean rendered text). The other two flagged quotes were verified NOT defects:
"Check live availability or connect with our local event space experts in
Dublin City for tailored advice and venue tours." appears verbatim in
`spaces-meeting-rooms-jina.txt` line 418 (rendered; the markdown link splits
it in raw form) and in the discovery capture payload; "Feeling hungry? ..."
appears verbatim in the cited discovery capture (RSC payload) and the record
already frames it as generic office-lifestyle copy, status unknown. Verified:
only `booking_path` changed.

## The other 5 records — audit results (no defects found; no edits made)

Mechanical checks (`audit.py`, `audit4.py`, `probe_pdf.py`,
`probe_cellars_locators.py`): every `quotes[]` entry across all 9 records was
checked verbatim against every capture the record cites (raw + tag-stripped
normalised + pypdf PDF extraction); every recorded photo URL live-checked
(69 URLs: 64 HTTP 200; the only 404s were the 5 mistranscribed IMMA withheld
URLs, now removed); capacity-locator quoted spans checked against cited
captures (30 spans; all value-level misses were locator-formatting artifacts,
values spot-verified: gch HeadBox 38/36/48/70/80/38 present in
`gch-headbox-suite3.html`; dogpatch "From Furniture Store..." present in
`dogpatch-about.html`; WQ Cvent "capacity for up to 200 people and 120 seated"
verbatim in `wqv-cvent.html`).

- `dublin-castle.json`: 16/16 quotes verbatim; 12/12 photos HTTP 200; capacity
  table locators verbatim. Clean.
- `dublin-city-hall.json`: 14 quotes — the single raw-form miss
  ("Cooking is not permitted on site, but food can be re-heated. Gas cylinders
  are not permitted.") is present VERBATIM in rendered text at
  `cityhall-dcc-corporate.html` line 1799 (raw HTML splits it with a
  `<strong>` tag — markup artifact, not a defect). 13/13 photos HTTP 200.
  Rotunda capacity lines verbatim. Clean.
- `dogpatch-labs.json`: both raw-form misses are markup artifacts —
  "If you are interested in becoming a member of Dogpatch Labs, please complete
  the enquiry form" verbatim at `dogpatch-faq.html` line 307 (link markup
  splits raw form; link target `https://dogpatchlabs.com/join-us/` as claimed);
  "You can book a tour by emailing community@dogpatchlabs.com" verbatim at
  line 291. 6/6 photos HTTP 200. Area figures quoted as area, not headcount.
  Clean.
- `grand-canal-hotel.json`: all quotes verbatim after normalisation —
  "To enquire about your conference or event today, email Gillian at
  conferencing@grandcanalhotel.com" in `gch-grand-canal-suite.html` (mailto
  carries a ?subject param; link text is the bare address); "salesoffice@..."
  in `gch-contact.html` ("Corporate & group sales: salesoffice@grandcanalhotel.com |
  +353 1 646 1000", nbsp-split in raw); Canal Express/Waterbank alcohol quotes
  verbatim in `gch-faq.html`. 6/6 photos HTTP 200. Capacity table + HeadBox
  values verified. Clean.
- `the-lab-gallery-...json`: 3 quotes cited to `lab-terms-and-conditions.pdf`
  verified by pypdf text extraction (`lab-tc-extracted.txt`): "Commercial
  photography and all filming and documentaries are by permission only", "No
  eating/drinking in the workshop spaces. The Green Room (2nd Floor) is
  available for this purpose.", "All booking requests will be regarded as
  provisional and must be confirmed using the Online Booking System." — all
  present. The screen quote is verbatim operator IMG alt text in
  `lab-dcc-studios.html` and the record explicitly frames it as alt text
  (not a hire provision). Booking-flow quotes verbatim in
  `lab-arts-office-rehearsal-hire.html` lines 1052/1070 (nbsp/tag artifacts
  in raw form). Clean.

## Feasibility gate

No fix required a BLOCK: every defect was either verifiable against a live
source (fixed) or resolved as an audit false positive (documented above).

## Files in this folder (evidence)

Live re-fetches: `imma-north-range-LIVE-20261205.html`,
`dcc-business-events-LIVE-20261205.html`, `wood-quay-venue-LIVE-20261205.html`,
`tog-gallery-LIVE-20261205.html`, `tog-home-LIVE-20261205.html`,
`spaces-city-LIVE-20261205.html` (1168-byte JS shell — the Spaces city page is
client-rendered; content verified via the Run A captures instead),
`probe-404-body.html` (IMMA 404 page). Extraction: `lab-tc-extracted.txt`.
Checks/fixes: `audit.py`, `audit4.py`, `probe_urls.py`,
`probe_capture_urls.py`, `probe_cellars_locators.py`, `probe_fixes.py`,
`imma_fix.py`, `fix_wq_tog_spaces.py` (Wood Quay part), `fix3.py`,
`photo_live_check.txt`, `audit_url_list.tsv`.