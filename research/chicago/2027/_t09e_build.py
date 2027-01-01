#!/usr/bin/env python3
"""T09e: build research/chicago/2027/photo-verdicts.part4.json from vision verdicts + manifest + rechecks.

All verdicts below come from THIS run's vision pass (2026-12-07, jnr-design).
Schema follows photo-verdicts.part3.json (impact-house et al.).
"""
import json

TODAY = "2026-12-07"
PROFILE = "jnr-design"

man = json.load(open("captures/photos/liveness-manifest.json"))
recs = man if isinstance(man, list) else man.get("records", man.get("photos", []))
MAN = {r["idx"]: r for r in recs}
RECHECK = {r["idx"]: r for r in json.load(open("_t09e_recheck_25.json"))}
PRE = {r["idx"]: r for r in json.load(open("_t09e_preflight.json"))}

VENUE_ORDER = ["wndr-museum", "mhub", "pianoforte-chicago",
               "worklife-meetings-at-the-mart", "chicago-cultural-center"]

BATCH_IDX = {
    "wndr-museum": [144, 145, 146, 147, 148, 149, 150, 151, 152, 153],
    "mhub": [85, 86, 87, 88, 89, 90, 91, 92],
    "pianoforte-chicago": [93, 94, 95, 96, 97, 98, 99, 100],
    "worklife-meetings-at-the-mart": [154, 155, 156],
    "chicago-cultural-center": [25, 26],
}

# ---------------------------------------------------------------- rights per venue
R_CULTURE = ("Venue's own listing photo from the Chicago Cultural Center's Vendry listing — "
             "https://thevendry.com/venue/41213/chicago-cultural-center-chicago-il (capture: "
             "captures/discovery/cultural-center-vendry.html; the page's own alt 'Preston Bradley Hall'; "
             "image served via Vendry's S3 bucket uploads.thevendry.co; filename "
             "'026_20140429_BRADLEY_HALL.jpg'). Used under the coe-events project ruling (#204, Joe): "
             "venue photos may be used without further rights review once they pass visual verification. "
             "Hotlinked from the source page; not copied into the repository; no separate licence claimed "
             "or fabricated.")
R_MHUB = ("Venue's own photo from mHUB's 'Host an Event' page — https://mhub.org/host-an-event "
          "(capture: captures/discovery/mhub-host-an-event.html; '12-Host an Event' section; image served "
          "from mhub.org hubfs). Used under the coe-events project ruling (#204, Joe): venue photos may be "
          "used without further rights review once they pass visual verification. Hotlinked from the source "
          "page; not copied into the repository; no separate licence claimed or fabricated.")
R_PIANO = ("Venue's own photo from PianoForte Chicago's event-rental page — "
           "https://pianofortechicago.com/event-rental (capture: "
           "captures/venues/pianoforte-chicago/pianoforte-event-rental.html; the venue's "
           "'Hall-Rental-Gallery' image set; served from pianofortechicago.com wp-content). Used under the "
           "coe-events project ruling (#204, Joe): venue photos may be used without further rights review "
           "once they pass visual verification. Hotlinked from the source page; not copied into the "
           "repository; no separate licence claimed or fabricated.")
R_WNDR = ("Venue's own listing photo from WNDR Museum's Choose Chicago listing — "
          "https://www.choosechicago.com/listing/wndr-museum-3/ (capture: "
          "captures/discovery/wndr-choosechicago.html; the page's spotlight hero and gallery images, served "
          "via assets.simpleviewinc.com CRM assets). Used under the coe-events project ruling (#204, Joe): "
          "venue photos may be used without further rights review once they pass visual verification. "
          "Hotlinked from the source page; not copied into the repository; no separate licence claimed or "
          "fabricated.")
RIGHTS = {"chicago-cultural-center": R_CULTURE, "mhub": R_MHUB,
          "pianoforte-chicago": R_PIANO, "wndr-museum": R_WNDR}

# ---------------------------------------------------------------- verdicts (THIS run's vision pass)
V = {}

# ---- chicago-cultural-center
V[25] = dict(verdict="allowed", view_kind="interior",
    observed=("Genuine photograph of Preston Bradley Hall, the grand rotunda of the Chicago Cultural "
              "Center: vast circular stained-glass dome of pale green-and-amber panes with a green "
              "floral/starburst medallion at its apex, ringed by a cornice of warm recessed downlights; "
              "elaborate green-and-gold ornamental plasterwork ceiling with scrollwork, floral motifs and "
              "corner paterae; coffered green panels with decorative faux-lettering upper-left; white "
              "marble/plaster walls articulated by pilasters and arched openings (three smaller arches "
              "left-centre, two larger dark-framed arched windows right); long-rod tiered pendant "
              "chandelier hanging from the dome centre; muted green-tan patterned event carpet, hall shown "
              "empty of furniture; rope-and-stanchion barrier cordoning an opening at left beyond which a "
              "curved metallic/glass element and staircase are partly visible; wall bracket sconces. "
              "Wide-angle barrel distortion and saturated HDR-style processing; no people, no legible "
              "signage, no watermark. Identity: the venue's own Vendry listing (thevendry.com/venue/41213/"
              "chicago-cultural-center-chicago-il) — page alt 'Preston Bradley Hall', filename "
              "'026_20140429_BRADLEY_HALL.jpg'; the depicted space matches Preston Bradley Hall's known "
              "stained-glass-domed rotunda. NOTE: idx 26 is a byte-identical duplicate of this record "
              "(same sha256 15de571f27be77750ae19aa21c7642876383e4b0ed5b4b85ab383293513a916f, same "
              "2109571 bytes) under a second S3 upload key — keep only one of the pair at merge."))
V[26] = dict(verdict="allowed", view_kind="interior",
    observed=("Byte-identical duplicate of idx 25 (same sha256 15de571f27be77750ae19aa21c7642876383e4b0"
              "ed5b4b85ab383293513a916f, same 2109571 bytes, same 3000x2001 JPEG) under a second Vendry S3 "
              "upload key (1663664731443_ vs 1663662672394_). Verified independently in this run: same "
              "Preston Bradley Hall rotunda — stained-glass radial dome with central green medallion, "
              "green-and-gold ornamental ceiling, white arched colonnade, tiered chandelier, empty patterned "
              "carpet, wide-angle HDR processing; no people/watermark. Identity rests on the venue's own "
              "Vendry listing (alt 'Preston Bradley Hall'; filename '026_20140429_BRADLEY_HALL.jpg'). "
              "Manager note: keep only one of idx 25/26 at merge."))

