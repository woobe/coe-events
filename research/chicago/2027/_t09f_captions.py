#!/usr/bin/env python3
"""T09f caption extraction: for candidates whose alt was empty, find the
space name/caption the venue's own page attaches to each image. Signals:
nearest preceding heading, figcaption/image-caption class, aria-label,
data-title, JSON-LD object containing the URL. Writes _t09f_captions.json."""
import json, os, re, html as htmlmod

BASE = os.path.dirname(os.path.abspath(__file__))
t9 = json.load(open(os.path.join(BASE, "_t09_candidates.json")))
WANT = [78, 79, 80, 81, 82, 83, 84, 60, 61, 62, 63, 64, 65, 39, 40, 41, 42, 66, 101]

out = []
for idx in WANT:
    c = next(x for x in t9 if x["idx"] == idx)
    cap = os.path.join(BASE, c["record_capture"])
    doc = open(cap, encoding="utf-8", errors="replace").read()
    target = htmlmod.unescape(c["url"])
    pos = doc.find(target)
    if pos < 0:
        pos = doc.find(target.split("?")[0])
    entry = {"idx": idx, "venue_slug": c["venue_slug"], "pos": pos}
    if pos < 0:
        entry["error"] = "not found"
        out.append(entry)
        continue
    before = doc[max(0, pos - 2500):pos]
    after = doc[pos:min(len(doc), pos + 2500)]
    before_ns = re.sub(r'<script[^>]*>.*?</script>', '', before, flags=re.S)
    after_ns = re.sub(r'<script[^>]*>.*?</script>', '', after, flags=re.S)
    # headings
    heads = re.findall(r'<h[1-6][^>]*>(.*?)</h[1-6]>', before_ns + after_ns, re.S)
    entry["headings_near"] = [re.sub(r'<[^>]+>', '', h).strip()[:100] for h in heads][-4:]
    # figcaptions / caption classes
    caps = re.findall(r'<(?:figcaption|div|span|p)[^>]*class="[^"]*caption[^"]*"[^>]*>(.*?)</(?:figcaption|div|span|p)>', before_ns + after_ns, re.S)
    entry["caption_class"] = [re.sub(r'<[^>]+>', '', x).strip()[:150] for x in caps][:4]
    # aria-labels near
    arias = re.findall(r'aria-label="([^"]{2,150})"', before_ns[-1500:] + after_ns[:1500])
    entry["aria_near"] = arias[:5]
    # data-title
    dt = re.findall(r'data-title="([^"]{2,150})"', before_ns + after_ns)
    entry["data_title_near"] = dt[:4]
    # image caption text right after the img tag (squarespace style)
    tag_end = doc.find(">", pos)
    nxt = re.sub(r'<script[^>]*>.*?</script>', '', doc[tag_end:tag_end + 800], flags=re.S)
    textish = re.sub(r'<[^>]+>', ' ', nxt)
    entry["text_after"] = re.sub(r'\s+', ' ', textish).strip()[:220]
    # prev text
    prev = re.sub(r'<script[^>]*>.*?</script>', '', doc[max(0, pos - 800):pos], flags=re.S)
    prev_text = re.sub(r'<[^>]+>', ' ', prev)
    entry["text_before"] = re.sub(r'\s+', ' ', prev_text).strip()[-220:]
    # JSON-LD containing the URL?
    ld_blocks = list(re.finditer(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', doc, re.S))
    in_ld = False
    ld_names = []
    for m in ld_blocks:
        if m.start() <= pos <= m.end():
            in_ld = True
            blk = m.group(1)
            ld_names = re.findall(r'"(?:name|caption|title|headline|description)"\s*:\s*"([^"]{2,160})"', blk)[:8]
    entry["in_jsonld"] = in_ld
    entry["jsonld_names"] = ld_names
    out.append(entry)
    print(f"idx={idx:3d} {c['venue_slug'][:30]:30s} heads={entry['headings_near']}")
    print(f"      caption_class={entry['caption_class']} aria={entry['aria_near'][:2]} data_title={entry['data_title_near']}")
    print(f"      before='{entry['text_before']}'")
    print(f"      after='{entry['text_after']}'")
    if in_ld:
        print(f"      JSONLD names={ld_names}")

json.dump(out, open(os.path.join(BASE, "_t09f_captions.json"), "w"), indent=1)
print("\nwrote _t09f_captions.json")