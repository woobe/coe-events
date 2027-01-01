#!/usr/bin/env python3
"""Build R/photo-verdicts.part2.json incrementally from my vision verdicts.

Single writer for MY OWN part file only. Each run rewrites the whole file
containing ALL completed venues so far. Extend VENUE_VERDICTS as venues finish.
"""
import json, os, hashlib, datetime

BASE = os.path.dirname(os.path.abspath(__file__))
TODAY = '2026-12-07'
VERIFIER = 'jnr-design'
PREFLIGHT_NOTE = 'all captures strict-decoded (PIL 12.3.0) and sha256-verified against the liveness manifest (preflight 2026-12-07)'

man = json.load(open(os.path.join(BASE, 'captures', 'photos', 'liveness-manifest.json')))
REC = {r['idx']: r for r in man['records']}
rc = json.load(open(os.path.join(BASE, '_t09c_recheck.json')))
RECHECK = {r['idx']: r for r in rc['results']}
RECHECKED_AT = rc['rechecked_at']

# ---------------------------------------------------------------- verdicts --
# view_kind vocabulary: Munich precedent (exterior / interior / lobby / past_event)
V = {}

# ---- the-rookery (12) — source page: https://www.therookerybuilding.com/private-events
ROOK_RIGHTS = ("Operator-published image from The Rookery Building's own private-events page — "
               "https://www.therookerybuilding.com/private-events (Squarespace site 5b27c803f93fd453d058584f, "
               "images served via images.squarespace-cdn.com). The page credits on-site photography to "
               "Photoflood Studio, Artistrie Co., Ann & Kam Photography & Cinema; private events are managed "
               "by Jewell Events Catering. Used under the coe-events project ruling (#204, Joe): venue photos "
               "may be used without further rights review once they pass visual verification. Hotlinked from "
               "the source page; not copied into the repository; no separate licence claimed or fabricated.")

def rook(idx, view_kind, observed):
    V[idx] = {'view_kind': view_kind, 'observed': observed, 'rights': ROOK_RIGHTS}

rook(112, 'interior',
     "Genuine photograph of The Rookery's ceremony hall staged for a wedding (no event in progress): broad "
     "central staircase with pale stone steps and dark ornamental iron railings rising to a draped landing; "
     "coffered lattice ceiling in white grid with sage-green/gray-green rosette motifs, gold-and-cream foliate "
     "frieze, chandeliers with white globe shades; symmetrical rows of gold Chiavari chairs with white cushions "
     "flanking a central aisle; cream fabric drapes framing the view; tall glass vases with pink/white roses on "
     "acrylic pedestals; topiary balls in white urns; polished light terrazzo floor. No in-frame text, signage, "
     "logos or watermarks. Identity: published in The Rookery's own private-events gallery block "
     "(therookerybuilding.com/private-events, capture captures/discovery/rookery-private-events.html); "
     "architecture consistent with the venue's Light Court / Oriel staircase event spaces; the venue's own "
     "site bills The Rookery as 'Chicago's Most Beloved Icon' near this image.")
rook(113, 'interior',
     "Genuine photograph, staged ceremony detail (no event in progress): tall brass/gold turned-column pedestal "
     "on a mirrored-panel plinth holding a large white-hydrangea/blush-rose arrangement with trailing greenery, "
     "in front of rows of gold Chiavari chairs facing forward against a floor-to-ceiling cream draped backdrop; "
     "ornate gold-patterned band at the top edge of frame. Shallow depth of field, bright diffused light. No "
     "in-frame text, signage, logos or watermarks. Identity: published in The Rookery's own private-events "
     "gallery block; chair/drapery/gold-finish palette consistent with the venue's Light Court ceremony "
     "setups shown in the same gallery.")
rook(114, 'past_event',
     "Genuine photograph of The Rookery's Light Court during a wedding ceremony in progress: vast glazed "
     "skylight canopy on a white-painted iron grid with circular rosette medallions at intersections; rows of "
     "rectangular lantern fixtures on chains; marble mezzanine balcony with balustrades; wide central "
     "staircase to a landing with glazed wooden double doors; gold Chiavari chair rows either side of an aisle; "
     "bride in white gown with trailing veil and groom walking away from camera down the aisle, guests seated "
     "and standing, some applauding; tall gold pedestal florals and conical topiaries. Patterned tile border "
     "band in foreground. No legible in-frame text or watermarks. Identity: the glass-canopied light court "
     "matches The Rookery Building's landmark Light Court (FLW-renovated, per the venue's own private-events "
     "page); published in the venue's own gallery.")
rook(115, 'past_event',
     "Genuine photograph of The Rookery's grand staircase hall during a wedding processional: wide pale stone "
     "central staircase with dark scrollwork balustrades to a landing with glazed wooden doors; decorative "
     "tile frieze (sunburst/rosette medallions in rust-orange on cream) above pale walls; two large white urns "
     "with spiral topiary on pedestals; gold Chiavari chair rows; candle lanterns on lower steps and votives "
     "along the floor; bride in white lace gown and groom in blue suit walking the aisle arm-in-arm, guests "
     "standing and applauding. Signage note: lettering reading 'usbank' appears on the glazed transom above "
     "the doors at the stair top and on wall panels — U.S. Bank is a confirmed tenant of 209 South LaSalle "
     "(CoStar: 'U.S. Bank Signs 47K-SF Deal at Rookery'; Powers & Sons portfolio: 'U.S. BANK | The Rookery "
     "Reno'), i.e. tenant signage inside the historic office building's lobby, not a stock watermark or a "
     "different venue. Published in The Rookery's own private-events gallery; architecture consistent with "
     "the same hall staged empty in idx 112.")