# ---- worklife-meetings-at-the-mart
V[154] = dict(verdict="excluded", reason="url_unreachable_at_verdict",
    detail=("The venue's own room asset 'The Founders Room' (filename credits Gensler/Gillian Fry and "
            "THE MART; THE MART Transformation series) — the only image in the candidate set that purports "
            "to show a WorkLife Meetings conference room. Unreachable at extraction (manifest status null, "
            "HTTP 404 after 3 attempts, 0 bytes, no local capture) AND re-checked HTTP 404 at verdict time "
            "(2026-12-07T05:09:10+00:00, 0 redirects, text/html 146-byte error body). No image content to "
            "verify; nothing to allow. Disposition: excluded per the url_unreachable_at_verdict class."),
    observed=("NO LOCAL CAPTURE — the download failed at extraction (HTTP 404 after 3 attempts) and the URL "
              "still returns 404 at verdict time. No visual content available for a vision pass."))
V[155] = dict(verdict="excluded", reason="wrong_room",
    detail=("Depicts Marshall's Landing — the venue's EXCLUSIVE CATERING PARTNER, not a WorkLife Meetings "
            "space. The venue's own page (worklifemeetingsatthemart.com; capture "
            "captures/discovery/worklife-meetings-mart.html) presents it as a partnership ('Exclusive "
            "catering partnership with Marshall's Landing'), and Marshall's Landing is a separate lounge/"
            "dining venue located atop the Grand Stair on the 2nd floor of the Merchandise Mart "
            "(222 Merchandise Mart Plz) with its own venue listing on themart.com. The image is hosted on "
            "themart.com wp-content (not in the saved Wix snapshot — dynamic load). WorkLife Meetings is a "
            "conference centre of five meeting rooms within THE MART; this is a partner's hospitality "
            "lounge, not one of its rooms. Genuine photo, right building, wrong operator/space."),
    observed=("Genuine photograph of an upscale interior hospitality lounge/café: continuous curved "
              "banquette in rust/terracotta channel-tufted upholstery along a floor-to-ceiling glazed wall; "
              "small round tables with light tops and dark pedestal bases; mustard-yellow upholstered "
              "armchairs; black dome pendant lights low over the tables plus brass cylindrical pendants; "
              "slim vertical tube sconces on pale textured columns; hanging green moss panel; potted plants "
              "on window ledges; dense urban skyline of high-rise towers and an elevated roadway through "
              "the windows (city-centre/financial-district setting). Letterboxed (black bars top/bottom — "
              "cropped from a wider format). No people, no signage, no logos, no watermark; clear, "
              "well-exposed, slightly wide-angle."))
V[156] = dict(verdict="excluded", reason="wrong_room",
    detail=("Depicts THE MART's two-story PUBLIC FOOD HALL — a shared building amenity (themart.com/"
            "amenities: 'THE MART's two-story food hall offers a variety of dining options'; themart.com "
            "lists retail & food-hall public hours), not a WorkLife Meetings conference room. The URL "
            "string does not appear in the saved page snapshot (Wix dynamic loading); the image is hosted "
            "on themart.com wp-content and the extractor labelled it building-amenity. The venue's page "
            "text contains no food-hall reference. Genuine photo of the wrong (public, shared) space for a "
            "conference-centre listing."),
    observed=("Genuine photograph of a large open-plan communal dining/café hall with industrial-modern "
              "aesthetic: exposed black-painted ceiling with beams/trusses/ductwork; grid of raw cylindrical "
              "exposed concrete columns; long communal tables with light-wood tops and white edges with "
              "black upholstered chairs; rectangular wooden planter boxes with green plants as table "
              "dividers; service counter/bar with tall stools at right; partial upper/mezzanine level with "
              "reflective metallic paneling in the background; numerous spherical polished metallic "
              "(chrome/gold-toned) pendant lights at staggered heights. Many people present, business-"
              "casual, seated working on laptops; one staff member in a high-visibility vest; small yellow "
              "table card (text illegible). Black pillarbox bars left/right (framed screenshot/press "
              "image); moderate resolution, slightly soft; no watermark, no legible branding."))

# ---- mhub
V[85] = dict(verdict="allowed", view_kind="past_event",
    observed=("Genuine interior event photograph of a panel discussion at mHUB: raised black-skirted stage "
              "with five seated panelists in light-coloured upholstered chairs (two men and three women in "
              "business attire, several holding microphones; lectern edge visible far left); full-height "
              "step-and-repeat backdrop in dark blue-grey repeating the 'MHUB' wordmark in white capitals "
              "alternating with mHUB's white angular bird/origami-style logo; audience backs of heads and "
              "shoulders in the foreground, several wearing lanyards/badges; light checkered stage-front "
              "floor; stage-focused lighting with darker audience area. No watermark; good professional "
              "event-photography quality. Identity: mHUB's own branding in-frame on the backdrop + the "
              "venue's own 'Host an Event' page ('Main Space Gallery' folder; filename 'Seated panelists "
              "on mHUB event stage-edit.jpg')."))
V[86] = dict(verdict="allowed", view_kind="interior",
    observed=("Genuine interior venue photograph of a lounge/common-area room: central blue modular "
              "L-shaped sectional sofa; round white-topped coffee table on a metal swivel base; geometric "
              "triangle-pattern area rug (grey/black/beige); exposed concrete ceiling with HVAC ductwork, "
              "track lighting and a large glowing oval pendant fixture; exposed tan brick lower walls; tall "
              "banks of black-framed multi-pane windows wrapping two sides (overcast day, autumn trees, "
              "neighbouring buildings, street/parking outside); row of black counter stools along a "
              "window-side ledge left; lighter wood/white stools right; tan upholstered chair foreground; "
              "wall-mounted flat-screen TV on the right. No people, no readable text, no watermark; clear "
              "wide-angle marketing photography. Identity: the venue's own page; filename 'mHUB-2nd-Floor-"
              "conference-room-space-with-blue-couch.png' — the blue couch in frame matches the filename."))
V[87] = dict(verdict="allowed", view_kind="interior",
    observed=("Genuine interior venue photograph of an empty classroom/training room in classroom-style "
              "configuration: multiple rows of narrow light-wood-laminate tables with metal legs facing the "
              "front wall; white perforated-plastic shell chairs on metal frames; deep saturated blue front "
              "and side accent walls; two large white projection screens mounted on the blue walls with "
              "wall-mounted AV devices beneath; dark lectern/podium centred between the screens bearing a "
              "small orange-and-white emblem (not legible as text); two low white storage cabinets; ceiling "
              "of white acoustic panels with long recessed linear LED strips plus dark exposed sections; "
              "rough concrete column at the right edge; dark carpet with grey/black angular geometric "
              "pattern. No people, no readable text, no watermark; sharp, evenly lit. Identity: the venue's "
              "own page; filename 'mHUB-first-floor-classroom.png' matches the content."))
