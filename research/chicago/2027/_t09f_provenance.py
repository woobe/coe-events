#!/usr/bin/env python3
"""T09f provenance: for each batch-5 candidate, locate its URL inside the
record_capture HTML and print canonical/og:url + surrounding context
(alt, captions, room-card markers). Critical for the TagVenue carousel
pitfall (Wheeler) and for canonical source URLs in rights strings.
Writes _t09f_provenance.json + prints a compact report."""
import json, os, re, html

BASE = os.path.dirname(os.path.abspath(__file__))
t9 = json.load(open(os.path.join(BASE, "_t09_candidates.json")))
BATCH5 = [
    "logan-center-for-the-arts", "hotel-505-river-north",
    "harold-washington-library-center", "chicago-architecture-center",
    "dusable-black-history-museum", "the-wheeler-mansion",
    "two-thirty", "iit-event-services",
    "platform-conference-center-320-s-canal",
]
mine = [c for c in t9 if c["venue_slug"] in BATCH5]
mine.sort(key=lambda c: (BATCH5.index(c["venue_slug"]), c["idx"]))

def norm(u):
    return html.unescape(u or "").split("?")[0].rstrip("/")

out = []
for c in mine:
    cap = os.path.join(BASE, c["record_capture"])
    entry = {"idx": c["idx"], "venue_slug": c["venue_slug"], "capture": c["record_capture"],
             "url": c["url"], "exists": os.path.exists(cap)}
    if not entry["exists"]:
        out.append(entry)
        print(f"idx={c['idx']} {c['venue_slug']}: CAPTURE MISSING {c['record_capture']}")
        continue
    doc = open(cap, encoding="utf-8", errors="replace").read()
    # canonical + og:url
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)', doc) or \
        re.search(r'<link[^>]+href=["\']([^"\']+)["\'][^>]+rel=["\']canonical["\']', doc)
    entry["canonical"] = m.group(1) if m else None
    m = re.search(r'<meta[^>]+property=["\']og:url["\'][^>]+content=["\']([^"\']+)', doc) or \
        re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:url["\']', doc)
    entry["og_url"] = m.group(1) if m else None
    m = re.search(r'<title[^>]*>(.*?)</title>', doc, re.S)
    entry["title"] = html.unescape(m.group(1)).strip()[:120] if m else None
    # find the image URL in the doc (exact or normalized)
    target = html.unescape(c["url"])
    frag = target.split("?")[0]
    pos = doc.find(target)
    if pos < 0:
        pos = doc.find(frag)
    if pos < 0:
        # try the asset-id fragment
        idm = re.search(r'/([^/?#]+?)(?:_large|\.jpeg|\.jpg|\.png|\.avif)?$', frag)
        entry["found"] = False
        out.append(entry)
        print(f"idx={c['idx']} {c['venue_slug']}: URL NOT FOUND in capture ({c['url'][:90]})")
        continue
    entry["found"] = True
    # context window around the occurrence
    start = max(0, pos - 1200)
    end = min(len(doc), pos + 1200)
    ctx = doc[start:end]
    # strip scripts/styles noise a bit
    ctx = re.sub(r'<script.*?</script>', '', ctx, flags=re.S)
    # extract alt attributes near the img tag
    alts = re.findall(r'alt=["\']([^"\']{0,200})["\']', ctx)
    entry["alts_nearby"] = alts[:6]
    # look for carousel markers in the wider doc
    entry["carousel_room_card"] = bool(re.search(r'room-cards-carousel[^"\']*recommended-rooms', doc))
    # JSON-LD room entries mentioning this image or nearby
    ld = re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', doc, re.S)
    room_names = set()
    for block in ld:
        for rm in re.findall(r'"room_name"\s*:\s*"([^"]+)"', block):
            room_names.add(rm)
        for ev in re.findall(r'"name"\s*:\s*"([^"]+)"', block):
            if len(ev) < 80:
                room_names.add(ev)
    entry["jsonld_names_sample"] = sorted(room_names)[:12]
    # is the occurrence inside a 'recommended rooms' carousel section?
    # crude: check the 3000 chars before for carousel marker
    before = doc[max(0, pos-3000):pos]
    entry["in_carousel_zone"] = bool(re.search(r'recommended-rooms|room-cards-carousel', before))
    out.append(entry)
    print(f"idx={c['idx']:3d} {c['venue_slug'][:34]:34s} found=True "
          f"canonical={str(entry['canonical'])[:70]} in_carousel_zone={entry['in_carousel_zone']} "
          f"alts={entry['alts_nearby'][:3]}")

json.dump(out, open(os.path.join(BASE, "_t09f_provenance.json"), "w"), indent=1)
print("\nwrote _t09f_provenance.json; entries:", len(out))