rook(116, 'past_event',
     "Genuine photograph of a wedding portrait session on The Rookery's carved grand staircase: multi-story "
     "light court with glazed skylight on metal grid; dark-stained ornate woodwork — carved panels and "
     "pierced tracery screens with flame/foliate motifs along upper walls; heavily carved wooden balustrade "
     "with turned spindles following the curve of the stair; carved newel post topped with a sculpted mask "
     "figure; light treads, dark risers. Bride in white gown with long veil and groom in dark suit embracing "
     "on the staircase (foreheads near touching). No catering, no guests, no in-frame text or watermarks. "
     "Identity: published in The Rookery's own private-events gallery; the venue's own deck bills 'the Oriel "
     "staircase' as one of the most photographed staircases in the country and invites couples to use it as "
     "a backdrop; space consistent with the venue's Light Court.")
rook(117, 'past_event',
     "Genuine photograph of The Rookery's Light Court set for a wedding reception with the event in progress: "
     "multi-story atrium with grand open double staircase (dark metal balustrades, star-pattern railings) to "
     "a mezzanine; white marble columns with carved capitals; high decorated ceiling with patterned tilework, "
     "arched ribs and gilded bands; cream drapes along walls; globe pendants and tiered chandeliers; polished "
     "terrazzo floor. Two long banquet tables with white linens, place settings, glassware and tall white "
     "florals flanked by gold Chiavari chairs; blush sweetheart/head table against drapery; raised draped dais "
     "with long table; round pedestal tables with florals and topiaries; PA speaker on tripod; guests standing "
     "at the balcony railing; server beside a drinks table (bottles/glassware). No in-frame text or "
     "watermarks. Identity: published in The Rookery's own private-events gallery; light-court architecture "
     "matches idx 114/118 of this set.")
rook(118, 'interior',
     "Genuine photograph of The Rookery's Light Court staged for a formal reception, set and ready rather "
     "than filled (no seated guests): high domed ceiling of white-painted radial ribs with ornate terracotta/"
     "plaster geometric-foliate lattice tilework and rectangular skylight panels; dark lantern fixtures with "
     "white globes; pierced-metal mezzanine railings; cream floor-length drapes with warm uplighting on the "
     "far wall and balcony fronts; wide light-carpeted staircase (the Oriel staircase) to a brightly lit "
     "alcove flanked by white pedestal planters with topiary; long head table in white linen with floral "
     "centerpieces, hurricanes of tall candles and glassware; row of gold Chiavari chairs with white cushions "
     "(empty); patterned gold/tan carpet. A few silhouetted figures near the landing/balcony and one person "
     "at a side table, but no active service. No in-frame text or watermarks. Identity: published in The "
     "Rookery's own private-events gallery; Light Court architecture consistent with idx 114/117.")
rook(119, 'past_event',
     "Genuine photograph of a wedding portrait pair on The Rookery's double-helix spiral staircase inside the "
     "Light Court: curving staircase with white marble/stone treads descending in a vortex; dark cast "
     "iron/bronze balustrade with elaborate star/rosette panels and pierced floral motifs; large glazed "
     "skylight canopy with metal mullions through which the building's cream stone facade windows are "
     "visible; heavy dark ornamental ironwork and corbelling framing the upper edges. Groom in dark suit and "
     "bride in white gown with veil standing close together posed on the upper landing. No furniture, "
     "catering or guests; no in-frame text or watermarks. Identity: published in The Rookery's own "
     "private-events gallery; the Light Court spiral stair matches the venue's landmark interior.")
rook(120, 'past_event',
     "Genuine photograph of a posed wedding portrait in a white-marble hall inside The Rookery Building: "
     "tall smooth marble piers/pilasters, broad central arch on the upper wall, lower rounded arch flooding "
     "the rear with diffuse light; metal-and-glass balustrade across the background (mezzanine); highly "
     "polished white marble tile floor reflecting the figures; wall sconces of stacked amber glass discs; "
     "bronze/copper vertical door panels with call-button panels at the left and right edges (elevator "
     "bank). Bride in fitted white lace-sleeved gown with train and bouquet, groom in black tailcoat-style "
     "suit with bow tie and glasses, walking hand-in-hand toward camera. No furniture, catering or guests; "
     "no in-frame text, signage, logos or watermarks. Identity: published in The Rookery's own "
     "private-events gallery; marble/brass aesthetic consistent with the venue's FLW-renovated Light Court.")