V[88] = dict(verdict="allowed", view_kind="interior",
    observed=("Genuine interior venue photograph of a large conference room in an industrial-loft "
              "conversion: tall wall of floor-to-ceiling windows with black metal mullions (blue sky, "
              "mid-rise brick/glass city skyline outside); exposed red-brick half-wall beneath the windows "
              "with several printed photographs/posters laid along the ledge (no legible text); long "
              "rectangular conference table with light-wood top and black metal legs surrounded by "
              "six-to-seven light-grey/white upholstered swivel armchairs on castor bases; small dark "
              "object and small blue square item on the tabletop; glass-partitioned secondary meeting "
              "room at right with desks, monitors, black task chairs and a circular wood acoustic panel; "
              "white storage cabinet against the glass wall; exposed metal ventilation duct on the "
              "ceiling; dark carpet with grey chevron/triangle geometric pattern. Black letterbox bars "
              "left/right; sharp but slightly soft, smartphone-level exposure with strong daylight. No "
              "people, no signage, no watermark. Identity: the venue's own page; filename "
              "'conference-room-large.jpg' matches the content."))
V[89] = dict(verdict="excluded", reason="view_kind_mismatch",
    detail=("UI design asset, not a venue photo: an underlying mHUB event photograph (two seated speakers "
            "with microphones before the 'MHUB' step-and-repeat backdrop, blurred audience head in "
            "foreground) is cropped into a CIRCLE with a thin teal ring border and a small solid teal "
            "chevron accent — the masking/framing identify it as a button/carousel-thumbnail graphic from "
            "the venue's own host-an-event page, not a standalone photograph of the venue. The underlying "
            "photo's content is genuine mHUB event material, but the circular mask/ring/arrow make it "
            "unusable as a venue photo record."),
    observed=("Photograph inside a circular design frame: two men seated in conversation (panel/interview/"
              "fireside-chat setting); man left in light grey/taupe suit jacket over checkered shirt "
              "holding a handheld microphone with cube mic flag; man right in dark suit, white open-collar "
              "shirt, light pocket square, microphone in one hand and tablet/notebook in the other; "
              "muted blue-grey step-and-repeat backdrop repeating the 'MHUB' wordmark and geometric "
              "star/asterisk logo; out-of-focus grey-haired audience head lower-centre. Circular crop with "
              "teal ring border and teal arrow accent at lower-left. Good professional event photography; "
              "no watermark."))
V[90] = dict(verdict="allowed", view_kind="past_event",
    observed=("Genuine interior event photograph of an industrial loft/warehouse hall staged for a "
              "speaking event: raised platform centre against a dark pleated curtain; circular spotlight/"
              "gobo pool on the curtain framing a white square banner carrying the 'FOURTH REVOLUTION' "
              "wordmark arranged in an arc around a central angular emblem with a small URL along the "
              "bottom edge; clear acrylic lectern with gooseneck microphone at left bearing a sponsor "
              "plate (wordmark not fully legible); tall multi-paned industrial windows flanking the stage "
              "(blue dusk sky, low-rise building silhouettes outside); exposed columns and overhead beams "
              "washed with warm amber uplighting; dark reflective floor; deep blue/orange colour-graded "
              "low-light mood with some grain. No people; no watermark. Identity: hosted on mHUB's own "
              "'Host an Event' page (Web_Pages/12-Host%20an%20Event/4REV2023_SSVC8095_EDITED.jpg) — an "
              "event held at the venue, presented by the venue (the page's purpose is to showcase events "
              "hosted at mHUB; cf. idx 85/91); the room's architecture (exposed structure, industrial "
              "multi-paned windows, converted-building character) is consistent with mHUB's verified "
              "spaces (idx 86/88/91); the Fourth Revolution branding is host-event content, not venue "
              "identity."))
V[91] = dict(verdict="allowed", view_kind="past_event",
    observed=("Genuine interior event photograph of a workshop/training session: long light-wood-topped "
              "tables in U/parallel configuration with white stacking chairs; roughly fifteen to twenty "
              "adults seated (laptops, notebooks, binders, coffee cups; one attendee in black hoodie with "
              "headphones); man in dark business suit standing at a small light-wood lectern addressing "
              "the group; projection slide on the right dark-teal accent wall reading 'RISE University "
              "Zone Workshop' with a date line (appears to read April 11, 2024) and a circular 'C' logo "
              "with text reading 'Cleveland ... Zone Foundation' (partially legible); suspended acoustic-"
              "tile ceiling with recessed linear LEDs, circular speakers, HVAC diffuser, red fire-alarm "
              "device; round exposed concrete column mid-room left; grey-and-black geometric carpet "
              "tiles; large interior glass window at left revealing an adjacent room with a teal wall "
              "bearing a leaf-like emblem and the letters 'MHU' (partial mHUB branding). Casual "
              "smartphone-style photo, well-lit, no watermark. Identity: the venue's own host-an-event "
              "page (20231114_130227.jpg); partial mHUB wall branding in-frame; room features (concrete "
              "column, geometric carpet) match verified mHUB rooms idx 87/88; the RISE University Zone "
              "Workshop content is a hosted event."))
V[92] = dict(verdict="excluded", reason="view_kind_mismatch",
    detail=("Screenshot of a digital street-map application (Google-Maps-style: grey road casings, cream "
            "building footprints, teal/orange/grey location pins, blue transit 'M' icon, vertical +/− zoom "
            "control) — a rendered top-down map view, not a camera photograph of any physical space. The "
            "filename ('mHUB-Chicago-event-venue-1623-W-Fulton-St.png') shows it is the venue's location "
            "map graphic; it carries no architectural/venue content and cannot serve as a venue photo."),
    observed=("Digital map screenshot of the West Loop / Near West Side Chicago grid: horizontal streets "
              "W Fulton St, W Walnut St, W Lake St; vertical N Wood St, N Hermitage Ave, N Ashland Ave, N "
              "Ogden Ave, N Ada St; pale beige building blocks; green shaded park/plaza lower-centre-right; "
              "dozens of POI pins with readable labels including a teal 'mHUB' pin near centre, ProGear "
              "Rental, Aztec Plastic Company, Taproom, Tri State Metal Company, Panavision Chicago, Cobra "
              "Lounge, Small Cheval, Blue Plate, Great Central Brewing Company, Upshot, Venue West, The "
              "Mine Chicago; blue square transit 'M' icon near Ashland; +/− zoom control at far right. "
              "Moderate-to-low resolution, slightly soft, some labels cut off."))