rook(121, 'past_event',
     "Genuine photograph of a staged wedding portrait at the foot of The Rookery's grand staircase: "
     "multi-level atrium with wide straight white-marble staircase to an upper landing; cream/gold walls, "
     "gilded columns and pilasters, arched openings and balustrades; dark wrought-iron railing; polished "
     "terrazzo floor; two large classical urns with clipped spherical topiary on pedestals flanking the "
     "stair base; central floral installation — two curved arching columns of white/cream/dusty-blue roses "
     "and greenery forming an open gateway with spilled greenery. Bride alone in off-shoulder white gown "
     "with long train, holding a white/blue bouquet, centered under the arch, smiling at camera. Signage "
     "note: repeated 'bank' wordmark panels (gold lettering on dark grounds) on the upper level and an "
     "'OPTIC/OPTICAL' storefront sign at right-mid — consistent with U.S. Bank (confirmed 209 S LaSalle "
     "tenant) and the venue's own amenities page listing on-site retail including Dean Optical; tenant "
     "signage inside the historic building, not a watermark. No photographer marks. Identity: published in "
     "The Rookery's own private-events gallery; same hall as idx 112/115.")
rook(122, 'past_event',
     "Genuine photograph of a wedding reception portrait at a head/sweetheart table inside The Rookery "
     "Building: long perspective corridor/hall lined with tall polished marble columns with decorative "
     "capitals and warm wall sconces; high ceiling with recessed/pendant lighting; far wall of tall "
     "doors/windows admitting daylight; decorative geometric tile floor (octagonal/circular motif in tan, "
     "brown, cream). Couple posed seated behind the table: bearded groom in white shirt, dark vest, cream "
     "bow tie leaning to kiss the bride's cheek; bride in white lace gown with sheer sleeves holding a "
     "white cloth. Table set with white linen, woven chargers, plates, cream napkins, gold flatware, "
     "stemmed glassware, greenery accents, pale teal menu/place cards (text too small to read). No "
     "watermarks or overlaid graphics. Identity: published in The Rookery's own private-events gallery; "
     "marble-column interior consistent with the venue's Light Court area.")
rook(123, 'past_event',
     "Genuine photograph of a bridal portrait in The Rookery's Light Court: white/cream veined marble wall "
     "surfaces; large central segmental arched window with gold/brass frame; white beamed/coffered ceiling "
     "at the top edge; gold/brass foliate frieze bands at upper wall and mid-height above a marble "
     "wainscot; brass/gold balustrade with slender posts across the foreground; polished light marble floor "
     "with subtle reflections. Bride seen from the back centered at the railing facing the window, fitted "
     "white open-back gown with slight train, updo, holding a white/cream bouquet with a long pale blue-gray "
     "ribbon. No furniture, guests, catering or active event setup; no in-frame text, signage or "
     "watermarks. Identity: published in The Rookery's own private-events gallery; marble + gold-framed "
     "arch matches the venue's FLW-renovated Light Court (Carrara marble and gold per the venue's "
     "descriptions).")

ROOKERY_IDX = [112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123]

# ---- uic-meetings-and-conferences (12) — source page: https://meetings.uic.edu/
UIC_RIGHTS = ("Operator-published image from UIC Meetings & Conferences' own site — https://meetings.uic.edu/ "
              "(University of Illinois Chicago's official meetings/venue-hire site; images served from "
              "meetings.uic.edu wp-content uploads). Source page capture: "
              "captures/discovery/uic-meetings-conferences.html — the image appears in the site's "
              "'Meeting Room Images' slideshow / facility listings with the room label given in the slide "
              "caption. Used under the coe-events project ruling (#204, Joe): venue photos may be used "
              "without further rights review once they pass visual verification. Hotlinked from the source "
              "page; not copied into the repository; no separate licence claimed or fabricated.")

UIC_RIGHTS_BANNER = ("Operator-published image from UIC Meetings & Conferences' own site — https://meetings.uic.edu/ "
                     "(University of Illinois Chicago's official meetings/venue-hire site; image served from "
                     "meetings.uic.edu wp-content uploads). Source page capture: "
                     "captures/discovery/uic-meetings-conferences.html — this image is the site's home-page "
                     "banner (also declared as the page's og:image). Used under the coe-events project ruling "
                     "(#204, Joe): venue photos may be used without further rights review once they pass "
                     "visual verification. Hotlinked from the source page; not copied into the repository; "
                     "no separate licence claimed or fabricated.")

def uic(idx, view_kind, observed, rights=UIC_RIGHTS):
    V[idx] = {'view_kind': view_kind, 'observed': observed, 'rights': rights}

uic(132, 'interior',
    "Genuine photograph of a large empty meeting/conference room in classroom/U-shape configuration: cream "
    "laminate-top rectangular folding tables joined into a U with the open end toward camera; black stacking "
    "chairs with metal frames around the outer perimeter and along the window side; blue-gray geometric "
    "carpet; right wall almost fully glazed with tall mullioned windows, translucent roller shades partly "
    "drawn, daylight and faint skyline outside; left wall wood paneling with doors and a dark gray operable "
    "acoustic partition panel; drop-tile ceiling with recessed fluorescents and a ceiling-mounted projector "
    "near upper center; small lectern/stand at far left. No people; no in-frame text, signage, logos or "
    "watermarks. Identity: the site's own slideshow labels this asset 'SCE Room 603' (Student Center East) "
    "in the 'Meeting Room Images' carousel on meetings.uic.edu; published on the venue's own site.")
uic(133, 'interior',
    "Genuine photograph of a small empty meeting room: large polished wooden conference table with prominent "
    "grain and rounded ends center-frame; ~8 light gray/off-white upholstered chairs around it; exposed "
    "reddish-brown brick on back and right walls; vertical medium-brown wood paneling on the left wall with "
    "a small wooden side table; dark wood cornice; white ceiling with recessed circular downlights; tan "
    "carpet; single white-framed black-and-white artwork centered on the back brick wall; no windows in "
    "frame. No people; no in-frame text, signage, logos or watermarks. Identity: the site's own slideshow "
    "labels this asset 'SCW Room 204' (Student Center West) on meetings.uic.edu; published on the venue's "
    "own site.")
uic(134, 'interior',
    "Genuine photograph of an empty meeting room: exposed brick walls in mixed red/brown tones with a brick "
    "corner column; speckled brown/tan carpet; white tile ceiling with recessed fixture; large conference "
    "table formed by joining light-wood laminate tables in an L/offset configuration on metal legs; ~8 blue "
    "upholstered conference chairs with chrome tubular frames; two white-framed posters on the brick walls "
    "(left one's text too low-resolution to read; right one greenish image, no legible text); vertical "
    "conduit on the right wall; baseboard heater low on the right wall; no windows. No people; no watermarks "
    "or overlaid graphics. Identity: the site's own slideshow labels this asset 'SCW Room 216' (Student "
    "Center West) on meetings.uic.edu; published on the venue's own site.")
uic(135, 'interior',
    "Genuine photograph, people-centric home-banner composition (1440x420): four people seated closely "
    "around a table in an indoor meeting/collaboration space, engaged in casual discussion — woman in white "
    "cardigan holding a lidded cup with two beverage cans (green, blue) on the table before her; man in "
    "light-blue shirt smiling, hand at chin; woman with curly auburn hair, black top and teal scarf, "
    "holding a clear cup; blonde woman in black top at the right edge, mid-speech, gesturing with raised "
    "arm. Background: gray upholstered sofa/chair back; large wall mural with monarch-butterfly-wing "
    "pattern (orange/black/white); wood paneling and a wooden door with lever handle. No legible text, "
    "signage, logos or watermarks. The room is only partially visible (people are the subject). Identity: "
    "published by the venue on its own site as the meetings.uic.edu home-page banner and declared og:image; "
    "depicts a UIC meeting/collaboration space (monarch mural motif echoes the venue's Monarch room naming "
    "but location in-frame is not confirmable).", rights=UIC_RIGHTS_BANNER)
uic(136, 'interior',
    "Genuine photograph of a large empty multipurpose meeting/banquet room in wide panoramic perspective: "
    "numerous round tables with cream/white tops surrounded by stacking chairs (black plastic-back and "
    "blue/gray upholstered mix) on gray carpet; tall vertical windows between exposed brick piers on the "
    "left wall with bare tree branches and daylight outside; dark grid drop-tile ceiling with recessed "
    "fluorescent panels and a ceiling-mounted projector near center; bright red accent wall at the far end "
    "with a large white pull-down projection screen and a lectern/podium to its left; right wall white with "
    "a long gallery-style row of many small framed portraits/images (plaque text not legible). No people; "
    "no legible in-frame text or watermarks. Identity: the site's own slideshow labels this asset "
    "'SCE Cardinal Room' (Student Center East) on meetings.uic.edu; published on the venue's own site.")
uic(137, 'interior',
    "Genuine photograph of a large empty multipurpose room in conference/lecture configuration, viewed from "
    "the rear: rows of black plastic-and-metal stacking chairs with cutout handles in neat rows and aisles "
    "facing forward; light polished tile/marble floor; low stage at the front with a dark gray/black fabric "
    "backdrop spanning most of the width, steps with metal handrail at stage left, and two lecterns/podiums "
    "on the stage; beige/tan acoustic panel walls; round wall clock on the left wall; doorways left and "
    "right; coffered grid ceiling with recessed square light coves, pendant/lantern fixtures, and a "
    "ceiling-mounted projector near center. Signage: a red circular logo centered on the stage backdrop "
    "contains white text reading exactly 'UIC' — in-frame university branding corroborating identity. No "
    "people; no other legible text or watermarks. Identity: the site's own slideshow labels this asset "
    "'SCE Illinois Room' (Student Center East) on meetings.uic.edu; published on the venue's own site.")
uic(138, 'interior',
    "Genuine photograph of an empty boardroom-style meeting room: large rectangular conference table with "
    "dark wood-grain top on dark gray carpet tile, surrounded by rolling office chairs (black frames, gray "
    "upholstery, five-star casters); left wall white/cream with a band of beige acoustic panels, "
    "wall-mounted flat-screen TV, black garment rack with empty hangers, and the edge of a wooden podium in "
    "the near-left foreground; right wall exposed red-brown brick with three tall narrow vertical windows "
    "admitting daylight, a red sofa seating area and a wooden lectern near the corner; dark wood coffered "
    "ceiling with recessed linear LED strips and spotlights; central dark-gray carpet transitioning to "
    "lighter tan wood-look floor at the right edge. Signage in frame: a blue lectern/podium at right bears "
    "white text 'UIC' with smaller text 'UNIVERSITY OF ILLINOIS CHICAGO' beneath, and a large framed wall "
    "graphic depicting an orange basketball hangs at the far right — in-frame university branding "
    "corroborating identity. No people; no watermarks. Identity: the site's own slideshow labels this asset "
    "'SCE Monarch Room' (Student Center East) on meetings.uic.edu; published on the venue's own site.")