# ---- pianoforte-chicago
V[93] = dict(verdict="excluded", reason="wrong_room",
    detail=("Provenance: the image sits in the 'room-cards-carousel-venuepage-recommended-rooms' carousel "
            "(card-8) on PianoForte Chicago's Tagvenue page; the card links to "
            "tagvenue.com/us/venues/chicago/51788/creator-space and the page's own JSON-LD room entry "
            "reads room_id 86033 'Creator Space Events' @ venue 'Creator Space'. Recommended rooms are "
            "OTHER venues, not PianoForte (PianoForte's own Tagvenue venue id is 48860). The depicted room "
            "is Creator Space's event studio, not any PianoForte space."),
    observed=("Genuine photograph of a multipurpose event/presentation studio in modern industrial-loft "
              "aesthetic, taken from the rear toward a stage: exposed raw-concrete ceiling with beams, "
              "ductwork, conduit, suspended linear/track lighting and a truss with two black hanging "
              "fixtures; light wood-look plank floor; central raised black stage platform against a deep "
              "teal/blue back wall washed with cyan-teal LED strip lighting along its top edge; three "
              "wooden stools on the stage flanked by two tall potted plants in white planters and two "
              "vertical tube lights; dark grey fabric curtain partition right with a purple/magenta-lit "
              "wall beyond and a wooden door with glass lite under a green illuminated EXIT sign; "
              "interior window wall with white frames at left looking into a warmly lit adjacent room; "
              "grey sectional lounge bench left; rows of black metal folding chairs facing the stage. "
              "'tagvenue' watermark (icon + word) bottom-right. No people."))
V[94] = dict(verdict="excluded", reason="wrong_room",
    detail=("Provenance: carousel card-13 on PianoForte Chicago's Tagvenue page; the card links to "
            "tagvenue.com/us/venues/chicago/33681/two-thirty and the page's JSON-LD room entry reads "
            "room_id 108268 'The Gallery Workspace' @ venue 'Two Th…' (two-thirty). Not a PianoForte "
            "space; the depicted room belongs to another venue's listing."),
    observed=("Genuine photograph of an industrial-chic event/gallery space in warm low-light ambience: "
              "high ceiling with exposed ductwork and pipes; white plastered walls; dark polished "
              "concrete floor reflecting warm light; large load-bearing classical column with capital at "
              "left beside a glass partition, metallic-door elevator, orange-painted wall section, red "
              "fire-alarm box and hanging pendant light; long communal table draped in light grey/white "
              "tablecloth topped with a row of small glowing lamps/candles on stands, with a line of "
              "backless industrial stools (square seats with cut-out holes); DJ booth at right midground "
              "clad in diagonally crisscrossed wooden boards, flanked by two black speakers, against "
              "draped golden-mustard curtains lit warm orange, with a high window/opening above; small "
              "white bench/table against the right wall; faint line-drawing/timeline graphic on the right "
              "wall. One person clearly visible — a bearded man in dark clothing behind the DJ "
              "equipment. 'tagvenue' watermark bottom-right; no other legible text."))
V[95] = dict(verdict="excluded", reason="wrong_room",
    detail=("Provenance: carousel card-15 on PianoForte Chicago's Tagvenue page; the card links to "
            "tagvenue.com/us/venues/merrillville/58697/realspace and the page's JSON-LD room entry reads "
            "room_id 98513 'Event Space' @ venue 'realSPACE' (Merrillville — outside Chicago). Not a "
            "PianoForte space."),
    observed=("Genuine photograph of a bright, large open-plan room in industrial-chic/loft aesthetic "
              "(coworking lounge / communal dining / event common room): fully exposed dark charcoal "
              "metal-deck ceiling with open-web joists, beams, conduit and duct, from which long linear "
              "LED pendants hang; white walls; right side dominated by floor-to-ceiling glazing with "
              "black mullioned frames broken by red-brick pilasters (outdoor parking lot, landscaping, "
              "trees, low building, clear sky beyond); polished light-grey concrete floor; small red "
              "illuminated EXIT sign near the windows; gold-framed mirror between two window bays; "
              "caramel/tan leather sofa with white lumbar pillow and light-wood coffee table with "
              "geometric parquet-inlay top on a blue patterned rug foreground-right; white upholstered "
              "tubular-frame armchair lower-left; rows of communal tables (wood tops, black metal legs) "
              "with tan-upholstered wood-frame chairs; high counter table with tall bar stools along the "
              "left wall; row of framed artworks/posters on the left white wall; black-shaded floor lamp; "
              "potted plants. 'tagvenue' watermark bottom-right; no people."))
V[96] = dict(verdict="allowed", view_kind="interior",
    observed=("Genuine photograph of a small recital/performance hall: rows of modern stacking/side "
              "chairs with thin metal legs and two-tone molded seats (dark brown/black shells with lighter "
              "grey-tan seats) in two blocks separated by a central aisle, facing a low raised stage at "
              "the far end; on the stage a black grand piano with its lid propped open, a dark leather "
              "sofa, a small table with a flower arrangement, a music stand, and a red patterned rug; "
              "black spotlights/par cans on trusses mounted high on both side walls; exposed red-brick "
              "side walls; warm wood-paneled acoustic baffles on the ceiling and upper walls; exposed "
              "industrial ceiling with a prominent white round/spiral HVAC duct running down the centre; "
              "recessed downlights; two white ceiling fans; light wood flooring in the seating area; white "
              "double door on the right brick wall with a small illuminated green EXIT sign above. No "
              "people, no watermark; sharp, warm-toned, professional listing photograph. Identity: the "
              "venue's own website (pianofortechicago.com/event-rental — canonical confirmed; the image "
              "is present in the saved capture 'Hall-Rental-Gallery-3.jpg'); the grand piano on stage "
              "matches the venue's name/brand (PianoForte Chicago)."))
V[97] = dict(verdict="allowed", view_kind="interior",
    observed=("Genuine photograph of a recital/rehearsal hall (same hall family as idx 96): black grand "
              "piano with lid considerations aside, sits on a low raised wood platform at front-left; "
              "what appears to be an upright piano/keyboard and a dark sofa against the back-left wall; "
              "rows of stacking chairs with metal legs in two tones (cream/white foreground, dark "
              "brown/black middle-right) facing the piano/stage; white door centred on the rear wall with "
              "a small illuminated sign above; exposed industrial ceiling with HVAC ductwork, large "
              "circular ceiling air diffuser, metal beams and black track-mounted spotlights; warm "
              "wood-paneled acoustic canopies/baffles suspended over the seating and stage with recessed "
              "downlights; red-brick accent wall along the right side; light wood/laminate flooring; "
              "small red fire-alarm device on the brick wall. No people, no legible text, no watermark; "
              "sharp, evenly lit, professional listing photograph. Identity: the venue's own website "
              "('Hall-Rental-Gallery-4.jpg' on pianofortechicago.com/event-rental, saved capture); "
              "consistent with the idx 96 hall and the PianoForte brand."))
V[98] = dict(verdict="allowed", view_kind="interior",
    observed=("Genuine photograph of the venue's interior circulation corridor, shot from one end toward "
              "the far end where daylight spills through a glass door: cream/off-white left wall with a "
              "large rectangular cork bulletin board in a thin metallic frame (a few papers/posters "
              "pinned) and further down metal-trimmed doorways/openings with glass panels or framed "
              "displays; honey-coloured wood-paneled right wall with horizontal grain and recessed "
              "metal-trimmed doorways, wood continuing onto part of the ceiling; ceiling mix of finished "
              "wood paneling (right) and exposed industrial infrastructure (centre/left) including a "
              "prominent round silver/metallic HVAC duct running the length of the hall plus white "
              "pipes/conduits; small recessed downlights; light wood/laminate plank flooring laid "
              "lengthwise reflecting daylight; illuminated red EXIT sign hanging at the far end. No "
              "people, no watermark; good quality, slightly wide-angle. Identity: the venue's own "
              "website's Hall-Rental gallery ('Hall-Rental-Gallery-6.jpg' on pianofortechicago.com/"
              "event-rental, saved capture) — a circulation hallway within the venue, presented as part "
              "of the hall-rental offering."))
V[99] = dict(verdict="allowed", view_kind="interior",
    observed=("Genuine photograph of a compact modern kitchen/kitchenette: exposed industrial ceiling "
              "with a large white rectangular HVAC duct, metal vent box and black track-lighting rail "
              "with adjustable spotlights; dark matte grey textured back wall; smooth light-grey right "
              "wall; warm wood-veneer door frame and wood-paneled wall framing the view at left "
              "foreground; light wood-look laminate/vinyl plank floor; row of cream/beige upper cabinets "
              "with slim horizontal bar handles lit from below by warm under-cabinet strip lighting; pale "
              "grey-green countertop holding a white electric kettle and small items, stainless sink "
              "with chrome faucet; built-in stainless oven and stainless-fronted appliance (dishwasher) "
              "under the counter, white drawers, striped cream/tan towel on a handle; long glossy grey "
              "countertop (peninsula/bar) along the right wall with two dark-framed pictures, a clear "
              "glass jar and white outlet/switch plates leaning/ mounted; large white abstract "
              "teardrop/leaf-shaped decorative panel mounted on the dark grey back wall. No people, no "
              "legible text, no watermark; good sharp focus, warm balanced lighting. Identity: the "
              "venue's own website's Hall-Rental gallery ('Hall-Rental-Gallery-7.jpg' on "
              "pianofortechicago.com/event-rental, saved capture) — the venue's kitchen/support space "
              "within the rental offering."))
V[100] = dict(verdict="allowed", view_kind="interior",
    observed=("Genuine photograph of a modern lounge/break area within a commercial suite: exposed "
              "industrial ceiling with white-painted spiral/round HVAC ductwork, black pipes and "
              "conduits, track-mounted spotlights and a small orange/red valve; thick wood-veneer "
              "bulkhead/soffit across the upper room with recessed downlights; mezzanine/loft level with "
              "black metal railing and mounted AV/lighting gear partially visible top-left; light "
              "oak-look wood plank flooring through the main area with a grey carpet patch foreground-"
              "right; single black leather (or faux-leather) armchair with wooden frame against the "
              "right plain light-grey wall (three white outlet/face plates mounted); open alcove framed "
              "by the wood bulkhead containing a service counter — white cabinet doors, stainless-steel "
              "countertop, undercounter appliance (small fridge/beverage cooler) and two dark-framed "
              "boards on the grey wall (menu boards, text not decipherable); large white "
              "organic/curved sculptural panel on the alcove's left wall; doorway/hallway with glass "
              "partitions leading deeper into the suite where another room with a yellow chair is "
              "glimpsed. No people, no legible text, no logos, no watermark; professional real-estate/"
              "venue-listing style, bright and even. Identity: the venue's own website's Hall-Rental "
              "gallery ('Hall-Rental-Gallery-10.jpg' on pianofortechicago.com/event-rental, saved "
              "capture) — the venue's lounge/break space within the rental offering."))

# ---- wndr-museum
V[144] = dict(verdict="allowed", view_kind="past_event",
    observed=("Genuine interior event photograph of WNDR Museum's industrial-loft event space set up and "
              "occupied for a social reception/networking event: exposed red-brick walls left and along "
              "the back/right with a painted brick column far right; wall of tall multi-pane industrial "
              "windows at left with bright natural daylight; white-painted ceiling with exposed "
              "beams/joists and a large white cylindrical HVAC duct running lengthwise; multiple "
              "white dome/cone-shaped industrial pendant lights at varying heights; hardwood plank "
              "floor; high-top cocktail tables draped with white tablecloths paired with black chairs "
              "and metal-frame bar stools arranged along both sides of a central walkway; a moderate "
              "crowd of adults mingling and seated (man in light grey sweater foreground left, men in "
              "dark suit and blue blazer with a cup, woman in bright yellow blazer, seated guests with "
              "laptops/papers suggesting a working reception; person in orange/red outfit background). "
              "Large painted lettering 'WNDR' on the right brick wall (rest cut off by the frame edge) — "
              "the venue's own wall branding in-frame. No watermark; sharp, well-exposed wide-angle "
              "professional event documentation. Identity: the venue's own Choose Chicago listing hero "
              "(figure.prlx in .js-spotlight, alt 'WNDR Museum'; data-sv-recid 'WNDR Museum', listing "
              "wndr-museum-3) + in-frame 'WNDR' lettering."))
V[145] = dict(verdict="allowed", view_kind="interior",
    observed=("Genuine interior venue photograph of WNDR Museum's event/presentation hall staged for an "
              "audience: raw warehouse architecture — exposed ceiling full of metal HVAC ducts, pipes, "
              "conduits and structural beams; white-painted brick walls; dark polished concrete floor; "
              "several load-bearing columns, two thick white columns in the left/right foreground "
              "dramatically lit from below with purple/magenta uplights casting coloured floor "
              "reflections; pendant/industrial hanging lamps; multiple rows of white folding chairs in "
              "two blocks facing the back wall; small metal-framed podium/lectern at the front of the "
              "aisle; on the back brick wall a projected graphic: the 'WNDR MUSEUM' wordmark with a "
              "partly legible tagline (roughly 'A NEW KIND MUSEUM EXPERIENCE') and below it a projected "
              "list of percentages/features ('800% – Full Museum Experience', '500% – Private Event "
              "Space', '40% – Leased Square [Feet]', '80% – Center WNDR in The Midtown … [CEILING]' — "
              "last lines partially obscured). No people, no watermark; good usable quality with some "
              "low-light shadow noise. Identity: the venue's own listing gallery (alt 'WNDR Events') + "
              "in-frame projected 'WNDR MUSEUM' wordmark."))