uic(139, 'interior',
    "Genuine photograph of a large empty conference/lecture hall viewed from the rear: numerous black "
    "stacking chairs with chrome legs in neat rows forming left and right blocks separated by a central "
    "wood-floored aisle, facing forward; single wooden podium/lectern at front center; two large white "
    "projection screens at the front flanking a central red accent wall; tall windows along both side walls "
    "with floor-to-ceiling beige/tan vertical drapes; drop-tile ceiling with parallel recessed linear "
    "fluorescents and a red-painted sprinkler pipe with red sprinkler head and white sensor; light brown "
    "wood laminate/parquet floor; front feature wall bright red with adjacent white sections carrying a "
    "horizontal blue stripe/band. Signage: a circular white logo on the red front wall contains red text "
    "reading exactly 'UIC' — in-frame university branding corroborating identity. No people; no other "
    "legible text or watermarks. Identity: the site's own slideshow labels this asset 'Room 301' on "
    "meetings.uic.edu; published on the venue's own site.")
uic(140, 'interior',
    "Genuine photograph of a large empty multipurpose room in theater/lecture configuration, viewed down a "
    "central aisle: rows of black armless chairs with thin chrome/metal legs in two blocks facing the "
    "front; blank white projection screen centered on a wood-paneled feature wall with dark drapes on "
    "either side; wall-mounted display/monitor on the right wood-paneled wall; small red cart/bin at front "
    "left; exposed red-brick pillars at the left edge and right side; cream/beige left wall; distinctive "
    "curved ribbed white ceiling with horizontal slats/baffles and recessed downlights curving down toward "
    "the front; herringbone-pattern wood/wood-look parquet floor in the aisle and under the seating. No "
    "people; no in-frame text, signage, logos or watermarks (screen blank). Identity: the site's own "
    "slideshow labels this asset 'SCW Thompson Room' (Student Center West) on meetings.uic.edu; published "
    "on the venue's own site.")
uic(141, 'interior',
    "Genuine photograph of an empty meeting room in U-shape (hollow-square) configuration: white-topped "
    "rectangular folding tables joined into three sides of a U with dark blue/black upholstered chairs "
    "(some with light wooden back frames) around the outer perimeter facing inward; additional row of blue "
    "chairs against a table along the far wall; small separate table with a few chairs near the right "
    "partition; small red object on a stand at back right. Suspended acoustic drop-tile ceiling with "
    "rectangular recessed fluorescent panels, a ceiling-mounted projector and small white pendant "
    "fixtures; plain off-white/cream walls; right-hand wall with light wood paneling and white operable "
    "(accordion-style) acoustic partition panels; dark gray carpet tile with lighter gray geometric "
    "pattern; no windows. No people; no legible in-frame text, signage, logos or watermarks. Identity: the "
    "site's own slideshow labels this asset 'SSB Conference Room A' (Student Services Building) on "
    "meetings.uic.edu; published on the venue's own site.")
uic(142, 'interior',
    "Genuine photograph of an empty conference room in classroom/lecture layout: rows of blue upholstered "
    "chairs with metal legs in two blocks with a central aisle, facing the front wall; suspended acoustic "
    "drop-tile ceiling with rectangular fluorescent panels, recessed downlights, circular sprinkler heads "
    "and a ceiling-mounted data projector near center; light cream/beige walls; left wall of large "
    "vertical panels with visible seams consistent with operable acoustic partition walls; far wall with a "
    "band of white panels (whiteboard/projection surface) and a wooden lectern/podium toward the right; "
    "dark gray patterned commercial carpet; no windows; a thin black border frames the photograph. No "
    "people; no in-frame text, signage, logos or watermarks. Identity: the site's own slideshow labels this "
    "asset 'SSB Conference Room B' (Student Services Building) on meetings.uic.edu; published on the venue's "
    "own site.")
uic(143, 'exterior',
    "Genuine photograph of a modern multi-story institutional building exterior, daytime, viewed from a "
    "paved plaza at an angle: facade of red-brick piers/columns with large bands of dark reflective glass "
    "across two stories; flat roofline with metal railing/parapet at upper right; glass-fronted entrance "
    "with dark flat canopy at left-center; light concrete walkway sweeping across the foreground bordered "
    "by green lawn strips, ornamental grasses and shrubs; bicycles (including red-framed ones) parked in a "
    "rack among the plantings at left; mature leafy green trees at right; white vehicle partially visible "
    "in the distance; bright blue sky with thin clouds. Signage: a tall dark lamp post in the foreground "
    "bears a vertical blue banner with a white circle and the letters 'UIC' — in-frame university branding; "
    "additional teal/blue vertical banners hang on the building (text not legible); faint lettering above "
    "the entrance too blurry to read. Edge columns checked programmatically: no solid pillarbox bars in the "
    "file (scene content at the edges). No people; no watermarks. Identity: the meetings.uic.edu facility "
    "card labels this tile 'Student Center West, 828 S. Wolcott Ave'; the UIC banner corroborates the "
    "building; published on the venue's own site.")