V[146] = dict(verdict="allowed", view_kind="past_event",
    observed=("Genuine interior event photograph inside an immersive participatory art installation: "
              "wall completely covered with overlapping hand-drawn speech/thought bubbles in many "
              "colours (purple, green, blue, orange, yellow, pink, red), each outlined with dashed or "
              "scalloped borders and pinned at the corners with small red pushpin-like dots; handwritten "
              "confessional-style phrases inside, most legible '…would call an perfectionist' (large "
              "orange bubble top centre), 'Chronic people pleaser' (purple), 'Life cannot fall apart if "
              "it was never put together in the first place' (green), 'Do you have any children?', 'I'm "
              "not a profound philosopher and you…', 'Being selfish is not always a bad thing', 'I love "
              "children but not too much', 'God is good'; four adults clustered around a small round "
              "high-top cocktail table — smiling bearded man in grey shirt with backpack strap left, "
              "woman in rust/orange top seen from behind, bald bearded man in blue suit jacket gesturing "
              "while speaking, woman with reddish-blonde hair in grey blazer wearing a white name tag "
              "with her hand near a glass of amber liquid; thin black stand (microphone/display) near "
              "the man in blue; papers/cards on the table — a reception/networking event or talk held "
              "within the installation space. No logos, no watermarks; well-lit professional event-"
              "photo quality with shallow depth of field. Identity: the venue's own Choose Chicago "
              "listing gallery (alt 'Private Event 2'); a participatory immersive-art installation "
              "consistent with WNDR Museum's immersive-art concept (cf. idx 145's projected tagline 'A "
              "NEW KIND MUSEUM EXPERIENCE'); no in-frame WNDR wordmark — identity rests on the listing "
              "provenance plus installation consistency."))
V[147] = dict(verdict="allowed", view_kind="past_event",
    observed=("Genuine interior event photograph of a wine/cocktail reception in an industrial loft-"
              "style venue: white-tableclothed service table in the foreground stocked with beverage "
              "containers (white-wine bottle with green label, rosé bottle, gold-foil sparkling wine, "
              "green glass bottle, three darker red-wine bottles with plain white labels); clusters of "
              "empty stemmed wine glasses and a stack of clear tumblers in the immediate foreground; "
              "woman dressed in black (staff attire) behind the table reaching across the surface as if "
              "pouring; smiling guest in mustard-yellow blazer, white-framed glasses and short cropped "
              "hair facing her, rust/brown garment or bag over her arm; exposed white HVAC ductwork and "
              "pipes on the ceiling supported by white structural columns and an exposed brick pillar "
              "left; pendant lights; large interior windows washed with magenta/purple uplighting in the "
              "background; secondary table with an orange/yellow tulip floral centerpiece; several "
              "guests in dark clothing mingling near high-top cocktail tables; man in black cap walking "
              "along the left edge; white drape and purple-lit panel framing the right side. No legible "
              "signage, branding, logo or watermark; sharp professional event photography with shallow "
              "depth of field. Identity: the venue's own Choose Chicago listing gallery (alt 'Private "
              "Event 4'); architecture consistent with verified WNDR event spaces idx 144/145 (white "
              "columns, exposed ducts, brick pillar, magenta/purple uplighting)."))
V[148] = dict(verdict="excluded", reason="view_kind_mismatch",
    detail=("A Chicago city-landmark photograph used as a decorative parallax section banner on the "
            "listing page (figure.prlx in .js-baselight; uploads/2026/10/bean-night.webp) — Cloud Gate "
            "('The Bean') at Millennium Park at night. Not a photograph of the venue's space; no WNDR "
            "content. Excluded from venue photos (the page furniture around the listing, not venue "
            "imagery)."),
    observed=("Outdoor nighttime photograph of Millennium Park, Chicago: Cloud Gate — the mirror-polished "
              "stainless-steel Anish Kapoor sculpture ('The Bean') — dominant at left, its seamless "
              "reflective ellipsoid surface mirroring surrounding skyscrapers, warm street-level lights "
              "and the sky with distortion; one visitor in a bright orange/yellow jacket directly in "
              "front of the sculpture rendered with a starburst/lens-flare effect at their feet (long-"
              "exposure look); another dark-clothed figure near the sculpture's base left; right half of "
              "frame the Chicago downtown skyline at dusk/night with illuminated high-rises including a "
              "tower with a brightly lit crown (consistent with the Board of Trade building's lit "
              "pyramid); deep indigo-violet sky with scattered softly lit clouds (boosted in post-"
              "processing); wide paved plaza/walkway, row of trees, low barriers/stanchions, stone "
              "balustrade wall with small ground lights right. Wide landscape orientation, saturated "
              "slightly HDR-like treatment; no legible text; no watermark."))
V[149] = dict(verdict="excluded", reason="view_kind_mismatch",
    detail=("A promotional/newsletter graphic, not a venue photo: the page's CTA card (class 'img-cta', "
            "alt 'CTA Newsletter', col-12 col-sm-6 bg-light promo block) — a digital flyer/newsletter "
            "card for a Chicago events-listing service. No venue-space content. Excluded."),
    observed=("Low-resolution, slightly blurry screenshot (dark/black border framing) of a digital "
              "promotional layout in three stacked zones: header/masthead — photographic banner of a city "
              "street at dusk/night with a large modern building with a curved glowing blue-glass façade "
              "centred, flanked by older masonry buildings lit warm yellow, street with light trails "
              "below, overlaid white stylized logo reading roughly 'CHICAGO Social Go'; featured section "
              "'Things to Do in Chicago Now' — white panel with heading and two listed items each with a "
              "small thumbnail and bold blue headline plus body text (headlines partly garbled at this "
              "resolution, theatre-related content); 'UPCOMING EVENTS' table — grey-headed section with "
              "date ranges and event names (e.g. Chicago Restaurant Week, Chicago Theatre Week, Chicago "
              "Chinese New Year, 7/22–27 etc.). Poor quality for verification; small text only partially "
              "legible; an events/agenda listing graphic, not a depiction of any bookable room."))