UIC_IDX = [132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143]

ALOFT_IDX = [6, 7, 8, 9, 10, 11]

# browser-UA re-check results for cache.marriott.com (default curl UA gets 403 — UA hotlink protection)
_mbr = json.load(open(os.path.join(BASE, '_t09c_recheck_marriott_ua.json')))
MB = {r['idx']: r for r in _mbr['results']}
MB_AT = _mbr['rechecked_at_browser_ua']

# ---- aloft-chicago-downtown-river-north (6) — sources: hotel's own Marriott events page + The Vendry space listing
ALOFT_RIGHTS_MARRIOTT = ("Operator-published image from Aloft Chicago Downtown River North's own Marriott "
                         "events page — https://www.marriott.com/en-us/hotels/chicc-aloft-chicago-downtown-"
                         "river-north/events/ (Marriott property code CHICC; image served from cache.marriott.com "
                         "marriott-renditions/CHICC). Source page capture: "
                         "captures/venues/aloft-chicago-downtown-river-north/aloft-marriott-events.html — the "
                         "asset is referenced on that page. Used under the coe-events project ruling (#204, "
                         "Joe): venue photos may be used without further rights review once they pass visual "
                         "verification. Hotlinked from the source page; not copied into the repository; no "
                         "separate licence claimed or fabricated.")

ALOFT_RIGHTS_VENDRY = ("Hotel-space image published on The Vendry's listing page for this hotel's Dearborn "
                       "Room — https://thevendry.com/venue/163387/aloft-chicago-downtown-river-north-chicago-"
                       "il/space/28910 (source page capture: captures/discovery/aloft-dearborn-room.html; "
                       "image served from uploads.thevendry.co and declared as that page's og:image). The "
                       "asset is the same 'chicc-meeting-space-2297' photograph family the hotel serves from "
                       "its own Marriott DAM (cache.marriott.com CHICC — see idx 11 of this batch), i.e. the "
                       "property's own room photography republished on the marketplace listing. Used under "
                       "the coe-events project ruling (#204, Joe): venue photos may be used without further "
                       "rights review once they pass visual verification. Hotlinked from the source page; not "
                       "copied into the repository; no separate licence claimed or fabricated.")

def aloft(idx, view_kind, observed, rights, vstatus=None):
    entry = {'view_kind': view_kind, 'observed': observed, 'rights': rights}
    if vstatus:
        entry['vstatus'] = vstatus
    V[idx] = entry

_UA_NOTE = ("Note: cache.marriott.com returns 403 to non-browser clients (default curl user-agent) — "
            "UA-based hotlink protection. Browser-UA and img-style requests (Chrome UA, Accept: image/*, "
            "marriott.com referer) both return 200 with byte-identical payloads matching the manifest, so "
            "the URL is reachable in the context where the renderer actually draws it (<img> in a browser).")

aloft(6, 'interior',
     "Genuine photograph of a small-to-medium hotel meeting/conference room (the property's 'Dearborn Room' "
     "space per the Vendry listing) in classroom configuration, empty: rows of dark-wood rectangular tables "
     "facing the front wall, each paired with light beige/taupe upholstered banquet chairs with curved "
     "cut-out backs; small white notepads/papers on the tabletops; left wall covered by a grid of ~4 rows of "
     "small uniformly framed black-and-white art prints above a wood chair-rail with adjustable spotlights; "
     "drop-tile ceiling with recessed downlights, HVAC vents, two large rectangular fabric pendants and "
     "perimeter cove lighting; front wall with two arched accent-lit recessed panels, wall-mounted flat-screen "
     "TV, and a low wood credenza with small potted plants; floor-to-ceiling pleated gray-brown drapes right "
     "side; dark low-pattern commercial carpet; no windows visible (openings drapery-covered). No people; no "
     "in-frame text, signage, logos or watermarks. Identity: og:image of The Vendry page 'Dearborn Room at "
     "Aloft Chicago Downtown River North'; asset family 'chicc-meeting-space-2297' matches the hotel's own "
     "Marriott DAM image at idx 11; gallery-wall/pendant aesthetic consistent with idx 7-10 of the hotel's "
     "events-page set.", ALOFT_RIGHTS_VENDRY)
aloft(7, 'interior',
     "Genuine photograph of a hotel event/function room styled for a gathering (full-room interior shot, not "
     "a decor close-up): foreground long live-edge wooden high-top communal table on dark metal trestle legs "
     "with backless square stools (dark tufted leather-look seats, wood frames); rustic centerpiece — twisted "
     "driftwood/branch sculpture in a low wooden tray with greenery, orange/amber flowers and a wagon-wheel "
     "element, lit votive candles; second matching table with its own rustic centerpiece (dried florals, "
     "wagon wheel) at left; rear wall dominated by a gallery grid of many small uniformly framed "
     "black-and-white prints; tray/coffered ceiling with recessed downlights and large square fabric "
     "pendants; right-side lounge vignette — sofa/banquette with patterned pillows, armchair, round cocktail "
     "table with flowers, tall white calla-lily arrangement; neutral patterned carpet; doorway at left wall. "
     "No people; no in-frame text, signage, logos or watermarks. Identity: referenced on the hotel's own "
     "Marriott events page (CHICC DAM asset 'chicc-event-decor-2295-sq'); same room/galleria aesthetic as "
     "idx 8-10.", ALOFT_RIGHTS_MARRIOTT, vstatus=_UA_NOTE)
aloft(8, 'interior',
     "Genuine photograph, wide landscape view of the same hotel event/function room as idx 7 (asset "
     "'chicc-event-decor-2295-hor-wide'): long light-wood communal table on dark metal trestle legs with "
     "black tufted backless stools; second matching table behind; rustic centerpieces — weathered wooden "
     "crate with greenery/flowers flanked by decorative spoked wagon wheels, lit candles in glass hurricane "
     "holders; back wall gallery grid (~5 rows) of small framed black-and-white prints (track/footprint "
     "silhouettes); tray/coffered ceiling with recessed downlights and rectangular fabric pendants; warm "
     "beige/cream walls with darker wainscoting; sofa with throw pillows and wooden console at right rear; "
     "dark gray/brown patterned carpet; doorway and framed picture on the left wall with track lighting. "
     "Edge columns checked programmatically: no pillarbox bars in the file. No people; no in-frame text, "
     "signage, logos or watermarks. Identity: referenced on the hotel's own Marriott events page.",
     ALOFT_RIGHTS_MARRIOTT, vstatus=_UA_NOTE)
aloft(9, 'interior',
     "Genuine photograph, panoramic wide interior view of the same hotel event/lounge space as idx 7-8 "
     "(asset 'chicc-event-decor-2295-hor-pano'): long light-wood communal table on dark metal legs with "
     "black tufted leather/upsrholstered backless stools; rustic centerpiece — large gnarled driftwood "
     "branch sculpture in a low wooden tray with succulents, air plants and orange/cream flowers, flanked by "
     "two amber mercury-glass votive holders; second matching table with dried-floral/wagon-wheel "
     "centerpiece; back wall grid (~5 rows) of uniformly framed black-and-white photographic prints under "
     "track/spot lights; right lounge vignette — sofa with patterned pillows, armchair, round side table "
     "with florals, tall potted leafy plant, wooden console with candles/bottles; left doorway opening, "
     "framed wall panel, wall sconces; patterned commercial carpet; warm beige/taupe walls with darker "
     "wainscoting. Edge rows checked programmatically: no letterbox bars in the file. No people; no in-frame "
     "text, signage, logos or watermarks. Identity: referenced on the hotel's own Marriott events page.",
     ALOFT_RIGHTS_MARRIOTT, vstatus=_UA_NOTE)
aloft(10, 'interior',
     "Genuine photograph, wide interior view of the same hotel event/lounge space as idx 7-9 (asset "
     "'chicc-event-decor-2295-hor-feat'): long light-wood communal/high table on dark metal legs with black "
     "leather tufted buttoned stools/ottomans; second long wooden table behind with matching stools, "
     "floor-length patterned tablecloth at one end and a microphone on a stand near it; rustic centerpieces "
     "on wooden trays — gnarled driftwood/branch sculpture, flowers/greenery, spoked wagon/ship wheel on the "
     "rear table, lit votive candles in glass hurricane holders; back wall gallery grid of small uniformly "
     "framed black-and-white photographs; right lounge group — sofa/banquette with patterned pillows, "
     "upholstered armchairs, round cocktail table with flower vase, tall potted plant with single "
     "yellow/white bloom, wooden console/credenza with candles; cream/beige walls with wood wainscoting and "
     "trim; coffered ceiling with recessed/track spotlights; framed picture, open doorway and closed door "
     "on the left wall; patterned gray-brown carpet. Edge rows/columns checked programmatically: no "
     "letterbox or pillarbox bars in the file. No people; no in-frame text, signage, logos or watermarks. "
     "Identity: referenced on the hotel's own Marriott events page.",
     ALOFT_RIGHTS_MARRIOTT, vstatus=_UA_NOTE)
aloft(11, 'interior',
     "Genuine photograph of an empty hotel meeting/breakout room in classroom configuration, wide angle "
     "(asset 'chicc-meeting-space-2297-hor-wide' — same asset family as the Vendry 'Dearborn Room' "
     "og:image at idx 6): rows of dark-wood rectangular banquet tables facing the front wall, paired with "
     "light beige/taupe upholstered chairs with curved cut-out back handles; small white notepads on the "
     "tabletops; left wall gallery grid (~4 rows) of framed black-and-white prints depicting vintage "
     "communication/technology devices (telephones, radios, cameras) each under an individual picture "
     "light; front wall centered between two panels of floor-to-ceiling grayish-brown drapes: wood "
     "credenza with small potted plant and wall-mounted flat-screen TV above it, track lighting on the wall; "
     "right margin: plain wood-paneled wall/column edge; warm cove lighting around a recessed ceiling, two "
     "large illuminated rectangular fabric pendants, recessed downlights; commercial drop-ceiling grid with "
     "HVAC diffusers; dark patterned commercial carpet tile; no exterior windows visible (drapery-covered). "
     "Edge columns checked programmatically: no pillarbox bars in the file. No people; no legible in-frame "
     "text, signage, logos or watermarks. Identity: referenced on the hotel's own Marriott events page; "
     "room matches the idx 6 Vendry 'Dearborn Room' listing image.",
     ALOFT_RIGHTS_MARRIOTT, vstatus=_UA_NOTE)