V[150] = dict(verdict="excluded", reason="view_kind_mismatch",
    detail=("A designed magazine/e-news promotional cover graphic, not a venue photo: the page's "
            "second CTA card (class 'img-cta'; bg-accent promo block; filename 'chvg26-enews-cropped') — "
            "Chicago-magazine-style 'Best Big City' promotion. No venue-space content. Excluded."),
    observed=("Low-resolution vertically oriented promotional graphic laid out like a magazine cover or "
              "digital newsletter card: thin dark header band top with small white text (appears to read "
              "'2025 PHOTO GUIDE', partly illegible) left and a small white URL right; main title — the "
              "word 'CHICAGO' in large bold red capitals with white outline/drop shadow over a faded "
              "city-skyline-and-waterfront background photo; award/sub-headline block — white text '★ "
              "VOTED ★ BEST BIG CITY' flanked by red star bullets, red line '9 YEARS IN A ROW.' below, "
              "small red circular seal/badge with a number (appears '10th') left; central candid summer "
              "photograph of five young adults (mixed men and women) posing/jumping on a beach or pier "
              "in casual warm-weather clothing (t-shirts, shorts, black dress, red shorts), one holding "
              "a small U.S. flag, another a blue item, lake and hazy urban skyline (Chicago) behind; "
              "dark footer band — stacked white text 'NEVER DONE / NEVER BEFORE.' left, white stylized "
              "'chicago' publication wordmark right. Designed, text-heavy marketing asset; the beach "
              "photo is decorative editorial imagery, not documentation of any physical venue space."))
V[151] = dict(verdict="excluded", reason="view_kind_mismatch",
    detail=("An airline partner-logo graphic, not a venue photo: the listing page's partner row "
            "(col d-flex align-items-center, data-toggle='tooltip' title='American Airlines', link to "
            "aa.com/homePage.do). Corporate brand lockup with no venue or environmental content. "
            "Excluded."),
    observed=("Digital corporate logo/brand lockup of American Airlines on a white field: the words "
              "'American' (top line) and 'Airlines' (second line) in dark charcoal-grey slightly "
              "condensed sans-serif, left-aligned centre-left; horizontal colour bands behind/around the "
              "text — bright blue band top, medium-grey band through the middle behind 'American', red "
              "band across the lower portion behind 'Airlines' — with fine scan-line/striped texture "
              "(slight moiré/interlaced look); at right the modern American Airlines 'flight symbol' — "
              "abstract ribbon-like flag/wing shape in three segments (blue upper triangle, white middle "
              "band, red lower curved tail) suggesting motion. Red/white/blue palette. Low resolution, "
              "visibly compressed/pixelated with striping artifacts and soft edges — a small web "
              "graphic, not a photograph; no people, no interior/exterior space, no environmental "
              "detail."))
V[152] = dict(verdict="excluded", reason="view_kind_mismatch",
    detail=("A partner-logo slot on the listing page (partner row, data-toggle='tooltip' with the United "
            "Airlines group-travel link; filename 'united-airlines-750x159.png') whose captured content "
            "is a BLANK/PLACEHOLDER colour field — no brand mark, no text, no venue content whatsoever. "
            "Even if the intended asset were legible it would be an airline logo, not a venue photo; as "
            "captured it carries no substantive content. Excluded."),
    observed=("Rectangular digital graphic, wide aspect ratio: the central area filled with a single "
              "uniform saturated medium-blue (cobalt/royal blue) colour field, framed by solid black "
              "horizontal bars along the top and bottom edges (letterboxed). No gradients, textures, "
              "patterns, shadows or highlights anywhere; no objects, people, structures, scenery or any "
              "photographic detail; no text, typography, watermark, icon or logo of any kind. A flat, "
              "empty blue rectangle — technically clean (sharp edges, uniform colour) but carrying no "
              "substantive content; suitable only as a background/spacer/placeholder."))
V[153] = dict(verdict="excluded", reason="view_kind_mismatch",
    detail=("An airline partner-logo graphic, not a venue photo: the listing page's partner row "
            "(col d-flex align-items-center, data-toggle='tooltip' title='Southwest Airlines', link to "
            "southwest.com). Corporate wordmark with no venue or environmental content. Excluded."),
    observed=("Corporate wordmark/logo on a plain white (or transparent) background: the single word "
              "'Southwest' in heavy rounded bold sans-serif, medium-to-royal blue, letters tightly "
              "spaced with soft curved terminals (rounded bowl of the S, open o, curved e); a small "
              "registered-trademark symbol (®) in the same blue just after the final 't' at upper-right; "
              "to the right of the wordmark a small heart-shaped emblem divided into coloured segments "
              "by thin white lines — red left, blue lower-left/bottom, yellow/orange upper-right (the "
              "recognizable Southwest Airlines mark). No photographic elements, people, scenery, "
              "lighting or depth cues; flat solid colours; crisp clean edges — a digital vector-style "
              "graphic, not a camera capture."))