VENUE_VERDICTS = {
    'the-rookery': {
        'preflight': PREFLIGHT_NOTE + '; source page capture: captures/discovery/rookery-private-events.html '
                     '(canonical https://www.therookerybuilding.com/private-events) — all 12 image assets '
                     'present in the page private-events gallery block; venue identity corroborated by the '
                     "venue's own site (209 S LaSalle, Light Court + Oriel staircase events, Jewell Events "
                     'Catering management, U.S. Bank / Dean Optical tenants)',
        'idx_list': ROOKERY_IDX,
    },
    'uic-meetings-and-conferences': {
        'preflight': PREFLIGHT_NOTE + '; source page capture: captures/discovery/uic-meetings-conferences.html '
                     '(canonical https://meetings.uic.edu/) — all 12 assets present on the page; room labels '
                     'taken from the site\'s own "Meeting Room Images" slideshow captions (SCE Room 603, SCE '
                     'Cardinal/Illinois/Monarch Rooms, Room 301, SCW Rooms 204/216, SCW Thompson, SSB '
                     'Conference Rooms A/B) and the Student Center West facility card; MC_HomeBanner is the '
                     'site home-page banner / og:image',
        'idx_list': UIC_IDX,
    },
    'aloft-chicago-downtown-river-north': {
        'preflight': PREFLIGHT_NOTE + '; source pages: captures/venues/aloft-chicago-downtown-river-north/'
                     'aloft-marriott-events.html (canonical https://www.marriott.com/en-us/hotels/'
                     'chicc-aloft-chicago-downtown-river-north/events/ — all five CHICC assets referenced '
                     'there) and captures/discovery/aloft-dearborn-room.html (canonical '
                     'https://thevendry.com/venue/163387/aloft-chicago-downtown-river-north-chicago-il/'
                     'space/28910 — idx 6 is that page\'s og:image); cache.marriott.com URLs re-checked '
                     'with a browser user-agent at verdict time because the CDN returns 403 to '
                     'non-browser clients (UA hotlink protection) — see per-record verified_status',
        'idx_list': ALOFT_IDX,
    },
}

# ------------------------------------------------------------------ build ----
def build():
    out = {}
    for slug, meta in VENUE_VERDICTS.items():
        allowed, excluded = [], []
        for idx in meta['idx_list']:
            r = REC[idx]
            assert r['venue_slug'] == slug, f'idx {idx} venue mismatch'
            v = V[idx]
            rk = RECHECK[idx]
            re_at = RECHECKED_AT
            # cache.marriott.com (idx 7-11): default curl UA gets 403 (UA hotlink protection);
            # use the browser-UA re-check (200, byte-identical to manifest) as the verdict-time status.
            if idx in MB and isinstance(MB[idx].get('http_status'), int) and 200 <= MB[idx]['http_status'] < 300:
                rk = MB[idx]
                re_at = MB_AT
            status = rk.get('http_status')
            ok2xx = isinstance(status, int) and 200 <= status < 300
            vstatus = (f"ok — HTTP {status} at verdict time (re-checked {re_at}, "
                       f"{rk.get('redirects', 0)} redirect(s) followed)")
            if v.get('vstatus'):
                vstatus += ' ' + v['vstatus']
            base = {
                'idx': idx,
                'venue_slug': slug,
                'url': r['url'],
                'checked_on': TODAY,
                'rechecked_at': re_at,
                'url_effective': rk.get('url_effective', r['url']),
                'http_status_at_verdict': status,
                'bytes': r['bytes'],
                'content_type': r['content_type'],
                'local_path': r['local_path'],
                'sha256': r['sha256'],
                'integrity': 'strict PIL decode OK + sha256 matches manifest (preflight 2026-12-07)',
            }
            if ok2xx:
                allowed.append({**base,
                    'verified': True,
                    'verified_status': vstatus,
                    'rights': v['rights'],
                    'licence': v['rights'],
                    'source': 'operator',
                    'view_kind': v['view_kind'],
                    'observed': v['observed'],
                })
            else:
                excluded.append({**base,
                    'reason': 'url_unreachable_at_verdict',
                    'detail': f'HTTP {status} at verdict re-check ({re_at}); not 2xx — withheld per #211.',
                    'observed': v['observed'],
                })
        out[slug] = {
            'candidates': len(meta['idx_list']),
            'allowed_count': len(allowed),
            'excluded_count': len(excluded),
            'verified_on': TODAY,
            'verifier_profile': VERIFIER,
            'preflight': meta['preflight'],
            'allowed': allowed,
            'excluded': excluded,
        }
    path = os.path.join(BASE, 'photo-verdicts.part2.json')
    tmp = path + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    os.replace(tmp, path)
    print('WROTE', path)
    for slug, v in out.items():
        print(f"  {slug}: candidates={v['candidates']} allowed={v['allowed_count']} excluded={v['excluded_count']}")
    return out

if __name__ == '__main__':
    build()