# ---------------------------------------------------------------- build
PREFLIGHT_TEXT = {
    "chicago-cultural-center": (
        "All 2 captures strict-decoded (PIL) and sha256+bytes verified against the liveness manifest "
        "(preflight 2026-12-07). Source-page provenance: captures/discovery/cultural-center-vendry.html "
        "(og:url https://thevendry.com/venue/41213/chicago-cultural-center-chicago-il) — the venue's own "
        "Vendry listing; both candidates are the same 'Bradley Hall' asset uploaded twice (distinct S3 "
        "keys 1663662672394_ / 1663664731443_, identical bytes 2109571 and sha256 15de571f...). Both URLs "
        "re-checked HTTP 200 at verdict time (2026-12-07T05:08:57/58+00:00, 0 redirects). MERGE NOTE: idx "
        "25/26 are byte-identical duplicates — keep only one at merge."),
    "worklife-meetings-at-the-mart": (
        "Preflight: idx 154 has NO local file (manifest status null — HTTP 404 after 3 attempts at "
        "extraction, 0 bytes); idx 155/156 strict-decoded and sha256+bytes verified (preflight 2026-12-07). "
        "Source-page provenance: captures/discovery/worklife-meetings-mart.html (og:url "
        "https://www.worklifemeetingsatthemart.com — the venue's own site); the image URLs do not appear "
        "as literals in the saved Wix snapshot (dynamic loading) — the images are hosted on themart.com "
        "wp-content; the page text confirms 'Exclusive catering partnership with Marshall's Landing'. "
        "idx 154 re-checked HTTP 404 at verdict time (2026-12-07T05:09:10+00:00, 0 redirects, "
        "text/html 146-byte error body); idx 155/156 re-checked HTTP 200 (2026-12-07T05:09:10+00:00, 0 "
        "redirects; served image/png to plain curl vs the manifest's webp capture — content negotiation)."),
    "mhub": (
        "All 8 captures strict-decoded (PIL) and sha256+bytes verified against the liveness manifest "
        "(preflight 2026-12-07). Source-page provenance: captures/discovery/mhub-host-an-event.html "
        "(og:url https://mhub.org/host-an-event — the venue's own site, '12-Host an Event' section). All "
        "8 URLs re-checked HTTP 200 at verdict time (2026-12-07T05:08:58–05:09:01+00:00, 0 redirects; "
        "several endpoints served image/jpeg or image/png to plain curl vs the manifest's webp capture — "
        "same asset via content negotiation)."),
    "pianoforte-chicago": (
        "All 8 captures strict-decoded (PIL) and sha256+bytes verified against the liveness manifest "
        "(preflight 2026-12-07). Source-page provenance: idx 93/94/95 sit in the 'room-cards-carousel-"
        "venuepage-recommended-rooms' carousel on PianoForte's Tagvenue page (captures/venues/pianoforte-"
        "chicago/pianoforte-tagvenue.html, og:url https://www.tagvenue.com/us/venues/chicago/48860/"
        "pianoforte-chicago) — carousel cards 8/13/15 link to OTHER venues (Creator Space 51788, "
        "two-thirty 33681, realSPACE 58697/Merrillville) and the page's JSON-LD room entries confirm "
        "room_ids 86033/108268/98513 belong to those venues, not PianoForte (own venue id 48860). idx "
        "96–100 are the venue's own 'Hall-Rental-Gallery' set from pianofortechicago.com/event-rental "
        "(capture: captures/venues/pianoforte-chicago/pianoforte-event-rental.html; all five filenames "
        "present in the saved capture). All 8 URLs re-checked HTTP 200 at verdict time (2026-12-07T05:09:"
        "01–05:09:09+00:00, 0 redirects; tagvenue resize endpoints served image/jpeg to plain curl vs "
        "the manifest's avif capture — content negotiation)."),
    "wndr-museum": (
        "All 10 captures strict-decoded (PIL) and sha256+bytes verified against the liveness manifest "
        "(preflight 2026-12-07). Source-page provenance: captures/discovery/wndr-choosechicago.html "
        "(og:url https://www.choosechicago.com/listing/wndr-museum-3/ — the venue's own Choose Chicago "
        "listing). idx 144 is the page's spotlight hero (alt 'WNDR Museum'); 145–147 are gallery images "
        "(alts 'WNDR Events', 'Private Event 2', 'Private Event 4'); idx 148 is a decorative parallax "
        "section banner ('js-baselight', Cloud Gate at night); idx 149/150 are newsletter/e-news CTA "
        "promo cards ('img-cta' class); idx 151–153 are airline partner logos in the page's partner row "
        "(tooltip titles American/United/Southwest Airlines with external airline links). All 10 URLs "
        "re-checked HTTP 200 at verdict time (2026-12-07T05:09:09–05:09:10+00:00, 0 redirects)."),
}

out = {}
for venue in VENUE_ORDER:
    allowed, excluded = [], []
    for idx in BATCH_IDX[venue]:
        m = MAN[idx]
        rc = RECHECK[idx]
        pre = PRE[idx]
        v = V[idx]
        base = {
            "idx": idx,
            "venue_slug": venue,
            "url": m["url"],
            "rechecked_at": rc["rechecked_at"],
            "http_status_at_verdict": rc["http_status"],
        }
        if v["verdict"] == "allowed":
            rights = RIGHTS[venue]
            neg = ""
            if rc.get("content_type") and m.get("content_type") and rc["content_type"] != m["content_type"]:
                neg = ("; endpoint served %s to plain curl (manifest capture is %s — same asset via "
                       "content negotiation)" % (rc["content_type"], m["content_type"]))
            allowed.append({
                **base,
                "checked_on": TODAY,
                "url_effective": rc.get("url_effective"),
                "bytes": m["bytes"],
                "content_type": m["content_type"],
                "local_path": m["local_path"],
                "sha256": m["sha256"],
                "integrity": ("strict PIL decode OK + sha256 matches manifest (preflight %s); "
                              "re-check served %s bytes (%s)" % (TODAY, rc.get("bytes_served"),
                                                                 rc.get("content_type"))),
                "verified": True,
                "verified_status": ("ok — HTTP %s at verdict time (re-checked %s, %s redirect(s) followed%s)"
                                    % (rc["http_status"], rc["rechecked_at"], rc.get("redirects", "0"), neg)),
                "rights": rights,
                "licence": rights,
                "source": "operator",
                "view_kind": v["view_kind"],
                "observed": v["observed"],
            })
        else:
            excluded.append({
                **base,
                "reason": v["reason"],
                "detail": v["detail"],
                "observed": v["observed"],
                "bytes": m["bytes"],
                "content_type": m["content_type"],
                "local_path": m["local_path"],
                "sha256": m["sha256"],
            })
    out[venue] = {
        "candidates": len(BATCH_IDX[venue]),
        "allowed_count": len(allowed),
        "excluded_count": len(excluded),
        "verified_on": TODAY,
        "verifier_profile": PROFILE,
        "preflight": PREFLIGHT_TEXT[venue],
        "allowed": allowed,
        "excluded": excluded,
    }

path = "photo-verdicts.part4.json"
with open(path, "w") as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
    f.write("\n")

# ---------------------------------------------------------------- self-check (#211 contract)
d = json.load(open(path))
total = sum(v["candidates"] for v in d.values())
al = sum(v["allowed_count"] for v in d.values())
ex = sum(v["excluded_count"] for v in d.values())
print("venues:", len(d), "| candidates:", total, "| allowed:", al, "| excluded:", ex)
errs = []
seen = set()
for venue, v in d.items():
    ids = [a["idx"] for a in v["allowed"]] + [e["idx"] for e in v["excluded"]]
    seen.update(ids)
    if len(ids) != v["candidates"] or v["allowed_count"] != len(v["allowed"]) \
       or v["excluded_count"] != len(v["excluded"]):
        errs.append("%s: count mismatch" % venue)
    for a in v["allowed"]:
        if not (a.get("verified") is True and isinstance(a.get("http_status_at_verdict"), int)
                and 200 <= a["http_status_at_verdict"] < 300 and a.get("rights") and a.get("licence")
                and str(a.get("url", "")).startswith(("http://", "https://"))
                and a.get("local_path") and a.get("sha256") and a.get("observed")
                and a.get("view_kind")):
            errs.append("allowed idx %s fails #211 field set" % a["idx"])
    for e in v["excluded"]:
        if not e.get("reason") or not e.get("detail") or not e.get("observed"):
            errs.append("excluded idx %s missing reason/detail/observed" % e["idx"])
expected = set()
for idxs in BATCH_IDX.values():
    expected.update(idxs)
if seen != expected:
    errs.append("idx set mismatch: missing %s extra %s" % (expected - seen, seen - expected))
print("SELFCHECK:", "PASS" if not errs else "FAIL")
for e in errs:
    print(" -", e)
for venue in VENUE_ORDER:
    v = d[venue]
    print("%-34s candidates=%d allowed=%d excluded=%d" %
          (venue, v["candidates"], v["allowed_count"], v["excluded_count"]))
